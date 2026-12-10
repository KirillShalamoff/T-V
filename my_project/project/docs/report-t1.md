# Отчёт T1

## 1. Что реализовано

- Семантические области видимости, типизация выражений и вызовов, диагностики с кодами, вывод типов и предупреждения.
- Параметры неизменяемы: скалярное или индексное присваивание параметру даёт `E211`.
- Typed TAC IR, lowering управляющих конструкций, CFG, константные/алгебраические преобразования, CSE и DCE.
- Jasmin-кодогенератор для JVM, ABI `int`, `bool`, `array<int>`, multiple-return и стандартный bridge `main(String[])`.
- Проверка: IR, frontend и JVM suites проходят в `python run_all_tests.py`.

## 2. Архитектура

```text
semantic.analyze -> Symbol/Scope + аннотации AST
 -> ir_pipeline.lowering -> ir_pipeline.cfg -> optimize.py
 -> jvm_codegen.py -> Jasmin -> tools/jasmin.jar -> JVM
```

Каждый IR operand хранит type и уникальный identity, что сохраняет shadowing. CFG строится по label/jump/branch/return. Оптимизатор сохраняет потенциально бросающие исключение инструкции (`/`, `array_get`, `array_with`, calls); liveness используется для безопасного DCE.

JVM descriptors: `int` → `I`, `bool` → `Z`, `array<int>` → `LImmutableIntArray;`; несколько `int`/`bool` results упаковываются в JVM `int[]`. При вызове результаты распаковываются через `iaload`.

## 3. Как собрать и запустить

```bash
python -m unittest test_checker
python -m unittest ir_pipeline.tests.test_ir_pipeline
python -m unittest test_jvm
python funnyc.py compile examples/jvm/divmod.funny -o build/divmod --keep-j
python funnyc.py run examples/jvm/contracts_demo.funny --func sum_to --args 5 --runtime-asserts
python run_all_tests.py
```

`funnyc.py run` создаёт runner через `javac`, если `build/runner/FunnyRunner.class` отсутствует или устарел. `--keep-j` сохраняет Jasmin для аудита генерации.

## 4. Ограничения

JVM backend поддерживает только одномерные `array<int>`; multi-return требует `int`/`bool`. Ошибки границ массива и деление на ноль оставлены JVM/runtime. Кванторные contracts не преобразуются в runtime assertions и пропускаются lowering-ом; бескванторные проверки доступны через `--runtime-asserts`.

## 5. Бонусы

- Runtime contracts по `--runtime-asserts`, включая `assert`, `assume`, `requires`, `ensures`, `invariant`.
- Bool и immutable `array<int>` с нулевой автоинициализацией, функциональным `with`, расширением и копированием без изменения исходного значения.
- Прямая JVM точка входа позволяет запустить скомпилированный Funny `main` командой `java -cp ... ClassName args`.