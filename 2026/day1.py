#! /usr/bin/env python3

from collections import Counter
from pprint import pprint as pp

with open('day1_input.txt', 'r') as f:
    data = list(map(int, f))

vals = Counter(data)

most_common = vals.most_common(3)
least_common = vals.most_common()[::-1][:3]

def multiply(input):
    total = 1
    for val, _ in input:
        total = total * val

    return total

print('----- part 1 -----')
print (multiply(most_common))
print('----- part 2 -----')
print (multiply(least_common))
