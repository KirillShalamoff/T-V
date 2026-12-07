#!/usr/bin/env python3
"""
Вспомогательный скрипт для проверки спецификаций (P, Q, инвариантов и вариантов)
процедур из HW6 на конкретных входных данных.

ВАЖНО: Данный скрипт является вспомогательным инструментом тестирования.
Он помогает отловить опечатки в спецификациях, но НЕ ЗАМЕНЯЕТ формальное
доказательство корректности для всех возможных входов.
"""


def clamp(x: int, lo: int, hi: int) -> int:
    assert lo <= hi, f"Precondition P failed: lo={lo}, hi={hi}"
    if x < lo:
        y = lo
    else:
        if x > hi:
            y = hi
        else:
            y = x
    # Postcondition Q
    assert lo <= y <= hi
    assert (not (x < lo)) or (y == lo)
    assert (not (x > hi)) or (y == hi)
    assert (not (lo <= x <= hi)) or (y == x)
    return y


def divide(a: int, b: int) -> tuple[int, int]:
    assert a >= 0 and b > 0, f"Precondition P failed: a={a}, b={b}"
    q = 0
    r = a
    # Check invariant I after init
    assert a == q * b + r and r >= 0 and b > 0
    while r >= b:
        t_before = r
        r = r - b
        q = q + 1
        t_after = r
        # Check invariant I and variant t
        assert a == q * b + r and r >= 0 and b > 0
        assert 0 <= t_after < t_before
    # Postcondition Q
    assert a == q * b + r and 0 <= r < b
    return q, r


def count_occurrences(a: list[int], x: int) -> int:
    n = len(a)
    assert n >= 0
    c = 0
    i = 0
    assert 0 <= i <= n and c == sum(1 for k in range(i) if a[k] == x)
    while i < n:
        t_before = n - i
        if a[i] == x:
            c = c + 1
        i = i + 1
        t_after = n - i
        assert 0 <= i <= n and c == sum(1 for k in range(i) if a[k] == x)
        assert 0 <= t_after < t_before
    assert c == sum(1 for k in range(n) if a[k] == x)
    return c


def find_min(a: list[int]) -> int:
    n = len(a)
    assert n > 0, "Precondition P failed: array must be non-empty"
    m = a[0]
    i = 1
    assert 1 <= i <= n and all(m <= a[k] for k in range(i)) and any(m == a[k] for k in range(i))
    while i < n:
        t_before = n - i
        if a[i] < m:
            m = a[i]
        i = i + 1
        t_after = n - i
        assert 1 <= i <= n and all(m <= a[k] for k in range(i)) and any(m == a[k] for k in range(i))
        assert 0 <= t_after < t_before
    assert all(m <= a[k] for k in range(n)) and any(m == a[k] for k in range(n))
    return m


def main() -> None:
    # 1. clamp
    for x, lo, hi in [(-5, 0, 10), (0, 0, 10), (5, 0, 10), (15, 0, 10), (3, 3, 3)]:
        clamp(x, lo, hi)
    print("[OK] clamp: all examples passed P/Q checks")

    # 2. divide
    for a, b in [(0, 1), (0, 5), (7, 3), (10, 2), (100, 7)]:
        divide(a, b)
    print("[OK] divide: all examples passed P/Q/I/variant checks")

    # 3. countOccurrences
    for a, x in [([], 1), ([1, 2, 3], 4), ([2, 2, 2], 2), ([1, 5, 1, 3, 1], 1)]:
        count_occurrences(a, x)
    print("[OK] countOccurrences: all examples passed P/Q/I/variant checks")

    # 4. findMin
    for a in [[42], [1, 2, 3], [5, 4, 3, 2, 1], [0, -10, 5, -10, 2]]:
        find_min(a)
    print("[OK] findMin: all examples passed P/Q/I/variant checks")


if __name__ == "__main__":
    main()
