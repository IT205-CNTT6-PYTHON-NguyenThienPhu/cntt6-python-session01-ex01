# 1.Phân tích lỗi:
# - Trace code: Chương trình chạy từ trên xuống => Nhận input (tên, tuổi, triệu chứng) => in kết quả ra màn hình
# - Không crash vì đây là lỗi logic, không phải lỗi cú pháp. Hàm print() trong Python in được mọi kiểu dữ liệu int, str,.. nên việc truyền nhầm biến không vi phạm luật của ngôn ngữ
# - Nguyên nhân: Ghép sai biến ở bước in kết quả.
# (Nhãn 'Tên' gọi biến symptom, 'Tuổi' gọi name_patient, 'Triệu chứng' gọi age)


# 2.sửa lỗi:
print("Hệ thống tiếp nhận bệnh nhân")
name_patient = input("nhập tên bệnh nhân: ")
age = int(input("Mời bạn nhập tuổi: "))
symptom = input("Mời bạn nhập triệu chứng bệnh: ")
print("Phiếu khám bệnh")
print("Tên bệnh nhân:", name_patient)
print("Tuổi:", age)
print("Triệu chứng:", symptom)