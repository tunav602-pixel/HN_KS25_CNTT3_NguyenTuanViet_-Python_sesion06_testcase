try:
    count = 0
    total_product = 0 
    valid_product = int(input("Vui lòng nhập số thùng hàng : "))
    if valid_product < 0:
        print("Số hàng hóa không thể âm!")
except ValueError:
    print("Vui lòng nhập đúng kiểu dữ liệu!")

for i in range(1, valid_product + 1):
    check_product = int(input(f"Nhập số lượng của thùng thứ {i}:  "))
    if check_product < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
        continue
    elif check_product == 0:
        print("Đã đếm xong! Thoát chương trình")
        break
    else:
        total_product += check_product 
        count += 1

print(f"Tổng số thùng hợp lệ đã đếm: {count}")
print(f"Tổng số lượng sản phẩm thu được: {total_product}")



