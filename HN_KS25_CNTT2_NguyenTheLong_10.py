from tabulate import tabulate


class Patient():

    def __init__(self, id, name, age, disease_name, examination_fee, medicine_fee, test_fee, insurance_discount):
        self.id = id
        self.name = name
        self.age = age
        self.disease_name = disease_name
        self.examination_fee = examination_fee
        self.medicine_fee = medicine_fee
        self.test_fee = test_fee
        self.insurance_discount = insurance_discount
        self.total_hospital_fee = 0
        self.fee_type = ""

        self.calculate_hospital_fee()
        self.classify_fee()

    
    def calculate_hospital_fee(self):
        total_fee = self.examination_fee + self.medicine_fee + self.test_fee - self.insurance_discount
        if total_fee < 0:
            self.total_hospital_fee = 0
        else:
            self.total_hospital_fee = total_fee
    

    def classify_fee(self):
        if self.total_hospital_fee >= 5_000_000:
            self.fee_type = "Rất cao"
        elif self.total_hospital_fee >= 2_000_000:
            self.fee_type = "Cao"
        elif self.total_hospital_fee >= 500_000:
            self.fee_type = "Trung bình"
        else:
            self.fee_type = "Thấp"
        

class PatientManager():
    def __init__(self):
        self.patients = [
            Patient("PAT01", "Nguyen The Long", 18, "Đau bụng", 300_000, 200_000, 150_000, 500_000)
        ]


    def show_all(self):

        if len(self.patients) == 0:
            print("Danh sách bệnh nhân hiện đang trống !")
            return
        
        data = []
        headers = ["Mã bệnh nhân", "Họ tên bệnh nhân", "Tuổi", "Tên bệnh / Lý do khám", "Phí khám", "Phí thuốc", "Phí xét nghiệm", "Bảo hiểm hỗ trợ", "Tổng viện phí", "Phân loại viện phí"]
        for patient in self.patients:
            data.append([
                patient.id,
                patient.name,
                patient.age,
                patient.disease_name,
                patient.examination_fee,
                patient.medicine_fee,
                patient.test_fee,
                patient.insurance_discount,
                patient.total_hospital_fee,
                patient.fee_type
            ])

        print(tabulate(data, headers=headers, tablefmt="github"))


    @staticmethod
    def find_patient_by_id(patients_list, patient_id):
        for patient in patients_list:
            if patient.id == patient_id:
                return patient
        return None


    def add_patient(self):

        while True:

            patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

            if not patient_id:
                print("Mã bệnh nhân không được rỗng !")
                continue

            existed_patient = self.find_patient_by_id(self.patients, patient_id)

            if existed_patient:
                print("Mã bệnh nhân không được trùng !")
                continue

            break

        while True:

            patient_name = input("Nhập tên bệnh nhân: ").strip().title()

            if not patient_name:
                print("Họ tên bệnh nhân không được rỗng !")
                continue

            break

        while True:

            disease_name = input("Nhập tên bệnh hoặc lý do khám: ").strip().capitalize()

            if not disease_name:
                print("Tên bệnh hoặc lí do khám không được để trống !")
                continue

            break

        while True:

            try:
                age = int(input("Nhập tuổi: "))

                if age < 0 or age > 120:
                    print("Tuổi phải từ 0 đến 120")
                    continue

                break

            except ValueError:
                print("Tuổi phải là số nguyên !")

        while True:
            try:
                examination_fee = float(input("Nhập phí khám: "))

                medicine_fee = float(input("Nhập phí thuốc: "))

                test_fee = float(input("Nhập phí xét nghiệm: "))

                insurance_discount = float(input("Nhập phí bảo hiểm hỗ trợ: "))

                if examination_fee < 0 or medicine_fee < 0 or test_fee < 0 or insurance_discount < 0:
                    print("Phí khám, Phí thuốc, Phí xét nghiệm, Bảo hiểm hỗ trợ phải lớn hơn 0")
                    continue

                break

            except ValueError:
                print("Không được nhập chữ. Vui lòng nhập lại !")


        self.patients.append(
            Patient(
                patient_id, patient_name, age, disease_name, examination_fee, medicine_fee, test_fee, insurance_discount
            )
        )

        print("Thêm bệnh nhân thành công")

    
    def update_patient(self):

        while True:

            patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

            if not patient_id:
                print("Mã bệnh nhân không được rỗng !")
                continue

            existed_patient = self.find_patient_by_id(self.patients, patient_id)

            if existed_patient is None:
                print("Không tìm thấy bệnh nhân cần cập nhật")
                return

            break

        while True:
            try:
                new_examination_fee = float(input("Nhập phí khám mới: "))

                new_medicine_fee = float(input("Nhập phí thuốc mới: "))

                new_test_fee = float(input("Nhập phí xét nghiệm mới: "))

                new_insurance_discount = float(input("Nhập phí bảo hiểm hỗ trợ: "))

                if new_examination_fee < 0 or new_medicine_fee < 0 or new_test_fee < 0 or new_insurance_discount < 0:
                    print("Phí khám, Phí thuốc, Phí xét nghiệm, Bảo hiểm hỗ trợ phải lớn hơn 0")
                    continue

                break

            except ValueError:
                print("Không được nhập chữ. Vui lòng nhập lại !")


        existed_patient.examination_fee = new_examination_fee
        existed_patient.medicine_fee = new_medicine_fee
        existed_patient.test_fee = new_test_fee
        existed_patient.insurance_discount = new_insurance_discount
        existed_patient.calculate_hospital_fee()
        existed_patient.classify_fee()

        print("Cập nhật viện phí thành công !")


    def delete_patient(self):

        while True:

            patient_id = input("Nhập mã bệnh nhân cần xóa: ").strip().upper()

            if not patient_id:
                print("Mã bệnh nhân không được rỗng !")
                continue

            existed_patient = self.find_patient_by_id(self.patients, patient_id)

            if existed_patient is None:
                print("Không tìm thấy bệnh nhân cần cập nhật")
                return

            break

        confirm = input("Bạn có chắc chắn muốn xóa bệnh nhân này không ? (Y/N): ").upper().strip()
        
        if confirm == "Y":
            self.patients.remove(existed_patient)
            print("Xóa bệnh nhân thành công !")
        elif confirm == "N":
            print("Đã hủy xóa bệnh nhân !")
        else:
            print("Lựa chọn không hợp lệ !")

    
    def search_patient(self):

        while True:
            print("""
====== TÌM KIẾM BỆNH NHÂN ======
1. Tìm kiếm theo tên
2. Tìm kiếm theo tên bệnh
3. Thoát
================================
    """)
            
            headers = ["Mã bệnh nhân", "Họ tên bệnh nhân", "Tuổi", "Tên bệnh / Lý do khám", "Phí khám", "Phí thuốc", "Phí xét nghiệm", "Bảo hiểm hỗ trợ", "Tổng viện phí", "Phân loại viện phí"]
            
            try:
                choice = int(input("Nhập lựa chọn của bạn: "))
            except ValueError:
                print("Vui lòng nhập số để lựa chọn !")
                continue

            match choice:
                case 1:

                    key_word = input("Nhập tên bệnh nhân: ").strip().upper()

                    find_list = []

                    for patient in self.patients:
                        if key_word in patient.name.upper():
                            find_list.append([
                                patient.id,
                                patient.name,
                                patient.age,
                                patient.disease_name,
                                patient.examination_fee,
                                patient.medicine_fee,
                                patient.test_fee,
                                patient.insurance_discount,
                                patient.total_hospital_fee,
                                patient.fee_type
                            ])

                    if len(find_list) == 0:
                        print("không tìm thấy chủ hộ phù hợp!")
                        return
                    
                    print(tabulate(find_list, headers=headers, tablefmt="github"))

                case 2:

                    key_word = input("Nhập tên bệnh: ").strip().upper()

                    find_list = []

                    for patient in self.patients:
                        if key_word in patient.disease_name.upper():
                            find_list.append([
                                patient.id,
                                patient.name,
                                patient.age,
                                patient.disease_name,
                                patient.examination_fee,
                                patient.medicine_fee,
                                patient.test_fee,
                                patient.insurance_discount,
                                patient.total_hospital_fee,
                                patient.fee_type
                            ])

                    if len(find_list) == 0:
                        print("không tìm thấy chủ hộ phù hợp!")
                        return
                    
                    print(tabulate(find_list, headers=headers, tablefmt="github"))

                case 3:
                    print("Thoát chức năng tìm kiếm !")
                    break

                case _:
                    print("Lựa chọn không hợp lệ !")



patients_list = PatientManager()


if __name__ == "__main__":

    while True:

        print("""
================ MENU ================
1. Hiển thị danh sách bệnh nhân
2. Thêm bệnh nhân mới
3. Cập nhật viện phí bệnh nhân
4. Xóa bệnh nhân
5. Tìm kiếm bệnh nhân
6. Thoát
=====================================
""")
        
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
        except ValueError:
            print("Vui lòng nhập số để lựa chọn !")
            continue

        match choice:

            case 1:
                patients_list.show_all()

            case 2:
                patients_list.add_patient()

            case 3:
                patients_list.update_patient()

            case 4:
                patients_list.delete_patient()

            case 5:
                patients_list.search_patient()

            
            case 6:
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý bệnh nhân!")
                break
            case _:
                print('Vui lòng nhập lựa chọn 1 - 6 !')