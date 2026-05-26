# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.pop(3)

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)


"""
    - sẽ thêm "GE100-FAST" vào đầu danh sách express_orders 
    - vì sau khi thêm "GE100-FAST" thì idex sẽ tăng thêm 1 nên express_orders[1] sẽ sửa GE101
    - Sau khi chèn "GE100-FAST" vào đầu danh sách, "GE102-WRONG" đang nằm ở index = 2  
    - Dòng express_orders.pop(3) xóa nhầm phần tử ở chỉ số 3 (lúc này là "GE102-WRONG" do bước trên vừa sửa đè)
    - Phương thức pop() không truyền index sẽ mặc định lấy phần tử ở cuối danh sách.
"""