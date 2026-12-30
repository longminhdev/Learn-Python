# 3. Viết hàm bit_length(n) tính độ dài bit của biểu diễn nhị phân của số tự nhiên n.

def bit_length(n):
    return n.bit_length()


def bit_lengthV2(n):
    return len(bin(n)[2:])

def bit_lengthV3(n):
    count = 0
    while n > 0:
        count += 1
        n >>= 1
    return count

if __name__ == "__main__":
    print(bit_lengthV3(19))