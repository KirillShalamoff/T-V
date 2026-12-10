# Итоговый отчёт

## 1. Что реализовано

- **T0 — готово полностью:** DFA-лексер и координаты, LL(1)-грамматика/парсер, AST/печать, array-update desugaring, `var`/`uses`, вывод локальных типов и snapshot/unit tests.
- **T1 — готово полностью:** symbol scopes, семантика типов/вызовов/`E211`, typed TAC, CFG, четыре оптимизации, JVM type mapping/ABI, Jasmin generation и тесты.
- **Финал — готово:** единый CLI всех стадий, compile/run и прямой `main(String[])`, clean-clone runner build, runtime contracts и полная regression suite.
- **Бонус VC/wp + SMT/Z3 — частично по области применимости:** integer/bool contracts, формулы, кванторы и базовые arrays доказываются; SMT `length` остаётся uninterpreted и некоторые сложные array contracts могут дать spurious `sat` (ограничения перечислены в разделе 4).
- **Регрессия:** `python run_all_tests.py` — 4/4 набора; старые expected-файлы не изменялись.

## 2. Архитектура

Основная компиляция:

```text
lexer.py -> parser.py -> funny_ast.py -> semantic.py
         -> ir_pipeline/lowering.py -> CFG -> optimize.py
         -> jvm_codegen.py -> Jasmin .j -> JVM .class
vc_verify.py -> SMT-LIB2 -> Z3
```

Реальный вывод стадий для `examples/jvm/sqrt.funny`:

```text
IDENT      'minus' 1:1
(          '(' 1:6
IDENT      'a' 1:7
TYPE       'int' 1:10
```

```text
(program
  (formula minus (params a:int b:int c:int) ...)
  (function main (params n:int) (returns x:int)
    (requires (>= n 0))
    (ensures ...)
    (uses y:int)
```

```text
function main(n@0:int) -> int:
main_entry:
  %t1 = const 0 : int
  %t2 = n@0 >= %t1
  assert %t2
  x@1 = move %t3
  jump main_while_cond_1
```

```text
CFG main:
  main_entry  preds=[-] succ=[main_while_cond_1]
  main_while_cond_1  preds=[main_entry, main_while_body_2] succ=[main_logic_rhs_4, main_logic_short_5]
```

```text
=== IR before optimization ===
function main(n@0:int) -> int:
main_entry:
  %t1 = const 0 : int
...
Instructions: 94 -> 80 (removed 14)
```

Фрагмент реального `javap -c` для сгенерированного `sqrt.class`:

```text
public static void main(java.lang.String[]);
  Code:
     0: aload_0
     1: arraylength
     2: iconst_1
     3: if_icmpge     19
    6: getstatic     #38                 // Field java/lang/System.err:Ljava/io/PrintStream;
    9: ldc           #33                 // String Usage: sqrt <int>
      11: invokevirtual #13                 // Method java/io/PrintStream.println:(Ljava/lang/String;)V
      14: iconst_1
      15: invokestatic  #41                 // Method java/lang/System.exit:(I)V
      18: return
      19: aload_0
      20: iconst_0
      21: aaload
      22: invokestatic  #23                 // Method java/lang/Integer.parseInt:(Ljava/lang/String;)I
      25: istore        1
      27: iload         1
      29: invokestatic  #19                 // Method main:(I)I
      32: istore        2
      34: getstatic     #39                 // Field java/lang/System.out:Ljava/io/PrintStream;
      37: iload         2
      39: invokevirtual #31                 // Method java/io/PrintStream.println:(I)V
```

**Массивы.** JVM `array<int>` — `ImmutableIntArray`. Локальные и result-массивы автоматически инициализируются Jasmin-последовательностью `iconst_0; newarray int; invokestatic ImmutableIntArray/of([I)LImmutableIntArray;`. `a[i] = v` понижается в `array_with`, затем в `ImmutableIntArray.with(II)`, который возвращает новый массив. Поэтому `b = a; b[i] = v` заменяет только ссылку `b`, исходный `a` остаётся прежним. Присваивание параметру, в том числе через индекс, отклоняется семантикой с `E211`.

**Множественный возврат.** Вызываемая функция создаёт `newarray int`, кладёт каждый результат через `iastore` и возвращает `int[]`. Вызывающий код сохраняет массив результата, распаковывает элементы через `iaload` и передаёт их в соответствующие targets.

**Проверки.** Компилятор диагностирует лексические/синтаксические ошибки, ошибки типов, попытки изменить параметр (`E211`) и несовпадение числа целей tuple assignment (`E212`). JVM получает потенциальные runtime-ошибки: деление на ноль (`ArithmeticException`) и выход индекса за границы (`ArrayIndexOutOfBoundsException` из `ImmutableIntArray.get/with`). `ir_pipeline/optimize.py` не удаляет `div`, `array_get`, `array_with` и вызовы, способные бросить исключение; constant folding также сохраняет деление на ноль.

## 3. Как собрать и запустить

После клонирования нужны Python 3, Java/Javac 8+, `tools/jasmin.jar`, `runtime/funny-runtime.jar`; для бонусной проверки — `z3` в `PATH`.

```bash
python run_all_tests.py
python funnyc.py tokens examples/jvm/sqrt.funny
python funnyc.py ast examples/jvm/sqrt.funny
python funnyc.py tac examples/jvm/sqrt.funny
python funnyc.py cfg examples/jvm/sqrt.funny
python funnyc.py opt examples/jvm/sqrt.funny --opt=const,algebraic,dce,cse
python funnyc.py compile examples/jvm/sqrt.funny -o .
python funnyc.py run examples/jvm/sqrt.funny --func main --args 16
java -cp ".:runtime/funny-runtime.jar" sqrt 16
javap -c -classpath ".:runtime/funny-runtime.jar" sqrt
python funnyc.py verify examples/jvm/sqrt.funny
python funnyc.py verify examples/verify/sqrt_bad_inv.funny
python verify_examples.py
```

Ожидаемый результат обоих запусков sqrt — `4`; успешный `verify` возвращает 0 и `unsat`, плохой invariant — код 1, `sat` и контрпример. В Windows classpath-разделитель `;`. `funnyc.py run` автоматически собирает `build/runner/FunnyRunner.class`, если его нет или он старше исходника.

## 4. Ограничения

- JVM backend реализует одномерный `array<int>` через `ImmutableIntArray`; вложенные/прочие массивы не имеют JVM ABI.
- Multi-return кодируется в `int[]`, поэтому все результаты должны быть `int` или `bool`.
- Кванторные contracts пропускаются JVM lowering-ом даже при `--runtime-asserts`; бескванторные contracts проверяются.
- SMT-массивы представлены теорией `(Array Int Int)` с `select/store`. `length` моделируется uninterpreted-функцией `funny_length`; без аксиом размера сложные array contracts могут получить spurious `sat`.
- Цикл в VC требует заданный `invariant`. Для простых счётчиков verifier автоматически добавляет кандидат `x >= 0`, если variable устанавливается неотрицательным значением до цикла и монотонно увеличивается; кандидат проходит отдельные init/preservation проверки.
- SMT backend нацелен на `int`/`bool`; строки и произвольные вызовы не транслируются.

## 5. Бонусы

1. **VC/wp + SMT (Z3).** `python funnyc.py verify examples/jvm/sqrt.funny`, `python funnyc.py verify examples/verify/sqrt_bad_inv.funny`, `python verify_examples.py`. Batch содержит 3 `unsat` доказательства и 3 `sat` контрпримера.
2. **Runtime `assert`/`assume`.** Флаг `--runtime-asserts` проверяет `assert`, `assume`, `requires`, `ensures`, `invariant` с `AssertionError`; без флага проверки и вычисления их условий удаляются. Проверка: `python -m unittest test_jvm`.
3. **Расширение типов.** `bool` представлен JVM descriptor `Z`, `array<int>` — `LImmutableIntArray;`; проверка: `python -m unittest test_jvm`.