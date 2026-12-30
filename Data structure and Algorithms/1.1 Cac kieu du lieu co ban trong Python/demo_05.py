# 5. Cho trước số tự nhiên n, viết hàm tính lũy thừa 2 lớn nhất là ước của n. Ví dụ với n = 10, đáp án 2, n = 24 đáp án 8

def highest_power_of_2(n):
    if n == 0:
        return 0

    count = 0
    while n > 0:
        if n & 1:  # Gặp bit 1 đầu tiên từ phải sang -> dừng ngay
            break
        count += 1  # Chưa gặp bit 1 -> tăng biến đếm vị trí thêm 1
        n >>= 1  # Dịch phải 1 bit để xét bit tiếp theo
    return 2 ** count  # Dùng ** để tính lũy thừa 2^count (hoặc dùng 1 << count)

def highest_power_of_2V2(n):
    if n == 0:
        return 0
    return n & -n


if __name__ == "__main__":
    n = 40
    print(highest_power_of_2(n))
    print(highest_power_of_2V2(n))
