#1st task
def counter(start=0, step=1):
    while True:
        yield start
        start += step


start, step = map(int, input().split())
a = counter(start, step)
for i in range(3):
    print(next(a), end=' ')
#2nd task
N = int(input())

def get_sum(total):
    res = 0
    for i in range(1,total+1):
        res+=i
        yield res
#3d task
def balak_seq(max_len):
    a = b = c = 1
    for i in range(max_len):
        yield a
        a, b, c = b, c, a + b + c


N = int(input())
print(*balak_seq(N))
#4th task
def is_simple():
    s = 1
    while s:
        s += 1
        flag = True
        if s == 2 or not s % 2 == 0:
            for i in range(3, int(s ** 0.5) + 1, 2):
                if s % i == 0:
                    flag = False
            if flag:
                yield s


a = is_simple()
for i in range(20):
    print(next(a), end=' ')
#5th task
def moving_average(data, window_size=3):
    for i in range(len(data)-window_size+1):
        window = data[i:i+window_size]
        yield sum(window)/window_size


data = tuple(map(int, input().split()))
ws = int(input())

results = list(moving_average(data, ws))
#6th task
def length_email(emails, min_length=5):
    for i in emails:
        if i.count('@') == 1 and i.index('@') >= min_length:
            yield i


def rus_domain(gen_func):
    for i in gen_func:
        if i[-3:] == '.ru':
            yield i


emails = input().split()
f = length_email(emails, min_length=10)
results = list(rus_domain(f))
print(*results)