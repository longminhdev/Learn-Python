# 6. Cho trước 2 sâu ký tự s1, s2. Viết hàm trả về phần chung.
# Ví dụ: s1 = "Hà Nam", s2 = "Hà Nội", s = "Hà N"

def preFix(s1, s2):
    s = ""
    for i in range (min(len(s1), len(s2))):
        if s1[i] == s2[i]:
            s += s1[i]
        else:
            break
    return s


if __name__ == "__main__":
    s1 = "Hà Nam"
    s2 = "Hà Nội"
    print(preFix(s1, s2))