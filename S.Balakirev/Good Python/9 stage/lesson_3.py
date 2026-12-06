#1st task
cities = input().split()
filtred = filter(lambda x: len(x)>5, cities)
for i in range(3):
    print(next(filtred), end=' ')
#2nd task
import sys

lst_in = list(map(str.strip, sys.stdin.readlines()))

tpl = tuple(map(lambda x: tuple(x.split('=')), lst_in))
res = tuple(filter(lambda x: int(x[1])>=500, tpl))
for i in res:
    print(i[0], end=' ')
#3d task
nums = tuple(map(int, input().split()))
res = filter(lambda x: 9<abs(x)<100, nums)
print(*res)
#4th task
sasha = set(map(int, input().split()))
galya = set(map(int, input().split()))
same = sorted(tuple(sasha & galya))
print(*filter(lambda x: x%2==0, same))
#5th task
def email_check(email):
    symbols = 'qwertyuiopasdfghjklzxcvbnm1234567890_@.'
    for i in email:
        if i not in symbols:
            return False
    if email.count('@')!=1 or email.count('.')!=1 or email.index('@')==0 or email.index('.')-email.index('@')<2 or len(email)-email.index('.')<3:
        return False
    return True


emails = input().split()
filtred = filter(email_check, emails)
print(*filtred)