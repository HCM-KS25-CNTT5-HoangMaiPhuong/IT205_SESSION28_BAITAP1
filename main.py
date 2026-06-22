from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, full_name, **kwargs):
        # Sử dụng cooperative super() cho đa kế thừa
        super().__init__(**kwargs)
        self._set_emp_code(emp_code)
        self.full_name = full_name
        self.__working_hours = 0  # Đóng gói: Private attribute

    def _set_emp_code(self, emp_code):
        if not self.validate_employee_code(emp_code):
            raise ValueError("Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE.")
        self._emp_code = emp_code

    @property
    def emp_code(self):
        return self._emp_code

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        # Tự động chuẩn hóa: In hoa, xóa khoảng trắng thừa
        self._full_name = value.strip().upper()

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        # Mức lương cơ sở = working_hours * base_salary_rate
        return self.working_hours * self.base_salary_rate

    @abstractmethod
    def update_kpi(self, progress):
        # Bẫy 2: Ném lỗi nếu số liệu truyền vào <= 0
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")

    def __add__(self, other):
        # Overloading toán tử cộng (+)
        if not isinstance(other, BaseEmployee):
            return NotImplemented  # Bẫy 3
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        # Overloading toán tử so sánh (<)
        if not isinstance(other, BaseEmployee):
            return NotImplemented  # Bẫy 3
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        return len(emp_code) == 10 and emp_code.startswith("RKE")

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name, **kwargs):
        super().__init__(emp_code=emp_code, full_name=full_name, **kwargs)
        self.teaching_slots = 0
        self.kpi_completion_rate = 0.0

    def calculate_salary(self):
        # Gọi calculate_salary của class tiếp theo trong MRO
        base_salary = super().calculate_salary()
        return base_salary + (self.teaching_slots * 500000)

    def update_kpi(self, progress):
        # Gọi update_kpi của class tiếp theo trong MRO để kiểm tra validate (Bẫy 2)
        super().update_kpi(progress)
        self.kpi_completion_rate = progress

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name, kpi_target=100000000, **kwargs):
        super().__init__(emp_code=emp_code, full_name=full_name, **kwargs)
        self.revenue_generated = 0
        self.kpi_target = kpi_target

    def calculate_salary(self):
        # Gọi calculate_salary của class tiếp theo trong MRO
        base_salary = super().calculate_salary()
        return base_salary + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        # Gọi update_kpi của class tiếp theo trong MRO để kiểm tra validate (Bẫy 2)
        super().update_kpi(progress)
        self.revenue_generated += progress


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name, kpi_target=100000000, **kwargs):
        # MRO xử lý gọi super() lần lượt: HybridManager -> Lecturer -> AdmissionStaff -> BaseEmployee
        super().__init__(emp_code=emp_code, full_name=full_name, kpi_target=kpi_target, **kwargs)


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(f"Ngân hàng đối tác đã giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.emp_code}.")


def execute_payroll(payment_service, employee, amount):
    try:
        # Cơ chế Duck Typing
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        # Bẫy 4: Truyền vào đối tượng không có phương thức transfer_salary
        print("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật")


def print_menu():
    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyển dụng nhân sự mới (Chọn loại hợp đồng nhân sự)")
    print("2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)")
    print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
    print("4. Tổng hợp quỹ lương và ngân sách chi trả")
    print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
    print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
    print("7. Thoát chương trình")
    print("==============================================")


def main():
    employees = []
    current_employee = None

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-7): ").strip()

        if choice == '1':
            print("--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("1. Lecturer (Giảng viên chuyên trách)")
            print("2. Admission Staff (Nhân viên Tuyển sinh)")
            print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
            emp_type = input("Chọn loại nhân sự (1-3): ").strip()
            
            if emp_type not in ['1', '2', '3']:
                print("Lựa chọn không hợp lệ!")
                continue

            emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
            full_name = input("Nhập họ và tên: ").strip()

            try:
                if emp_type == '1':
                    emp = Lecturer(emp_code=emp_code, full_name=full_name)
                    print("Tuyển dụng Giảng viên thành công!")
                elif emp_type == '2':
                    emp = AdmissionStaff(emp_code=emp_code, full_name=full_name)
                    print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
                elif emp_type == '3':
                    emp = HybridManager(emp_code=emp_code, full_name=full_name)
                    print("Tuyển dụng Quản lý Hybrid thành công!")
                
                employees.append(emp)
                current_employee = emp
                print(f"Tên nhân sự: {emp.full_name}")
            except ValueError as e:
                print(e)
            except TypeError as e:
                # Bẫy 1: Ném lỗi TypeError nếu khởi tạo trực tiếp BaseEmployee (ABC)
                print(f"Lỗi khởi tạo: {e}")

        elif choice == '2':
            if not current_employee:
                print("Chưa có nhân sự nào được chọn hoặc khởi tạo!")
                continue

            print("--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
            print(f"Loại nhân sự: {current_employee.__class__.__name__}")
            print(f"Tổ chức: {current_employee.company_name}")
            print(f"Mã nhân sự: {current_employee.emp_code}")
            print(f"Họ và tên: {current_employee.full_name}")
            print(f"Số giờ làm việc: {current_employee.working_hours} giờ")
            
            if hasattr(current_employee, 'teaching_slots'):
                print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
            if hasattr(current_employee, 'revenue_generated'):
                print(f"Doanh số mang về: {current_employee.revenue_generated:,.0f} VND")

            print("\n[Kiểm tra MRO]:")
            for cls in current_employee.__class__.mro():
                print(f" - {cls.__name__}")

        elif choice == '3':
            if not current_employee:
                print("Chưa có nhân sự nào được chọn hoặc khởi tạo!")
                continue

            print("--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
            print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
            print("2. Cập nhật tiến độ KPI / Doanh số")
            task = input("Chọn tác vụ (1-2): ").strip()

            if task == '1':
                if hasattr(current_employee, 'conduct_class'):
                    try:
                        current_employee.conduct_class()
                        print("Ghi nhận thành công! Thầy/Cô đã hoàn thành thêm 1 ca dạy.")
                        print(f"Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
                        print("Số giờ làm việc tích lũy: +2 giờ.")
                    except ValueError as e:
                        print(f"Lỗi: {e}")
                else:
                    print("Nhân sự này không có chức năng giảng dạy!")
            elif task == '2':
                try:
                    progress = float(input("Nhập giá trị KPI hoặc doanh số mới mang về: ").strip())
                    current_employee.update_kpi(progress)
                    print("Cập nhật KPI thành công!")
                    if hasattr(current_employee, 'revenue_generated'):
                        print(f"Doanh số tích lũy mới: {current_employee.revenue_generated:,.0f} VND.")
                    else:
                        print(f"Tiến độ KPI mới: {current_employee.kpi_completion_rate}%")
                except ValueError as e:
                    print(f"Lỗi: {e}")

        elif choice == '4':
            if not current_employee:
                print("Chưa có nhân sự nào được chọn hoặc khởi tạo!")
                continue

            print("--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
            print(f"Nhân sự: {current_employee.full_name} (Loại: {current_employee.__class__.__name__})")
            print(f"Mức lương cơ sở hệ thống: {current_employee.base_salary_rate:,.0f} VND")
            print(f"Số giờ làm việc tích lũy: {current_employee.working_hours} giờ")

            base_salary = current_employee.working_hours * current_employee.base_salary_rate
            print(f"Lương cứng tính theo giờ: {base_salary:,.0f} VND")

            total_salary = current_employee.calculate_salary()
            extra = total_salary - base_salary
            print(f"Phụ cấp ca dạy + Hoa hồng tuyển sinh tích hợp: {extra:,.0f} VND")
            print(f"Tổng lương thực nhận tháng này: {total_salary:,.0f} VND")

        elif choice == '5':
            if not current_employee:
                print("Chưa có nhân sự nào được chọn hoặc khởi tạo!")
                continue

            print("--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            print(f"Nhân sự hiện tại (A): {current_employee.full_name} (Giờ công: {current_employee.working_hours} giờ)")

            if len(employees) < 2:
                print("Hệ thống cần ít nhất 2 nhân sự để thực hiện so sánh!")
                continue

            print("Danh sách nhân sự:")
            for idx, emp in enumerate(employees):
                print(f"{idx + 1}. {emp.emp_code} - {emp.full_name} (Giờ công: {emp.working_hours} giờ)")

            try:
                target_idx = int(input("Chọn nhân sự đối ứng (B) từ danh sách (nhập số TT): ").strip()) - 1
                if 0 <= target_idx < len(employees):
                    target_emp = employees[target_idx]

                    # So sánh (__lt__)
                    if current_employee < target_emp:
                        comp_result = "ÍT HƠN"
                    else:
                        comp_result = "KHÔNG ÍT HƠN"
                    print(f"[Kết quả So sánh (__lt__)]: Giờ công cống hiến của nhân sự A {comp_result} nhân sự B.")

                    # Tổng hợp (__add__)
                    total_hours = current_employee + target_emp
                    print(f"[Kết quả Tổng hợp (__add__)]: Tổng số giờ làm việc của cả 2 nhân sự là: {total_hours} giờ.")
                else:
                    print("Lựa chọn không hợp lệ!")
            except ValueError:
                print("Lỗi: Số thứ tự không hợp lệ!")

        elif choice == '6':
            if not current_employee:
                print("Chưa có nhân sự nào được chọn hoặc khởi tạo!")
                continue

            print("--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
            print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
            print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
            print("3. Chi trả qua cổng lạ (Test Duck Typing Error - Bẫy 4)")
            bank_choice = input("Chọn cổng ngân hàng (1-3): ").strip()

            try:
                amount = float(input("Nhập số tiền giải ngân: ").strip())
            except ValueError:
                print("Số tiền không hợp lệ!")
                continue

            if bank_choice == '1':
                service = VietcombankCorporateService()
            elif bank_choice == '2':
                service = TechcombankCorporateService()
            elif bank_choice == '3':
                class FakeService:
                    pass
                service = FakeService()
            else:
                print("Lựa chọn không hợp lệ!")
                continue

            execute_payroll(service, current_employee, amount)

        elif choice == '7':
            print("Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break

        else:
            print("Chức năng không hợp lệ, vui lòng chọn từ 1-7.")

if __name__ == "__main__":
    main()
