total_revenue = 0
total_bills = 0
large_bills = 0
customer_index = 1

while True:
    print(f"Khách hàng {customer_index} - ", end="")
    bill = int(input("Nhập giá trị hóa đơn: "))
    
    total_revenue += bill
    total_bills += 1
    
    if bill >= 1000000:
        large_bills += 1
        
    choice = input("Có muốn nhập tiếp không? (C/K): ")
    print()
    
    if choice == "K" or choice == "k":
        break
        
    customer_index += 1

print("--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {total_bills} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue:,} VND.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {large_bills} hóa đơn.")

if total_bills > 0:
    percentage = (large_bills / total_bills) * 100
    print(f"Tỷ lệ hóa đơn lớn đạt: {percentage:.1f}% trên tổng số đơn hàng.")
else:
    print("Tỷ lệ hóa đơn lớn đạt: 0.0% trên tổng số đơn hàng.")