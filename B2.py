

count = 0
password = 123456
print("=========== CHAO mung ban ==============")
while True:
    
    if(count == 3):
        print("tài khoản đã bị khóa !")
        break
    
    password_input = int(input("Mời nhập mật khẩu !"))

    if(password_input != password):
        print("Mật khẩu sai, vui lòng nhập lại !")
        count = count + 1
        continue
    
    if(password_input == password):
        print("Đăng nhập thành công !")
        break
            