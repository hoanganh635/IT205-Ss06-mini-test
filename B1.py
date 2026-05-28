

total_cost = 0
price = int(input("Nhập vào đơn giá : "))
number = int(input("Nhập vào số lượng : "))
total_cost = price * number
if(total_cost >= 1000000):
    total_cost = total_cost * 0.9
    
print("Số tiền khách phải thanh toán là : ",total_cost)