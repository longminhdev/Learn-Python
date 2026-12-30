# 4. Viết hàm bit_count đếm các bit 1 trong biểu diễn nhị phân của số tự nhiên n.

def bit_count(n):
    count = 0
    print(n, bin(n)[2:])

    while n > 0:
        if n%2:
            count+=1
        n >>= 1
        print(n , bin(n)[2:])
    return count

def bit_countV2(n):
    return bin(n).count("1")


if __name__ == "__main__":
    n = 19
    print(f"So bit 1 của {n} là: {bit_count(n)}")
    print(f"So bit 1 của {n} là: {bit_countV2(n)}")
