# Time Complexity: O(n) where n is string length
# Space Complexity: O(min(n, m)) where m is size of character set

def sliding_window(s):
    l, r = 0, 0
    char_set = set()
    max_len = 0
    while r < len(s):

        while s[r] in char_set:
            char_set.remove(s[l])
            l+=1
        char_set.add(s[r])
        max_len = max(r-l+1, max_len)
        r+=1
    return max_len


if __name__ == "__main__":
    test_cases = [
        ("", 0),
        ("a", 1),
        ("bbbbb", 1),
        ("abcabcbb", 3),
        ("pwwkew", 3),
        ("dvdf", 3),
        ("abba", 2),
        ("tmmzuxt", 5),
        (" ", 1),
        ("au", 2),
    ]

    passed = 0
    for s, expected in test_cases:
        got = sliding_window(s)
        ok = got == expected
        print(f"input={s!r} expected={expected} got={got} => {'PASS' if ok else 'FAIL'}")
        assert got == expected, f"sliding_window({s!r}) == {got}, expected {expected}"
        if ok:
            passed += 1

    print(f"Passed {passed}/{len(test_cases)} tests")