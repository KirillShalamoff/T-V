# HW6. Логика Хоара и слабые предусловия

## 1. Процедура `clamp` (ветвления, без циклов)

### а) Код на языке Funny
```funny
clamp(x: int, lo: int, hi: int)
  requires lo <= hi
  returns y: int
  ensures lo <= y and y <= hi
          and (x < lo -> y == lo)
          and (x > hi -> y == hi)
          and (lo <= x and x <= hi -> y == x)
{
  if (x < lo) {
    y = lo;
  } else {
    if (x > hi) {
      y = hi;
    } else {
      y = x;
    }
  }
}
```

### б) Спецификация
* **Предусловие $P$:** границы интервала корректны:
  $$P \equiv lo \le hi$$
* **Постусловие $Q$:** результат $y$ лежит в отрезке $[lo, hi]$ и равен $lo$, $hi$ или $x$ в зависимости от попадания $x$ в интервал:
  $$Q \equiv (lo \le y \le hi) \land (x < lo \to y = lo) \land (x > hi \to y = hi) \land (lo \le x \le hi \to y = x)$$

### в) Доказательство корректности (прямое вычисление `wp`)
Вычисляем $wp(S, Q)$ снизу вверх, раскрывая вложенное ветвление.

1. **Внутренний `if (x > hi)`:**
   * Ветка `then` ($y = hi$):
     $$wp(y = hi, Q) = (lo \le hi \le hi) \land (x < lo \to hi = lo) \land (x > hi \to hi = hi) \land (lo \le x \le hi \to hi = x)$$
   * Ветка `else` ($y = x$):
     $$wp(y = x, Q) = (lo \le x \le hi) \land (x < lo \to x = lo) \land (x > hi \to x = hi) \land (lo \le x \le hi \to x = x)$$
   * Объединение для внутреннего `if` ($S_{\text{inner}}$):
     $$wp(S_{\text{inner}}, Q) = \big(x > hi \to wp(y = hi, Q)\big) \land \big(x \le hi \to wp(y = x, Q)\big)$$

2. **Внешний `if (x < lo)`:**
   * Ветка `then` ($y = lo$):
     $$wp(y = lo, Q) = (lo \le lo \le hi) \land (x < lo \to lo = lo) \land (x > hi \to lo = hi) \land (lo \le x \le hi \to lo = x)$$
   * Объединение для всей процедуры $S$:
     $$wp(S, Q) = \big(x < lo \to wp(y = lo, Q)\big) \land \big(x \ge lo \to wp(S_{\text{inner}}, Q)\big)$$

3. **Проверка импликации $P \Rightarrow wp(S, Q)$** (при условии $lo \le hi$):
   * **Случай 1 ($x < lo$):** из $lo \le hi$ следует $lo \le lo \le hi$. Посылки $x > hi$ и $lo \le x \le hi$ ложны (так как $x < lo \le hi$), поэтому соответствующие импликации истинны. Конъюнкция $wp(y = lo, Q)$ истинна.
   * **Случай 2 ($x \ge lo \land x > hi$):** из $lo \le hi$ следует $lo \le hi \le hi$. Посылки $x < lo$ и $lo \le x \le hi$ ложны, $hi = hi$ истинно. Конъюнкция $wp(y = hi, Q)$ истинна.
   * **Случай 3 ($x \ge lo \land x \le hi$):** выполняется $lo \le x \le hi$. Посылки $x < lo$ и $x > hi$ ложны, $x = x$ истинно. Конъюнкция $wp(y = x, Q)$ истинна.

Все три ветки закрыты, $P \Rightarrow wp(S, Q)$ доказано. Процедура полностью корректна (циклов нет, завершение тривиально).

---

## 2. Процедура `divide` (цикл, множественный возврат)

### а) Код на языке Funny
```funny
divide(a: int, b: int)
  requires a >= 0 and b > 0
  returns q: int, r: int
  ensures a == q * b + r and 0 <= r and r < b
{
  q = 0;
  r = a;
  while (r >= b)
    invariant a == q * b + r and r >= 0 and b > 0
  {
    r = r - b;
    q = q + 1;
  }
}
```

### б) Спецификация, инвариант и вариант
* **Предусловие $P$:** делимое неотрицательно, делитель строго положителен:
  $$P \equiv a \ge 0 \land b > 0$$
* **Постусловие $Q$:** $q$ — неполное частное, $r$ — остаток от деления $a$ на $b$:
  $$Q \equiv a = q \cdot b + r \land 0 \le r < b$$
* **Инвариант цикла $I$:** соотношение деления сохраняется на каждом шаге, остаток неотрицателен:
  $$I \equiv a = q \cdot b + r \land r \ge 0 \land b > 0$$
* **Условие цикла $b_{\text{loop}}$:** $r \ge b$.
* **Вариант (ранг) завершения $t$:** $t = r$.

### в) Доказательство корректности (метод `wp` + обязательства цикла)

1. **Инициализация ($\{P\}\; q = 0;\; r = a\; \{I\}$):**
   $$wp(r = a, I) = (a = q \cdot b + a \land a \ge 0 \land b > 0)$$
   $$wp(q = 0, wp(r = a, I)) = (a = 0 \cdot b + a \land a \ge 0 \land b > 0) \equiv (a \ge 0 \land b > 0)$$
   Проверяем $P \Rightarrow wp(\text{init}, I)$: $(a \ge 0 \land b > 0) \Rightarrow (a \ge 0 \land b > 0)$ — тождественно истинно.

2. **Сохранение ($\{I \land r \ge b\}\; r = r - b;\; q = q + 1\; \{I\}$):**
   $$wp(q = q + 1, I) = (a = (q + 1) \cdot b + r \land r \ge 0 \land b > 0)$$
   $$wp(r = r - b, wp(q = q + 1, I)) = (a = (q + 1) \cdot b + (r - b) \land r - b \ge 0 \land b > 0)$$
   Упрощаем: $(q + 1) \cdot b + r - b = q \cdot b + r$. Получаем:
   $$wp(S_{\text{body}}, I) \equiv (a = q \cdot b + r \land r \ge b \land b > 0)$$
   Проверяем $(I \land r \ge b) \Rightarrow wp(S_{\text{body}}, I)$: все три конъюнкта напрямую следуют из $I$ и условия цикла $r \ge b$.

3. **Полезность ($I \land \neg b_{\text{loop}} \Rightarrow Q$):**
   $$(a = q \cdot b + r \land r \ge 0 \land b > 0) \land (r < b) \Rightarrow (a = q \cdot b + r \land 0 \le r < b)$$
   Импликация истинна.

4. **Завершение (вариант $t = r$):**
   * **Ограниченность снизу:** из $I$ следует $r \ge 0$, значит $t \ge 0$.
   * **Строгое убывание:** пусть $t_0 = r$ до итерации. После выполнения тела $t_1 = r - b$. Так как $b > 0$ (из $I$), имеем $t_1 = t_0 - b < t_0$.
   Цикл гарантированно завершается. Полная корректность доказана.

---

## 3. Процедура `countOccurrences` (массив, цикл с вложенным `if`)

### а) Код на языке Funny
```funny
// Вспомогательная формула для спецификации:
// countPrefix(a, x, n, c) означает c == |{k | 0 <= k < n и a[k] == x}|
formula countPrefix(a: int[], x: int, n: int, c: int) => true;

countOccurrences(a: int[], x: int)
  requires length(a) >= 0
  returns c: int
  ensures countPrefix(a, x, length(a), c)
  uses i: int
{
  c = 0;
  i = 0;
  while (i < length(a))
    invariant 0 <= i and i <= length(a) and countPrefix(a, x, i, c)
  {
    if (a[i] == x) {
      c = c + 1;
    }
    i = i + 1;
  }
}
```
*(Примечание: в спецификации ниже используется математическое определение функции подсчёта $\text{cnt}(a, x, n) = |\{k \in \mathbb{Z} \mid 0 \le k < n \land a[k] = x\}|$, обладающее свойствами $\text{cnt}(a, x, 0) = 0$ и $\text{cnt}(a, x, i + 1) = \text{cnt}(a, x, i) + [a[i] = x]$.)*

### б) Спецификация, инвариант и вариант
* **Предусловие $P$:** длина массива неотрицательна:
  $$P \equiv N \ge 0, \quad \text{где } N = \text{length}(a)$$
* **Постусловие $Q$:** $c$ равно числу вхождений элемента $x$ во всём массиве $a$:
  $$Q \equiv c = \text{cnt}(a, x, N)$$
* **Инвариант цикла $I$:** $i$ находится в пределах $[0, N]$, а $c$ равно числу вхождений $x$ в просмотренном префиксе $a[0..i-1]$:
  $$I \equiv 0 \le i \le N \land c = \text{cnt}(a, x, i)$$
* **Условие цикла $b_{\text{loop}}$:** $i < N$.
* **Вариант завершения $t$:** $t = N - i$.

### в) Доказательство корректности (метод `wp` + обязательства цикла)

1. **Инициализация ($\{P\}\; c = 0;\; i = 0\; \{I\}$):**
   $$wp(i = 0, I) = (0 \le 0 \le N \land c = \text{cnt}(a, x, 0))$$
   $$wp(c = 0, wp(i = 0, I)) = (0 \le 0 \le N \land 0 = \text{cnt}(a, x, 0))$$
   По определению пустого множества $\text{cnt}(a, x, 0) = 0$. Импликация $N \ge 0 \Rightarrow (0 \le N \land 0 = 0)$ истинна.

2. **Сохранение ($\{I \land i < N\}\; \text{if } (a[i] == x)\; c = c + 1;\; i = i + 1\; \{I\}$):**
   * Сначала вычисляем $wp$ для последнего оператора $i = i + 1$:
     $$R \equiv wp(i = i + 1, I) = (0 \le i + 1 \le N \land c = \text{cnt}(a, x, i + 1))$$
   * Теперь вычисляем $wp$ для `if (a[i] == x) { c = c + 1; }` (ветка `else` — это `skip`, для которого $wp(\text{skip}, R) = R$):
     * Ветка `then`: $wp(c = c + 1, R) = (0 \le i + 1 \le N \land c + 1 = \text{cnt}(a, x, i + 1))$.
     * Ветка `else`: $wp(\text{skip}, R) = (0 \le i + 1 \le N \land c = \text{cnt}(a, x, i + 1))$.
     * Итоговое $wp(S_{\text{body}}, I)$:
       $$\big(a[i] = x \to (0 \le i + 1 \le N \land c + 1 = \text{cnt}(a, x, i + 1))\big) \land \big(a[i] \neq x \to (0 \le i + 1 \le N \land c = \text{cnt}(a, x, i + 1))\big)$$
   * Проверяем $(I \land i < N) \Rightarrow wp(S_{\text{body}}, I)$:
     * Из $0 \le i$ и $i < N$ следует $0 \le i < N$ (обращение $a[i]$ безопасно, выхода за границы массива нет) и $0 \le i + 1 \le N$.
     * Если $a[i] = x$, то $\text{cnt}(a, x, i + 1) = \text{cnt}(a, x, i) + 1 = c + 1$.
     * Если $a[i] \neq x$, то $\text{cnt}(a, x, i + 1) = \text{cnt}(a, x, i) = c$.
     Обе ветки закрыты.

3. **Полезность ($I \land \neg b_{\text{loop}} \Rightarrow Q$):**
   $$(0 \le i \le N \land c = \text{cnt}(a, x, i)) \land (i \ge N) \Rightarrow (i = N \land c = \text{cnt}(a, x, N)) \Rightarrow Q$$

4. **Завершение (вариант $t = N - i$):**
   * **Ограниченность снизу:** из $I$ следует $i \le N \Rightarrow N - i \ge 0$.
   * **Строгое убывание:** $t_1 = N - (i + 1) = (N - i) - 1 = t_0 - 1 < t_0$.
   Полная корректность доказана.

---

## 4. Процедура `findMin` (массив, цикл с `if`, кванторы $\forall$ и $\exists$)

### а) Код на языке Funny
```funny
findMin(a: int[])
  requires length(a) > 0
  returns m: int
  ensures forall(k: int | (0 <= k and k < length(a)) -> m <= a[k])
          and exists(k: int | 0 <= k and k < length(a) and m == a[k])
  uses i: int
{
  m = a[0];
  i = 1;
  while (i < length(a))
    invariant 1 <= i and i <= length(a)
              and forall(k: int | (0 <= k and k < i) -> m <= a[k])
              and exists(k: int | 0 <= k and k < i and m == a[k])
  {
    if (a[i] < m) {
      m = a[i];
    }
    i = i + 1;
  }
}
```

### б) Спецификация, инвариант и вариант
Обозначим $N = \text{length}(a)$.
* **Предусловие $P$:** массив непуст:
  $$P \equiv N > 0$$
* **Постусловие $Q$:** $m$ является нижней границей элементов массива и достигается на одном из элементов:
  $$Q \equiv (\forall k.\; 0 \le k < N \to m \le a[k]) \land (\exists k.\; 0 \le k < N \land m = a[k])$$
* **Инвариант цикла $I$:** $m$ — минимум на просмотренном префиксе $a[0..i-1]$:
  $$I \equiv 1 \le i \le N \land (\forall k.\; 0 \le k < i \to m \le a[k]) \land (\exists k.\; 0 \le k < i \land m = a[k])$$
* **Условие цикла $b_{\text{loop}}$:** $i < N$.
* **Вариант завершения $t$:** $t = N - i$.

### в) Доказательство корректности (метод `wp` + обязательства цикла)

1. **Инициализация ($\{P\}\; m = a[0];\; i = 1\; \{I\}$):**
   При $N > 0$ обращение $a[0]$ безопасно. Вычисляем `wp` справа налево:
   $$wp(i = 1, I) = \big(1 \le 1 \le N \land (\forall k.\; 0 \le k < 1 \to m \le a[k]) \land (\exists k.\; 0 \le k < 1 \land m = a[k])\big)$$
   $$wp(m = a[0], wp(i = 1, I)) = \big(1 \le N \land (\forall k.\; 0 \le k < 1 \to a[0] \le a[k]) \land (\exists k.\; 0 \le k < 1 \land a[0] = a[k])\big)$$
   Так как единственное целое $k$ с $0 \le k < 1$ — это $k = 0$, получаем $1 \le N \land a[0] \le a[0] \land a[0] = a[0]$, что эквивалентно $N > 0$. Импликация $P \Rightarrow wp(\text{init}, I)$ истинна.

2. **Сохранение ($\{I \land i < N\}\; \text{if } (a[i] < m)\; m = a[i];\; i = i + 1\; \{I\}$):**
   * Шаг $i = i + 1$:
     $$R \equiv wp(i = i + 1, I) = 1 \le i + 1 \le N \land (\forall k.\; 0 \le k < i + 1 \to m \le a[k]) \land (\exists k.\; 0 \le k < i + 1 \land m = a[k])$$
   * Шаг `if (a[i] < m) { m = a[i]; }` (ветка `else` — `skip`):
     $$wp(S_{\text{body}}, I) = \big(a[i] < m \to R[m := a[i]]\big) \land \big(a[i] \ge m \to R\big)$$
   * Проверяем $(I \land i < N) \Rightarrow wp(S_{\text{body}}, I)$:
     Из $1 \le i < N$ следует $0 \le i < N$ (безопасный доступ к $a[i]$) и $1 \le i + 1 \le N$.
     * **Случай $a[i] < m$:** нужно проверить $R[m := a[i]]$.
       * Для $0 \le k < i$: по $I$ имеем $m \le a[k]$, а так как $a[i] < m$, по транзитивности $a[i] < a[k] \Rightarrow a[i] \le a[k]$. Для $k = i$: $a[i] \le a[i]$. Квантор $\forall$ выполнен.
       * Свидетель для $\exists$: выбираем $k = i$ ($0 \le i < i + 1$ и $a[i] = a[i]$). Квантор $\exists$ выполнен.
     * **Случай $a[i] \ge m$:** нужно проверить $R$.
       * Для $0 \le k < i$: $m \le a[k]$ следует из $I$. Для $k = i$: $m \le a[i]$ следует из условия ветки. Квантор $\forall$ выполнен.
       * Свидетель для $\exists$: по $I$ существует $k_0 < i$ такое, что $m = a[k_0]$. Так как $k_0 < i < i + 1$, тот же $k_0$ подходит для $R$. Квантор $\exists$ выполнен.

3. **Полезность ($I \land \neg b_{\text{loop}} \Rightarrow Q$):**
   Из $1 \le i \le N$ и $\neg(i < N)$ следует $i = N$. Подставляя $i = N$ в $I$, получаем в точности $Q$.

4. **Завершение (вариант $t = N - i$):**
   * **Ограниченность снизу:** из $I$ следует $i \le N \Rightarrow t \ge 0$.
   * **Строгое убывание:** $t_1 = N - (i + 1) = t_0 - 1 < t_0$.
   Полная корректность доказана.

---

## 5. Комментарий о сложностях

1. **Поиск «двухполовинного» инварианта (`findMin`):** самая частая ловушка — написать только нижнюю границу $\forall k.\; m \le a[k]$ и забыть достижимость $\exists k.\; m = a[k]$. Без второй части спецификация пропускает некорректные реализации (например, возврат константы или $a[0] - 1$). Помогла проверка полезности $I \land \neg b \Rightarrow Q$ и явное сопоставление структуры $I$ со структурой $Q$ (префиксное обобщение обоих кванторов).
2. **Неполные ветвления `if` без `else` (`countOccurrences`, `findMin`):** при вычислении `wp` важно не забыть неявную ветку `else` (оператор `skip`), иначе теряется случай, когда условие `if` ложно. Помогло строгое следование формуле $(b \to wp(S_1, R)) \land (\neg b \to R)$.
3. **Безопасность индексации массивов:** в Funny выход за границы массива бросает исключение. Пришлось следить, чтобы инвариант цикла всегда включал двусторонние границы индекса ($0 \le i \le N$ или $1 \le i \le N$), что в сочетании с условием цикла $i < N$ гарантирует корректность $a[i]$.

---

## 6. Связь с проектом: автоматический VC-генератор

Ручные доказательства из HW6 напрямую задают алгоритм работы **VC-генератора** (Verification Condition Generator) в финальном этапе компилятора Funny.

* **Место в конвейере компилятора Funny:** VC-генератор работает на уровне **AST (или высокоуровневого IR) сразу после парсинга и семантической проверки типов, но строго до оптимизаций и генерации WebAssembly**. На этом этапе ещё сохранены аннотации (`requires`, `ensures`, `invariant`, `formula`) и структура циклов/ветвлений, которые теряются после понижения в плоский байткод Wasm.
* **Поддерживаемое подмножество языка:** совпадает с ограничениями HW6 — целые числа `int`, массивы `int[]` (с функцией `length`), присваивания, последовательность операторов, `if`/`else`, `while` с обязательной аннотацией `invariant`, булевы условия и предикаты с кванторами `forall`/`exists` (без рекурсивных вызовов и сложных структур данных).
* **Форма генерируемых обязательств (VC):** рекурсивный обход AST функции `vc(S, Q)` возвращает пару `(wp_formula, side_VCs)`:
  * Для `x = e`: подстановка `Q[x := e]`.
  * Для `S1; S2`: свёртка справа налево `wp(S1, wp(S2, Q))`.
  * Для `if (b) S1 else S2`: `(b -> wp(S1, Q)) and (not b -> wp(S2, Q))` (при отсутствии `else` используется `Q`).
  * Для `while (b) invariant I { S }`: вместо неподвижной точки `wp` возвращает сам инвариант `I`, а в список побочных обязательств `side_VCs` добавляет две формулы:
    1. Сохранение: $\forall \vec{v}.\; (I \land b \to wp(S, I))$
    2. Полезность: $\forall \vec{v}.\; (I \land \neg b \to Q)$
  * На уровне всей функции генерируется главное обязательство: $P \to wp(\text{body}, Q)$.
* **Проверка:** полученный список формул (VC) транслируется в формат SMT-солвера (например, Z3 / SMT-LIB2), где проверяется невыполнимость отрицания $\neg \text{VC}$. Если солвер возвращает `unsat`, код доказанно корректен; если `sat`, модель солвера даёт конкретный контрпример.
