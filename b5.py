import random
name_patient = input ("Nhập tên bệnh nhân : ")
year_btd = int(input("Nhập năm sinh bệnh nhân:"))
random_number = random.randint(100,999)
patient_id = f"BN{year_btd}{random_number}"
temperature = float(input("Nhập nhiệt độ cơ thể:"))
beat_heat = int(input("Nhập nhịp tim:"))
weight = float(input("Nhập cân nặng bệnh nhân:"))

print("====Phiếu khám bệnh điện tử====")
print( f"Mã bệnh nhân: {patient_id} ")
print(f"Tên bệnh nhân: {name_patient}")
print( f"Năm sinh: {year_btd}")
print( f"Nhiệt độ cơ thể: {temperature}")
print( f"Nhịp tim: {beat_heat}")
print(f"Cân nặng: {weight}")

print("====Log hệ thống====")
print( f"Mã bệnh nhân: {type(patient_id)} ")
print(f"Tên bệnh nhân: {type(name_patient)}")
print( f"Năm sinh: {type(year_btd)}")
print( f"Nhiệt độ cơ thể: {type(temperature)}")
print( f"Nhịp tim: {type(beat_heat)}")
print(f"Cân nặng: {type(weight)}")