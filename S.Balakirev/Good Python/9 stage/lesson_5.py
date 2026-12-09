#1st task
s = input()

lst = list(map(int, s.split()))
tp_lst = tuple(sorted(lst))
lst.sort()
#2nd task
def get_sort(d):
    return list(dict(sorted(d.items(), reverse=True)).values())
#3d task
nums = set(map(int, input().split()))
print(*sorted(nums, reverse=True)[:4])
#4th task
nums1 = sorted(map(int, input().split()))
nums2 = sorted(map(int, input().split()), reverse=True)
res = list(map(sum, zip(nums1, nums2)))
print(*res)
#5th task
import sys

lst_in = list(map(str.strip, sys.stdin.readlines()))


def get_three_cheap(d):
    return list(dict(sorted(d.items())).values())[:3]


d = {}
for i in lst_in:
    v, k = i.split(':')
    d[int(k)] = v

print(*get_three_cheap(d))