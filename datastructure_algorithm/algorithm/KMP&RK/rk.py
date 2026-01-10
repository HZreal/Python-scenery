# -*- coding:utf-8 -*-
"""
 @Author: huang
 @Date: 2026-01-10
 @File: rk.py
 @Description: 
"""


def rk_search(text: str, pattern: str) -> int:
    if not pattern:
        return 0

    n, m = len(text), len(pattern)
    if m > n:
        return -1

    base = 271 # 尽量使用质数，减少哈希冲突
    mod = 10**9 + 7

    pattern_hash = 0
    window_hash = 0
    highest_base = pow(base, m - 1, mod)

    # 初始 hash
    for i in range(m):
        pattern_hash = (pattern_hash * base + ord(pattern[i])) % mod
        window_hash = (window_hash * base + ord(text[i])) % mod

    # 滑动窗口
    for i in range(n - m + 1):
        if pattern_hash == window_hash:
            # 防止 hash 冲突
            if text[i:i + m] == pattern:
                return i

        if i < n - m:
            window_hash = (
                (window_hash - ord(text[i]) * highest_base) * base
                + ord(text[i + m])
            ) % mod

            # 保证非负
            if window_hash < 0:
                window_hash += mod

    return -1

def run_rk_tests():
    test_cases = [
        {
            "text": "ababcabcacbab",
            "pattern": "abcac",
            "expected": 5,
            "desc": "正常匹配"
        },
        {
            "text": "hello world",
            "pattern": "abc",
            "expected": -1,
            "desc": "无匹配"
        },
        {
            "text": "abcdef",
            "pattern": "abcdef",
            "expected": 0,
            "desc": "完全匹配"
        },
        {
            "text": "aaaaab",
            "pattern": "aaab",
            "expected": 2,
            "desc": "重复前后缀"
        },
        {
            "text": "abababab",
            "pattern": "abab",
            "expected": 0,
            "desc": "多次出现"
        },
        {
            "text": "abc",
            "pattern": "abcd",
            "expected": -1,
            "desc": "pattern 更长"
        },
        {
            "text": "abc",
            "pattern": "",
            "expected": 0,
            "desc": "空 pattern"
        },
        {
            "text": "",
            "pattern": "a",
            "expected": -1,
            "desc": "空 text"
        },
    ]

    for idx, case in enumerate(test_cases, 1):
        result = rk_search(case["text"], case["pattern"])
        assert result == case["expected"], (
            f"❌ RK 测试失败 [{idx}] {case['desc']}："
            f"期望 {case['expected']}，实际 {result}"
        )
        print(f"✅ RK 测试通过 [{idx}] {case['desc']}")

    print("\n🎉 RK 所有测试用例通过！")


if __name__ == "__main__":
    run_rk_tests()