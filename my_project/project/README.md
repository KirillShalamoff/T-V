# Funny → JVM

Учебный компилятор Funny: лексер, LL(1)-парсер, AST и семантический анализ,
типизированный TAC IR, CFG и оптимизации, Jasmin-кодогенерация и выполнение на JVM.
Дополнительный verifier генерирует weakest-precondition условия и проверяет их Z3.

## Требования

- Python 3.8 или новее.
- Java 8+ (`java`, `javac`, `javap`).
- Z3 в `PATH` для бонусной верификации (`z3 --version`).
- Включённые в репозиторий `tools/jasmin.jar` и `runtime/funny-runtime.jar`.

## Быстрый старт

Из корня клона:

```bash
python funnyc.py run examples/jvm/sqrt.funny --func main --args 16
python run_all_tests.py
```

`funnyc.py run` сам компилирует класс и runner; `FunnyRunner.class` автоматически
собирается через `javac`, если отсутствует или устарел.

## Сценарий защиты

Сквозной пример `examples/jvm/sqrt.funny` по стадиям:

```bash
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

Ожидаемые результаты исполнения: `run` и прямой Java запуск печатают `4`; `verify`
для sqrt завершается с `unsat` и кодом 0, а `sqrt_bad_inv.funny` показывает `sat`
и контрпример, завершаясь с кодом 1. В Windows замените `:` в classpath на `;`.
`cfg --dot` выдаёт Graphviz DOT; `ast --json` печатает JSON AST, `ast --desugar`
показывает array-update как `store`-вызов.

## Сборка и тесты

```bash
python funnyc.py compile examples/jvm/sqrt.funny -o build/sqrt --keep-j
python funnyc.py run examples/jvm/divmod.funny --func divmod --args 17 5
python run_tests.py
python -m unittest ir_pipeline.tests.test_ir_pipeline
python -m unittest test_jvm
python -m unittest test_verify
python run_all_tests.py
```

Полный runner запускает четыре набора: frontend snapshots/unit tests, IR и оптимизации,
JVM backend, VC verification. Верификационные примеры и их ожидаемые статусы запускаются
отдельно через `python verify_examples.py`. SMT-LIB2 задачи сохраняются флагом
`python funnyc.py verify <file.funny> --dump-smt <dir>`.

## Отчёты

- [Отчёт T0](docs/report-t0.md)
- [Отчёт T1](docs/report-t1.md)
- [Итоговый отчёт](docs/report-final.md)

## Примеры

- `examples/jvm/sqrt.funny`, `examples/jvm/reverse.funny` — официальные контрактные примеры.
- `examples/jvm/growarray.funny`, `copy_array.funny` — иммутабельные массивы.
- `examples/jvm/divmod.funny` — multiple return через JVM `int[]`.
- `examples/jvm/contracts_demo.funny` — contracts и runtime asserts.
- `examples/jvm/bool_demo.funny` — `bool` в JVM ABI.
- `examples/verify/` — три доказуемых и три намеренно нарушающих contract программы.
