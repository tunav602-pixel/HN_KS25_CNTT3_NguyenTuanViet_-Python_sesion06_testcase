password = "123456"
count = 1
while count < 4:
    input_pass = input("Vui lòng nhập mật khẩu: ")
    if input_pass == password:
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai!")
        count += 1
else:
    print("Bạn đã nhập sai quá 3 lần!")
    print("Tài khoản đã bị khóa! ")
    