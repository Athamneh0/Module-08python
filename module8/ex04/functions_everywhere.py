#!/usr/bin/env python3
import sys


def shrink(string):
    return string[:8]


def enlarge(string):
    while len(string) < 8:
        string += "Z"
    return string


if len(sys.argv) == 1:
    print("none")
else:
    for arg in sys.argv[1:]:
        if len(arg) > 8:
            print(shrink(arg))
        elif len(arg) < 8:
            print(enlarge(arg))
        else:
            print(arg)