# -*- coding:utf-8 -*-
"""
 @Author: huang
 @Date: 2026-01-10
 @File: kmp.py
 @Description: 
"""

def kmp_search(text: str, pattern: str) -> int:
    """

    :param text:
    :type text:
    :param pattern:
    :type pattern:
    :return:
    :rtype:
    """
    if not pattern:
        return 0

    lps = build_lps(pattern)

    i = 0  # text 指针
    j = 0  # pattern 指针

    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == len(pattern):
            return i - j  # 匹配成功
        elif i < len(text) and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return -1

def build_lps(pattern: str) -> list[int]:
    lps = [0] * len(pattern)
    length = 0  # 当前最长前后缀长度
    i = 1

    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps

def run_tests():
    test_cases = [
        # 1️⃣ 正常匹配
        {
            "text": "ababcabcacbab",
            "pattern": "abcac",
            "expected": 5,
            "desc": "正常匹配"
        },
        # 2️⃣ 不存在匹配
        {
            "text": "hello world",
            "pattern": "abc",
            "expected": -1,
            "desc": "无匹配"
        },
        # 3️⃣ 完全匹配
        {
            "text": "abcdef",
            "pattern": "abcdef",
            "expected": 0,
            "desc": "完全匹配"
        },
        # 4️⃣ 重复前后缀（KMP 典型）
        {
            "text": "aaaaab",
            "pattern": "aaab",
            "expected": 2,
            "desc": "重复前后缀"
        },
        # 5️⃣ 多次出现，只返回第一次
        {
            "text": "abababab",
            "pattern": "abab",
            "expected": 0,
            "desc": "多次出现"
        },
        # 6️⃣ pattern 比 text 长
        {
            "text": "abc",
            "pattern": "abcd",
            "expected": -1,
            "desc": "pattern 更长"
        },
        # 7️⃣ 空 pattern
        {
            "text": "abc",
            "pattern": "",
            "expected": 0,
            "desc": "空 pattern"
        },
        # 8️⃣ 空 text
        {
            "text": "",
            "pattern": "a",
            "expected": -1,
            "desc": "空 text"
        },
    ]

    for idx, case in enumerate(test_cases, 1):
        result = kmp_search(case["text"], case["pattern"])
        assert result == case["expected"], (
            f"❌ 测试失败 [{idx}] {case['desc']}："
            f"期望 {case['expected']}，实际 {result}"
        )
        print(f"✅ 测试通过 [{idx}] {case['desc']}")

    print("\n🎉 所有测试用例通过！")


if __name__ == "__main__":
    run_tests()