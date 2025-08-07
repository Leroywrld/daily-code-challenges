def reverse_seq(n):
    
    seq = []

    if n <= 0:
        pass
    else:
        for i in range(n, 0, -1):
            seq.append(i)
        return seq 