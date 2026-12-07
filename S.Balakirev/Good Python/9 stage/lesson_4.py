#1st task
z1 = tuple(map(int, input().split()))
z2 = tuple(map(int, input().split()))
res = map(lambda x: x[0]*x[1], zip(z1,z2))
for i in range(3):
    print(next(res), end=' ')
#2nd task
import sys

lst_in = list(map(str.strip, sys.stdin.readlines()))

lst_in = map(str.split, lst_in)
z = zip(*zip(*lst_in))
for i in z:
    print(*i)
#3d task
import sys

lst_in = list(map(str.strip, sys.stdin.readlines()))

lst_in = [list(map(int, row.split())) for row in lst_in]
for i in zip(*lst_in):
    print(*i)
#4th task
cities = (i for i in input().split())
z = zip(cities, cities, cities)
for i in z:
    print(*i)
#5th task
s = input()

lst = [x for x in zip(s, range(10))]