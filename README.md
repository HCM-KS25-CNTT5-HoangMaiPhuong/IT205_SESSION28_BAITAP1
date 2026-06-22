# Phân Tích và Thiết Kế Giải Pháp - Hệ Thống Quản Lý Nhân Sự Rikkei Education

## 1. Sơ đồ cấu trúc kiến trúc (Architecture Structure)

Hệ thống được thiết kế dựa trên kiến trúc hướng đối tượng (OOP), sử dụng tính kế thừa đa cấp và đa kế thừa (Multiple Inheritance) để tái sử dụng mã nguồn.

```text
       [BaseEmployee] (Abstract Base Class)
       /            \
      /              \
 [Lecturer]      [AdmissionStaff]
      \              /
       \            /
     [HybridManager] (Multiple Inheritance)
```

**Vai trò của từng lớp:**
- **BaseEmployee:** Lớp trừu tượng (Abstract Base Class) đóng vai trò làm khung chuẩn cho mọi nhân sự. Lớp này định nghĩa các thuộc tính cơ bản như `company_name`, `base_salary_rate`, đóng gói (encapsulation) `__working_hours` và quy định các phương thức trừu tượng (`calculate_salary`, `update_kpi`) mà mọi lớp con phải triển khai.
- **Lecturer:** Kế thừa từ `BaseEmployee`, chuyên trách quản lý giảng viên với việc tính toán lương dựa trên ca dạy và số giờ làm việc.
- **AdmissionStaff:** Kế thừa từ `BaseEmployee`, chuyên trách quản lý nhân viên tuyển sinh với cơ chế tính lương dựa trên hoa hồng doanh số.
- **HybridManager:** Kế thừa từ cả `Lecturer` và `AdmissionStaff`, đại diện cho dòng nhân sự lai cao cấp vừa giảng dạy vừa quản lý tuyển sinh.

## 2. Báo cáo kỹ thuật

### Giải quyết xung đột thuộc tính và phương thức qua MRO
Trong Python, khi một lớp đa kế thừa như `HybridManager` gọi một phương thức (ví dụ: `calculate_salary()` hoặc `update_kpi()`), Python sử dụng **Method Resolution Order (MRO)** để quyết định thứ tự tìm kiếm phương thức. 
Thứ tự MRO của `HybridManager` là: `HybridManager` -> `Lecturer` -> `AdmissionStaff` -> `BaseEmployee` -> `object`.

Để tận dụng MRO, các lớp trong hệ thống sử dụng hàm `super()` một cách hợp tác (cooperative super calls) với `**kwargs`. Khi `HybridManager` tính lương:
1. Nó gọi `calculate_salary()` của `Lecturer`.
2. `Lecturer` tính phụ cấp ca dạy và gọi `super().calculate_salary()`, lúc này `super()` theo MRO sẽ trỏ tới `AdmissionStaff`.
3. `AdmissionStaff` tính hoa hồng và tiếp tục gọi `super().calculate_salary()`, trỏ tới `BaseEmployee`.
4. `BaseEmployee` trả về mức lương cơ sở (Lương cứng tính theo giờ).
Nhờ đó, toàn bộ công thức tính lương của cả 3 lớp cha đều được tích hợp mượt mà mà không có mã nguồn nào bị lặp lại, đồng thời giải quyết triệt để xung đột nếu có các thuộc tính trùng tên.

### Tính linh hoạt của Duck Typing trong việc giải ngân
Trong chức năng 6 (Giải ngân lương), hệ thống sử dụng một hàm độc lập `execute_payroll(payment_service, employee, amount)`. Hàm này không yêu cầu `payment_service` phải kế thừa từ một Interface hay Base Class định trước nào của hệ thống. Nó chỉ quan tâm đối tượng đó có phương thức `transfer_salary()` hay không (Nguyên lý: "Nếu nó đi như vịt và kêu như vịt, thì nó là con vịt").

**Tại sao cơ chế này tốt cho tương lai?**
Nhờ Duck Typing, Rikkei Education có thể dễ dàng tích hợp thêm vô số cổng thanh toán mới (ví dụ: Momo, VNPay, Ngân hàng số mới) mà **không cần can thiệp chỉnh sửa mã nguồn cốt lõi của hệ thống Core HR**. Chỉ cần nhà phát triển tạo một Class mới (ví dụ `MomoCorporateService`) có chứa hàm `transfer_salary()` là có thể sử dụng ngay lập tức. Điều này giúp hệ thống đạt chuẩn thiết kế Open/Closed Principle (Mở rộng thoải mái, hạn chế sửa đổi).
