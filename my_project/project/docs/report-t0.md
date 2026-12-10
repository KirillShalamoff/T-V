# Отчёт T0

## 1. Что реализовано

- Лексер на табличном минимизированном DFA (`funny.lex` → `dfa.json`), longest match, координаты токенов, диагностики и ключевые слова Funny.
- Рекурсивный LL(1)-парсер с восстановлением после ошибки; `grammar.txt` служит источником LL(1)-таблицы.
- AST для выражений, массивов, присваиваний, блоков, условий, циклов, контрактов, формул и кванторов; JSON и S-expression представления.
- Десахаривание функционального обновления `a[i] = v` и вывод типов локалов через `var`/`uses`.
- T0 frontend snapshots и unit tests проходят; старые expected-файлы сохранены.

## 2. Архитектура

```text
funny.lex -> dfa_build.py -> dfa.json -> lexer.py
          -> grammar.txt / ll1.py -> parser.py -> funny_ast.py
          -> semantic.py (для типизированного AST и inference)
```

Лексер выдаёт kind, lexeme и line:column. Парсер строит AST, не сохраняя пунктуацию. Парсер и табличный LL(1)-анализатор сравниваются в `test_parser.py`; random mutation и генерация программ из грамматики проверяют согласованность. `funny_ast.desugar` переводит индексное присваивание в функциональный array update.

## 3. Как собрать и запустить

Из корня проекта:

```bash
python dfa_build.py
python main.py --grammar
python funnyc.py tokens examples/jvm/sqrt.funny
python funnyc.py ast examples/jvm/sqrt.funny --json
python funnyc.py ast examples/jvm/reverse.funny --desugar
python -m unittest test_parser test_checker
python run_tests.py
```

`python run_tests.py` запускает semantic snapshots, дополнительные примеры, parser snapshots и unit suites T0.

## 4. Ограничения

Грамматика принимает строгий синтаксис Funny, а семантика контролирует объявления и типы. Объявление локала обычным присваиванием отключено по умолчанию: локалы должны быть объявлены через `var` или `uses`, чтобы тесты unknown names оставались значимыми. Старый `neg_19_uses_keyword` сохраняет точную диагностику для `function f() returns r uses x` без контракта и типа результата.

## 5. Бонусы

- Вывод типа локала: `var x = expr`, `var x;` с выводом по первому присваиванию и неаннотированный локал в `uses`.
- Массивы, литералы и многомерные AST-узлы поддерживаются frontend-ом; JVM ABI ограничен `array<int>`.
- Формулы и `forall/exists` — дополнительные конструкции к базовому AST/грамматике.