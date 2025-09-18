import tkinter as tk
from tkinter import messagebox

# ฟังก์ชันสำหรับคำนวณพื้นที่
def calculate_area():
    try:
        base = float(entry_base.get())
        height = float(entry_height.get())
        area = 0.5 * base * height
        label_result.config(text=f"พื้นที่สามเหลี่ยม: {area:.2f} ตารางหน่วย")
    except ValueError:
        messagebox.showerror("ข้อผิดพลาด", "กรุณากรอกตัวเลขให้ถูกต้อง")

# สร้างหน้าต่างหลัก
root = tk.Tk()
root.title("คำนวณพื้นที่สามเหลี่ยม")
root.geometry("300x200")

# ป้ายชื่อและช่องกรอกค่าฐาน
label_base = tk.Label(root, text="ความยาวฐาน:")
label_base.pack()
entry_base = tk.Entry(root)
entry_base.pack()

# ป้ายชื่อและช่องกรอกค่าสูง
label_height = tk.Label(root, text="ความสูง:")
label_height.pack()
entry_height = tk.Entry(root)
entry_height.pack()

# ปุ่มคำนวณ
button_calculate = tk.Button(root, text="คำนวณ", command=calculate_area)
button_calculate.pack(pady=10)

# ป้ายแสดงผลลัพธ์
label_result = tk.Label(root, text="พื้นที่สามเหลี่ยม: ")
label_result.pack()

# เริ่มต้นแอป
root.mainloop()
