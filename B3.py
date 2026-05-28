
total_product = 0
box_true = 0
is_continue = 1

while is_continue == 1: 
    number = int(input("nhập số lượng của thùng hàng này: "))
    if(number == 0):
        print("ket thuc !")
        is_continue = 0
        
    
    if(number < 0):
        print("SÔ luong khong hop lệ !")
        
    if(number > 0):
        total_product += number
        box_true = box_true + 1
        
        
print(" ==================================================")
print("TOng so thung hang hop le la: ",box_true)
print("tong so luong san pham thu duoc la : ",total_product)          