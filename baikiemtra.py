price = float(input("nhập đơn giá: "))
quantity = int(input("nhập số lượng: "))
total = price * quantity
if total >= 1000000:
    total = total * 0.9
print("số tiền phải thanh toán:", total)