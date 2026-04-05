import math


EPS = 1e-12


def giai_pt_bac_2(a: float, b: float, c: float) -> str:
    """Giải phương trình bậc 2: ax^2 + bx + c = 0 (trong tập số thực)."""
    if abs(a) < EPS:
        # bx + c = 0
        if abs(b) < EPS:
            return "Vô số nghiệm" if abs(c) < EPS else "Vô nghiệm"
        x = -c / b
        return f"Phương trình bậc 1 có nghiệm: x = {x}"

    delta = b * b - 4 * a * c

    if delta < -EPS:
        return "Phương trình vô nghiệm (trong tập số thực)"

    if abs(delta) < EPS:
        x = -b / (2 * a)
        return f"Phương trình có nghiệm kép: x1 = x2 = {x}"

    sqrt_delta = math.sqrt(delta)
    x1 = (-b + sqrt_delta) / (2 * a)
    x2 = (-b - sqrt_delta) / (2 * a)
    return f"Phương trình có 2 nghiệm phân biệt: x1 = {x1}, x2 = {x2}"


def _nhap_so_thuc(prompt: str) -> float:
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("Giá trị không hợp lệ, vui lòng nhập lại (ví dụ: 2, -3.5).")


def main() -> None:
    print("Giải phương trình bậc 2: ax^2 + bx + c = 0")
    a = _nhap_so_thuc("Nhập a: ")
    b = _nhap_so_thuc("Nhập b: ")
    c = _nhap_so_thuc("Nhập c: ")

    print(giai_pt_bac_2(a, b, c))


if __name__ == "__main__":
    main()
