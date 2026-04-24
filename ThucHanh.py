import math

def thực_hành_lambda():
    print("\n--- BÀI TẬP THỰC HÀNH LAMBDA (a-i) ---")
    print("a. Trị tuyệt đối của n")
    print("b. Giá trị n + 15")
    print("c. Tích của x và y")
    print("d. Kiểm tra bội của 13 hoặc 19")
    print("e. Diện tích hình tròn (r)")
    print("f. Chu vi hình chữ nhật (d, r)")
    print("g. Kiểm tra số chính phương")
    print("h. Kiểm tra số nguyên tố")
    print("i. Kiểm tra loại tam giác (a, b, c)")
    print("Nhập 'thoat' để dừng chương trình.")

    while True:
        chon = input("\nChọn câu (a-i): ").lower()

        if chon == 'thoat':
            break

        # a. Trị tuyệt đối
        if chon == 'a':
            n = int(input("Nhập số nguyên n: "))
            f = lambda n: abs(n)
            print(f"Trị tuyệt đối của {n} là: {f(n)}")

        # b. n + 15
        elif chon == 'b':
            n = int(input("Nhập số nguyên n: "))
            f = lambda n: n + 15
            print(f"Kết quả {n} + 15 = {f(n)}")

        # c. Tích x, y
        elif chon == 'c':
            x = int(input("Nhập x: "))
            y = int(input("Nhập y: "))
            f = lambda x, y: x * y
            print(f"Tích {x} * {y} = {f(x, y)}")

        # d. Bội của 13 hoặc 19
        elif chon == 'd':
            n = int(input("Nhập n: "))
            f = lambda n: n % 13 == 0 or n % 19 == 0
            print(f"{n} là bội của 13 hoặc 19? {'Đúng' if f(n) else 'Sai'}")

        # e. Diện tích hình tròn
        elif chon == 'e':
            r = float(input("Nhập bán kính r: "))
            f = lambda r: math.pi * r**2
            print(f"Diện tích hình tròn là: {f(r):.2f}")

        # f. Chu vi hình chữ nhật
        elif chon == 'f':
            d = float(input("Nhập chiều dài: "))
            r = float(input("Nhập chiều rộng: "))
            f = lambda d, r: (d + r) * 2
            print(f"Chu vi hình chữ nhật là: {f(d, r)}")

        # g. Số chính phương
        elif chon == 'g':
            n = int(input("Nhập n: "))
            f = lambda n: n >= 0 and math.isqrt(n)**2 == n
            print(f"{n} là số chính phương? {'Đúng' if f(n) else 'Sai'}")

        # h. Số nguyên tố
        elif chon == 'h':
            n = int(input("Nhập n: "))
            f = lambda n: n > 1 and all(n % i != 0 for i in range(2, int(n**0.5) + 1))
            print(f"{n} là số nguyên tố? {'Đúng' if f(n) else 'Sai'}")

        # i. Loại tam giác
        elif chon == 'i':
            a = float(input("Nhập cạnh a: "))
            b = float(input("Nhập cạnh b: "))
            c = float(input("Nhập cạnh c: "))
            f = lambda a, b, c: (
                "Tam giác đều" if a == b == c else
                "Tam giác cân" if a == b or b == c or a == c else
                "Tam giác vuông" if (round(a**2+b**2, 2) == round(c**2, 2) or 
                                     round(a**2+c**2, 2) == round(b**2, 2) or 
                                     round(b**2+c**2, 2) == round(a**2, 2)) else
                "Tam giác thường"
            ) if (a + b > c and a + c > b and b + c > a) else "Không phải 3 cạnh tam giác"
            print(f"Kết quả: {f(a, b, c)}")

        else:
            print("Vui lòng chọn từ a đến i hoặc nhập 'thoat'!")

# Chạy chương trình
thực_hành_lambda()