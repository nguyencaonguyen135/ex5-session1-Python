WELCOME_MESSAGE = """
==================================================================
           CHÀO MỪNG ĐẾN VỚI KIOSK Y TẾ TỰ PHỤC VỤ
    Vui lòng nhập chính xác thông tin theo hướng dẫn bên dưới
==================================================================
"""
print(WELCOME_MESSAGE)


raw_name = input("1. Nhập họ và tên bệnh nhân\n   [Ví dụ: Nguyễn Văn A]: ")

raw_id = input("2. Nhập mã bệnh án nội bộ\n   [Ví dụ: BN1024 hoặc BA9901]: ")

raw_temperature = input("3. Nhập nhiệt độ cơ thể (°C) - Dùng dấu chấm cho số thập phân\n   [Ví dụ: 36.5, 37.2]: ")

raw_heart_rate = input("4. Nhập nhịp tim (nhịp/phút) - Chỉ nhập số nguyên\n   [Ví dụ: 80, 110]: ")

raw_weight = input("5. Nhập cân nặng hiện tại (kg) - Dùng dấu chấm cho số thập phân\n   [Ví dụ: 60.5, 52.0]: ")

patient_name = raw_name
patient_id = raw_id

# Chuẩn hóa và ép kiểu dữ liệu số thực/số nguyên để tránh lỗi logic tính toán về sau
body_temperature = float(raw_temperature)
heart_rate = int(raw_heart_rate)
body_weight = float(raw_weight)


# PHẦN A: In Phiếu Khám Bệnh Điện Tử (Trực quan, dễ đọc cho người bệnh)
print("                     PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print(f"  • Mã bệnh án       : {patient_id}")
print(f"  • Họ và tên        : {patient_name}")
print(f"  • Nhiệt độ cơ thể  : {body_temperature} °C")
print(f"  • Nhịp tim         : {heart_rate} nhịp/phút")
print(f"  • Cân nặng         : {body_weight} kg")
print(" Cảm ơn bạn đã khai báo! Vui lòng cầm phiếu đến phòng khám chỉ định.")

# PHẦN B: In Log hệ thống (Dành riêng cho kỹ sư IT kiểm tra kiểu dữ liệu chuẩn hóa)
print("\n" + " SYSTEM DEBUG LOG FOR IT ")
print(f"  [LOG] Biến `patient_name`     | Giá trị: {patient_name} | Kiểu: {type(patient_name)}")
print(f"  [LOG] Biến `patient_id`       | Giá trị: {patient_id} | Kiểu: {type(patient_id)}")
print(f"  [LOG] Biến `body_temperature` | Giá trị: {body_temperature}  | Kiểu: {type(body_temperature)}")
print(f"  [LOG] Biến `heart_rate`       | Giá trị: {heart_rate}    | Kiểu: {type(heart_rate)}")
print(f"  [LOG] Biến `body_weight`      | Giá trị: {body_weight}  | Kiểu: {type(body_weight)}")