#!/usr/bin/env python3
"""把命令行给的数字从小到大排序。

用法:
    python3 sort_numbers.py 5 2 8 1
"""
import sys


def main():
    nums = [float(x) for x in sys.argv[1:]] or [5, 2, 8, 1]
    print(sorted(nums))


if __name__ == "__main__":
    main()
