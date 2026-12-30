def getDiem(x):
    print(x.split()[-1])
    return float(x.split()[-1])

def readfile():
    fi = "data_02.inp"
    fo = "data_02.out"

    with open(fi, encoding="utf-8") as f:
        DS = f.readlines()          # đọc hết 1 lần

    DS.sort(key=getDiem, reverse=True)

    with open(fo, "w", encoding="utf-8") as f:
        for line in DS:
            print(line, file=f, end="")

if __name__ == '__main__':
    readfile()