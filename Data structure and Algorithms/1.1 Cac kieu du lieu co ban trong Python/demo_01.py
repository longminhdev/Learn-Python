def readFile():
    fi = "data_01.inp"
    fo = "data_01.out"

    f = open(fi)
    lines = f.readlines()
    A = [int(x) for x in lines[0].split()]
    B = [int(x) for x in lines[1].split()]
    f.close()

    with open(fo, "w") as f:
        print(sum(A), sum(A) / len(A), file=f)
        print(sum(B), sum(B) / len(B), file=f)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    readFile()