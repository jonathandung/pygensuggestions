"""Functions used by `suggest`, containing the core suggestion logic."""

__all__ = 'MAX_CANDIDATE_ITEMS', 'MAX_STRING_SIZE', 'lev_dist', 'sub_cost'
MAX_STRING_SIZE = 40
"""The maximum length of the target string, past which the function always returns None."""
MAX_CANDIDATE_ITEMS = 750
"""The maximum number of candidate items, past which the function always returns None."""


def lev_dist(s, t, n, /, _=__import__('sys').maxsize):  # ruff: ignore[function-call-in-parameter-default]
    """Return the minimum of n+1 and the (weighted) Levenshtein distance between s and t."""
    a, b = map(len, (s, t))
    i = j = 0
    while b > i < a and s[i] == t[i]:
        i += 1
    f = slice(i, None)
    s, t, a, b = s[f], t[f], a - i, b - i
    while b > j < a and s[~j] == t[~j]:
        j += 1
    if j:
        f = slice(-j)
        s, t, a, b = s[f], t[f], a - j, b - j
    if not a <= MAX_STRING_SIZE >= b:  # pragma: no cover
        return n
    if not (a and b):
        return (a + b) << 1
    if a > b:
        s, t, a, b = t, s, b, a
    e, n, r = list(range(2, 1 + a << 1, 2)), n + 1, 0
    for c, r in zip(t, range(0, b << 1, 2)):
        d, m = r, _
        for i in range(a):
            g = e[i]
            e[i] = r = min(d + sub_cost(c, s[i]), min(g, r) + 2)  # ruff: ignore[redefined-for-or-with-target]
            d, m = g, min(m, r)
        if m >= n:
            return n
    return r


def sub_cost(s, t, /, a=65, z=90, d=32):
    """Return the cost to substitute the character s for the character t in calculating Levenshtein distance."""
    if s == t:
        return 0
    if isinstance(s, str):
        if isinstance(t, str):
            return 1 if s.casefold() == t.casefold() else 2
        raise TypeError  # pragma: no cover
    if not (isinstance(s, int) and isinstance(t, int)):
        raise TypeError  # pragma: no cover
    if a <= s <= z:
        s += d
    if a <= t <= z:
        t += d
    return 1 if s == t else 2


lev_dist.__text_signature__, sub_cost.__text_signature__ = '(s, t, n, /)', '(s, t, /)'  # ty: ignore[missing-attribute]
