# Funny → JVM

Учебный компилятор языка Funny: лексер, парсер, семантический анализ, TAC IR,
оптимизации и генерация JVM bytecode через Jasmin.

Подробное описание архитектуры, ABI, семантики массивов, контрактов и тестов:
[PROJECT_REPORT.md](PROJECT_REPORT.md).

## Требования

- Python 3.8+
- `java` и `javac`
- [Jasmin 2.4](tools/jasmin.jar)
- Runtime-класс `ImmutableIntArray` из [funny-runtime.jar](runtime/funny-runtime.jar)

## Быстрый старт

```bash
# Запустить демонстрацию множественного возврата:
python3 funnyc.py run examples/jvm/divmod.funny --func divmod --args 17 5

# Рост массива, проверка длины и значений:
python3 funnyc.py run examples/jvm/growarray.funny --func valid

# Скомпилировать .class и оставить Jasmin-файл для просмотра:
python3 funnyc.py compile examples/jvm/divmod.funny -o build/divmod --keep-j

# Запустить все frontend, IR и JVM тесты:
python3 run_all_tests.py
```

Для другого примера передайте путь к `.funny`, имя функции через `--func` и аргументы
через `--args`. Массив задаётся строкой, например `'[1,2,3]'`.

## Оптимизации и runtime-контракты

По умолчанию используются `const`, `algebraic`, `dce`, `cse`; настройте набор через
`--opt=const,dce` или отключите оптимизации ключом `--no-opt`.

Контракты `assert`, `assume`, `requires`, `ensures` и `invariant` по умолчанию не
проверяются во время JVM-выполнения. Флаг `--runtime-asserts` включает проверки,
которые при нарушении завершаются `AssertionError`.

## Демонстрационные файлы

- `examples/jvm/growarray.funny` — функциональное обновление и нулевое расширение массива.
- `examples/jvm/copy_array.funny` — независимость исходного массива от обновлённой копии.
- `examples/jvm/divmod.funny` — множественный результат через JVM `int[]`.
- `examples/jvm/contracts_demo.funny` — предусловия, постусловия, инвариант и проверки.
- `examples/jvm/bool_demo.funny` — тип `bool` и его JVM-представление.

## Проверки

```bash
python3 run_tests.py
python3 -m unittest ir_pipeline.tests.test_ir_pipeline
python3 -m unittest test_jvm
# Все три команды одним запуском:
python3 run_all_tests.py
```

Результаты `run_all_tests.py` показывают отдельно фронтенд, IR/оптимизации и JVM backend.
