import manager
import storage

def get_valid_number(prompt, num_type=float):
    while True:
        try:
            value = num_type(input(prompt))
            if value < 0:
                print("Vui long nhap so duong.")
                continue
            return value
        except ValueError:
            print("[Loi] Vui long nhap mot con so hop le.")

def main():
    courses = storage.load_data()
    
    while True:
        print("\n--- STUDENT GRADEBOOK CLI ---")
        print("1. Them khoa hoc")
        print("2. Xem bang diem")
        print("3. Cap nhat khoa hoc")
        print("4. Xoa khoa hoc")
        print("5. Tinh GPA (Tong & Theo ky)")
        print("6. Luu & Thoat")
        
        choice = input("Chon chuc nang (1-6): ")
        
        if choice == '1':
            code = input("Nhap ma mon: ").strip().upper()
            if manager.find_course(courses, code) != -1:
                print("[Loi] Ma mon nay da ton tai!")
                continue
                
            name = input("Nhap ten mon: ").strip()
            credits = get_valid_number("Nhap so tin chi: ", int)
            semester = input("Nhap hoc ky (VD: HK1, HK2): ").strip()
            score = get_valid_number("Nhap diem so (thang 10 hoac 4): ")
            
            new_course = {
                "code": code,
                "name": name,
                "credits": credits,
                "semester": semester,
                "score": score
            }
            courses.append(new_course)
            print("Them thanh cong!")

        elif choice == '2':
            if not courses:
                print("Bang diem trong.")
            else:
                manager.display_courses(courses)

        elif choice == '3':
            code = input("Nhap ma mon can sua: ").strip().upper()
            index = manager.find_course(courses, code)
            if index == -1:
                print("[Loi] Khong tim thay mon hoc.")
            else:
                print(f"Dang sua mon: {courses[index]['name']}")
                courses[index]['name'] = input("Ten moi: ").strip() or courses[index]['name']
                courses[index]['score'] = get_valid_number("Diem moi: ")
                print("Cap nhat thanh cong!")

        elif choice == '4':
            code = input("Nhap ma mon can xoa: ").strip().upper()
            index = manager.find_course(courses, code)
            if index != -1:
                courses.pop(index)
                print("Da xoa mon hoc.")
            else:
                print("[Loi] Khong tim thay ma mon.")

        elif choice == '5':
            if not courses:
                print("Khong co du lieu de tinh.")
                continue
            
            print(f"\nGPA Tong quat: {manager.calculate_gpa(courses)}")
            
            sem = input("Nhap ten hoc ky de tinh rieng (Enter de bo qua): ").strip()
            if sem:
                gpa_sem = manager.calculate_gpa(courses, semester=sem)
                print(f"GPA hoc ky {sem}: {gpa_sem}")

        elif choice == '6':
            storage.save_data(courses)
            print("Hen gap lai!")
            break
        
        else:
            print("[Loi] Lua chon khong hop le.")

if __name__ == "__main__":
    main()