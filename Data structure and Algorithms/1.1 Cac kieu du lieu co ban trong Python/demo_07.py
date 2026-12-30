# 7. Kiểm tra xâu hợp lệ.
# Ví dụ xâu không hợp lệ là có khoảng trắng đầu, cuối và ở giữa.
# s1 = " Hà  Nội  "

def checkValidString(s):
    if (len(s) == 0):
        return True

    # Kiểm tra đầu xâu
    if(s[0] == " "):
        return False

    # Kiểm tra cuối xâu
    if(s[-1] == " "):
        return False

    # Kiểm tra có 2 khoảng trắng liền nhau không
    for i in range(len(s)):
        if(s[i] == " " and s[i + 1] == " "):
            return False

    return True


if __name__ == "__main__":
    s1 = "Hà Nội"
    if checkValidString(s1):
        print("Chuỗi hợp lệ")
    else:
        print("Chuỗi không hợp lệ")
