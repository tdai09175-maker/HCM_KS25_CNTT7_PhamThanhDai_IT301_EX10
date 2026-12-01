"""Định dạng số tiền hiển thị trên biên lai chuyển tiền ví MoMo."""


def format_money(amount):
    """Chuỗi số tiền nguyên amount có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"; số âm có dấu "-" ở đầu."""

    # Xử lý số âm trước khi đệ quy
    if amount < 0:
        return "-" + format_money(-amount)

    # Trường hợp cơ sở: số nhỏ hơn 1000 không cần dấu chấm
    if amount < 1000:
        return str(amount)

    # Tách phần đầu và 3 chữ số cuối
    first = amount // 1000
    last = amount % 1000

    # Gọi đệ quy xử lý phần đầu
    return format_money(first) + "." + str(last).zfill(3)


def receipt_line(name, amount):
    """Dòng biên lai: tên người nhận đã bỏ khoảng trắng thừa và số tiền kèm "đ"; tên trống ghi "Không rõ người nhận"."""

    # Xóa khoảng trắng thừa đầu cuối và giữa
    name = " ".join(name.split())

    # Nếu tên rỗng
    if name == "":
        name = "Không rõ người nhận"

    return f"Chuyển tiền cho {name}: {format_money(amount)}đ"


if __name__ == "__main__":
    for amount in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000):
        print(format_money(amount))

    print(format_money(-1500000))
    print(receipt_line("  Nguyễn   Văn An ", 1005000))
    print(receipt_line("   ", 20000))