def fibo(n):
    if n == 1 or n == 2:
        return 1
    partial_ans1 = fibo(n - 1)
    partial_ans2 = fibo(n - 2)
    return partial_ans1 + partial_ans2


n = int(input())
print(fibo(n))
