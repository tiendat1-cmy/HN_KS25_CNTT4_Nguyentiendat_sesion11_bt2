# Thông tin nhân viên ban đầu
# employee = {
#     "employee_id": "NV001",
#     "full_name": "Nguyễn Văn An",
#     "department": "Python Backend",
#     "status": "probation"
# }

# # Lấy mã nhân viên
# employee_id = employee[0]

# # Lấy họ tên nhân viên
# full_name = employee["name"]

# # Cập nhật trạng thái nhân viên
# employee["employee_status"] = "official"

# # Thêm lương cơ bản
# employee.append("base_salary", 15000000)

# # Xóa phòng ban
# del employee["team"]

# print("Mã nhân viên:", employee_id)
# print("Họ tên nhân viên:", full_name)
# print("Thông tin nhân viên sau xử lý:", employee)


# dictionary emloyee gồm 4 key employee_id,full_name,department,status
# dictionary lấy dữ liệu theo key- value mà dòng trên lấy theo kiểu index nên sẽ bị sai 
# dictinoary ko truy cập phần tử giống list 
# muốn lấy mã nhân viên thì chỉ cần truyền employee_id = employee["id"]
# dòng full_name gây lỗi vì phải truyền là full_name chứu không phải là name 
# key đúng để lấy họ tên nhân viên là name = employee["full_name"]
# dòng chưa cập nhật trạng thái là do nó truyền là empolyee_status còn đúng phải là status 
# muốn cập nhẩ trạng thái nhân viên dùng key status 
# dòng append gây lỗi vì dictionary ko có method append 
#  dòng gây lỗi vì dùng append sửa lại thành employee["base_salary"] = 15000000
# dòng del employee gây lỗi vì truyền team không tồn tại 
# còn muốn xóa thông tin phòng ban thì xóa department
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Lấy mã nhân viên
employee_id = employee["employee_id"]

# Lấy họ tên nhân viên
full_name = employee["full_name"]

# Cập nhật trạng thái nhân viên
employee["status"] = "official"

# Thêm lương cơ bản
employee["base_salary"] = 15000000

# Xóa phòng ban
del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)