# Итоговый отчёт: Funny → JVM

## Архитектура

Компиляция проходит этапы:

```text
lexer → parser → funny_ast (AST) → semantic.analyze
      → ir_pipeline.lowering (типизированный TAC IR)
      → CFG / const_prop / algebra / CSE / DCE
      → jvm_codegen (Jasmin .j) → Jasmin 2.4 → .class → JVM
```

`funnyc.py compile` останавливает конвейер при синтаксических или семантических ошибках.
`funnyc.py run` выполняет ту же компиляцию во временный каталог, затем запускает
`FunnyRunner` с классом программы и `runtime/funny-runtime.jar`. Диагностики компилятора
выводятся в stderr с позицией; семантические ошибки включают код, например `E211`.

## Форматы данных

Пример AST первой функции `divmod` из `examples/jvm/divmod.funny` после semantic analysis
(позиции в файле относятся к конкретному примеру):

```json
{
  "node": "Function",
  "name": "divmod",
  "params": ["a", "b"],
  "returns": "quotient",
  "return_vars": ["quotient", "remainder"],
  "return_types": [
    {"node": "TypeName", "base": "int", "dims": 0},
    {"node": "TypeName", "base": "int", "dims": 0}
  ],
  "body": {"node": "Block", "stmts": [
    {"node": "Assign", "target": {"node": "Ident", "name": "quotient"},
     "value": {"node": "BinaryOp", "op": "/"}},
    {"node": "Assign", "target": {"node": "Ident", "name": "remainder"},
     "value": {"node": "BinaryOp", "op": "-"}}
  ]}
}
```

Реальный текстовый TAC IR для той же функции:

```text
function divmod(a@0:int, b@1:int) -> quotient@2:int, remainder@3:int:
divmod_entry:
  %t1 = a@0 / b@1
  quotient@2 = move %t1
  %t2 = quotient@2 * b@1
  %t3 = a@0 - %t2
  remainder@3 = move %t3
  return quotient@2, remainder@3
```

В `ir.after.json` корневой объект имеет вид `{"ir_version": 1, "functions": [...]}`.
Операнды сериализуются как `{ "kind": "var|temp|const", "value": ..., "type": ... }`.
Функция содержит `name`, `params`, `results`, `return_types`, `locals` и `instructions`;
одиночные `result`/`return_type` оставлены для совместимости. Вызов с несколькими выходами
кодируется через `dsts`. Например, `use_divmod` сохраняет вызов и распаковку так:

```json
{
  "op": "call",
  "dst": null,
  "callee": "divmod",
  "signature": "func(int, int) -> (int, int)",
  "args": [
    {"kind": "var", "value": "a@0", "type": "int"},
    {"kind": "var", "value": "b@1", "type": "int"}
  ],
  "dsts": [
    {"kind": "temp", "value": "%t1", "type": "int"},
    {"kind": "temp", "value": "%t2", "type": "int"}
  ]
}
```

Следом IR содержит `move` из этих двух временных в переменные `q` и `r`.

## Jasmin и JVM ABI

Из одного IR `divmod` генерируется реальный метод:

```jasmin
.class public final divmod
.super java/lang/Object

.method public static divmod(II)[I
  .limit stack 64
  .limit locals 7
  iconst_0
  istore 2
  ...
  L_divmod_entry:
  iload_0
  iload_1
  idiv
  istore 4
  iload 4
  istore_2
  ...
  iconst_2
  newarray int
  dup
  iconst_0
  iload_2
  iastore
  dup
  iconst_1
  iload_3
  iastore
  areturn
.end method
```

Это сокращённый фрагмент реального Jasmin-вывода команды
`python funnyc.py compile examples/jvm/divmod.funny -o <каталог> --no-opt --keep-j`;
строки `...` опущены. Ассемблер создал `.class`, который выполняется на JVM.

Класс — `public final` в безымянном пакете; функции — `public static` методы. Типы ABI:

| Funny | JVM descriptor | Стековые операции |
|---|---|---|
| `int` | `I` | `iload` / `istore`, `ireturn` |
| `bool` | `Z` | `iload` / `istore`, значение 0 или 1 |
| `array<int>` | `LImmutableIntArray;` | `aload` / `astore`, `areturn` |
| два и более результата (только `int`/`bool`) | `[I` | `int[]`, `areturn` |

Метод с несколькими результатами создаёт `int[]` фиксированной длины и складывает
результаты по порядку объявления. Вызывающая функция сохраняет массив, делает `iaload`
для индексов `0..N-1` и записывает элементы в IR `dsts`. Неинтегральный тип в таком
кортежном ABI приводит к понятной `CodegenError`.

## Массивы, параметры и проверки

`array<int>` в JVM представлен runtime-классом `ImmutableIntArray` из
`runtime/funny-runtime.jar`. Для пустого массива байт-код использует:

```jasmin
iconst_0
newarray int
invokestatic ImmutableIntArray/of([I)LImmutableIntArray;
```

Lowering вставляет `array_new []` для локальных и возвращаемых массивов непосредственно
после entry-метки, до `requires` и тела. Кодогенератор дополнительно инициализирует JVM
слоты всех непараметровых локальных и временных до entry-метки, чтобы они были допустимы
для verifier даже на условных путях; явная IR-инициализация затем устанавливает семантику
локальных и результатов Funny.

Запись `a[i] = v` понижается в функциональную операцию
`a = array_with(a, i, v)`, а в JVM вызывает
`ImmutableIntArray.with(II)LImmutableIntArray;`. `with` возвращает новый массив; запись
за концом расширяет его нулями, отрицательный индекс бросает
`ArrayIndexOutOfBoundsException`. Чтение выполняется через `get(I)I` и требует индекс
внутри диапазона. Копирование ссылки `b = a` не копирует backing data, но последующее
`b[i] = v` заменяет только ссылку `b` новым значением и не меняет `a`.

Семантический этап проверяет синтаксис, имена, типы выражений и вызовов, количество
аргументов, количество целей кортежного присваивания и их типы. Запись в параметр
скалярно или через индекс запрещена с `E211`; изменять локальную копию массива можно.
Ошибки арности и типов аргументов вызова включают `E204`/`E205`; кортежной арности —
`E212`; несовпадения типов — `E201`.

Деление и остаток передаются JVM (`idiv`/`irem`): деление на ноль даёт
`ArithmeticException`. Проверки границ массива выполняет runtime-метод и JVM, поэтому
некорректное чтение и отрицательная запись дают `ArrayIndexOutOfBoundsException`.
Runner преобразует исключение целевого метода в `EXCEPTION:<SimpleClassName>:<message>`
и завершается с кодом 2.

## Оптимизации IR и сохранение исключений

`OptimizationOptions` включает независимые проходы:

- `const_prop` — распространение констант, свёртка известных операций и ветвей;
- `algebra` — тождества вроде `x + 0`, `x * 1`, `x / 1`;
- `cse` — общие подвыражения в пределах базового блока с версиями операндов;
- `dce` — удаление мёртвых чистых вычислений на основании liveness.

Оптимизатор сохраняет деление, `array_get`, `array_with`, `call` и проверки, поскольку они
могут завершиться исключением или иметь эффект. Свёртка не вычисляет деление на ноль;
`x * 0` не убирает ранее вычисленные аргументы IR. CLI по умолчанию использует
`const,algebraic,dce,cse`; `--no-opt` выключает проходы, `--opt=...` задаёт набор явно.

## Реализованные бонусные возможности

1. **`--runtime-asserts`.** Включает для IR `assert` и `assume` runtime-ветвление и
   `AssertionError` с сообщением и позицией. К ним относятся `requires`, `ensures`,
   `invariant` цикла и пользовательский `assert`. Без флага проверки и вычисления их
   условий исключаются из Jasmin-кода. Тесты проверяют каждый вид как с флагом, так и без.
2. **Расширение типов.** Поддержаны `bool` (`Z`, хранится на стеке как 0/1) и
   параметризованный `array<int>` (`LImmutableIntArray;`) с функциональной записью,
   автоматической инициализацией, нулевым расширением и копированием без мутации исходника.

## Сборка, запуск и тесты

Требуются `java`, `javac`, `tools/jasmin.jar` (проверенный Jasmin v2.4) и
`runtime/funny-runtime.jar`.

```bash
# Компиляция; Jasmin .j можно оставить для просмотра:
python3 funnyc.py compile examples/jvm/divmod.funny -o build/divmod --keep-j

# Компиляция и запуск функции:
python3 funnyc.py run examples/jvm/divmod.funny --func divmod --args 17 5
python3 funnyc.py run examples/jvm/growarray.funny --func valid
python3 funnyc.py run examples/jvm/contracts_demo.funny --func sum_to --args 5 --runtime-asserts

# Все frontend, IR/оптимизации и JVM тесты:
python3 run_all_tests.py
```

Чтобы запускать скомпилированный метод непосредственно через Java, передайте сгенерированный
класс, runtime JAR и каталог с `FunnyRunner` в classpath:

```bash
python3 funnyc.py compile examples/jvm/divmod.funny -o .
java -cp ".:runtime/funny-runtime.jar:build/runner" FunnyRunner divmod divmod 17 5
```

Сводная команда проверяет фронтендовые snapshots и unit tests, `ir_pipeline.tests.test_ir_pipeline`
и `test_jvm`. JVM-набор включает арифметику, ветвления, циклы, рекурсию, массивы,
множественные результаты и ABI, boolean, строки, контракты, негативные compile/runtime
сценарии, а также сверку результатов JVM с `ir_pipeline.interpreter.Interpreter` без оптимизаций
и со всеми четырьмя оптимизациями.
