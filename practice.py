n = 7
m = 21
pattern = 1
dash = n + n//2-1
for row in range(1, n+1):
    for da in range(1, dash+1):
        print('-',  end='')
    for pa in range(1, pattern+1):
        print('.|.'*pattern, end='')
    for da in range(1, dash+1):
        print('-',  end='')
    print()
    if(row <= n//2):
        pattern += 2
        dash -= n//2
    elif(row >= n//2+2):
        pattern -= 2
        dash += n//2