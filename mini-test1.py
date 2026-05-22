import sys


try:
    total_bill = 0
    messenger = "Tổng số tiền quý khách phải trả là: "
    bill = float(input("Vui lòng nhập đơn giá của sản phẩm: "))
    quantity = int(input("Nhập số lượng của một sản phẩm: "))
    if bill < 0 or quantity < 0:
        print("Đơn giá hoặc số lượng không thể âm!")
        sys.exit()
except ValueError:
    print("Vui lòng nhập đúng kiểu dữ liệu!")
    sys.exit()

total_bill = bill * quantity
if total_bill >= 1000000:
    total_bill = total_bill * 0.1
print(f"{messenger} : {total_bill}")