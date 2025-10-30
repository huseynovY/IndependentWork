import json

students = []   
DATA_FILE = "students_data.json"


def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4, ensure_ascii=False)


def load_data():
    global students
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            students = json.load(f)
    except FileNotFoundError:
        students = []


def calc_average(grades):
    return sum(grades) / len(grades)


def get_letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"


def show_student(student):
    print(f"ID: {student['id']:<4} | Ad: {student['name']:<15} | "
          f"Orta bal: {student['average']:.2f} | Qiymət: {student['grade']}")


# ==== Əsas funksiyalar ====
def add_student():
    print("\n--- Yeni tələbə əlavə et ---")
    name = input("Tələbənin ad və soyadını daxil et: ").strip()
    try:
        s1 = float(input("İmtahan 1 balı: "))
        s2 = float(input("İmtahan 2 balı: "))
        s3 = float(input("İmtahan 3 balı: "))
    except ValueError:
        print("❌ Daxil edilən məlumat düzgün deyil! Rəqəm daxil et.")
        return

    avg = calc_average([s1, s2, s3])
    grade = get_letter_grade(avg)
    student_id = len(students) + 1

    student = {
        "id": student_id,
        "name": name,
        "scores": [s1, s2, s3],
        "average": avg,
        "grade": grade
    }
    students.append(student)
    save_data()
    print(f"✅ {name} uğurla əlavə olundu!\n")


def show_all_students():
    print("\n--- Tələbə siyahısı ---")
    if not students:
        print("Siyahı boşdur!")
        return
    for s in students:
        show_student(s)


def show_statistics():
    print("\n--- Statistik məlumatlar ---")
    if not students:
        print("Tələbə yoxdur!")
        return

    averages = [s["average"] for s in students]
    class_avg = sum(averages) / len(averages)
    highest = max(students, key=lambda s: s["average"])
    lowest = min(students, key=lambda s: s["average"])

    print(f"Ümumi tələbə sayı: {len(students)}")
    print(f"Sinif ortalaması: {class_avg:.2f}")
    print(f"Ən yüksək nəticə: {highest['name']} ({highest['average']:.2f})")
    print(f"Ən aşağı nəticə: {lowest['name']} ({lowest['average']:.2f})")


def search_student():
    print("\n--- Tələbə axtarışı ---")
    name = input("Axtardığın tələbənin adını yaz: ").strip().lower()
    found = [s for s in students if name in s["name"].lower()]

    if not found:
        print("❌ Heç bir tələbə tapılmadı.")
        return

    print(f"{len(found)} tələbə tapıldı:")
    for s in found:
        show_student(s)


def main_menu():
    load_data()
    while True:
        print("""
===============================
  🎓 TƏLƏBƏ QİYMƏT SİSTEMİ
===============================
1. Yeni tələbə əlavə et
2. Bütün tələbələri göstər
3. Statistik məlumatlara bax
4. Tələbə axtar
5. Çıxış
""")
        choice = input("Seçim et (1-5): ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            show_all_students()
        elif choice == "3":
            show_statistics()
        elif choice == "4":
            search_student()
        elif choice == "5":
            print("Proqramdan çıxılır... Uğurlar! 👋")
            break
        else:
            print("❌ Yanlış seçim, 1-5 arası rəqəm daxil et.")


if __name__ == "__main__":
    main_menu()
