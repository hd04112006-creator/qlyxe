# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import plate_recognition
import database
from datetime import datetime
import threading

# ================== Tạo bảng database ==================

database.tao_bang()

# ================== giao diện ==================

BG = "#8B4F2B"
BG_DARK = "#6F3D1F"
CARD = "#F3E2CF"
CARD_LIGHT = "#F8EFE3"
ACCENT = "#3B1F10"
TEXT_LIGHT = "#FFF7EE"
TEXT_DARK = "#2B1A12"

root = tk.Tk()
root.title("Hệ thống quản lý xe")
root.geometry("1100x680")
root.configure(bg=BG)

style = ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    background=CARD,
    fieldbackground=CARD,
    foreground=TEXT_DARK,
    rowheight=30,
    font=("Segoe UI", 10)
)
style.configure(
    "Treeview.Heading",
    background=BG_DARK,
    foreground="white",
    font=("Segoe UI", 10, "bold")
)
style.map("Treeview.Heading", background=[("active", BG_DARK)])
style.layout("Hidden.TNotebook.Tab", [])
style.configure("Hidden.TNotebook", tabposition="n")
# ================== SHARED ==================

nguoi_dung_hien_tai = {"id": None, "username": None, "role": None}


def hien_thi_khung(frame):
    for f in (khung_dang_nhap, khung_admin, khung_khach):
        f.pack_forget()
    frame.pack(fill="both", expand=True)


# ================== Đăng nhập ==================

khung_dang_nhap = tk.Frame(root, bg=BG)

tieu_de_dang_nhap = tk.Label(
    khung_dang_nhap,
    text="Đăng nhập hệ thống",
    font=("Segoe UI", 22, "bold"),
    fg=TEXT_LIGHT,
    bg=BG
)
tieu_de_dang_nhap.pack(pady=(40, 20))

the_dang_nhap = tk.Frame(khung_dang_nhap, bg=CARD, padx=30, pady=25)
the_dang_nhap.pack()

nhan_ten_dang_nhap = tk.Label(the_dang_nhap, text="Tên đăng nhập", bg=CARD, fg=TEXT_DARK, font=("Segoe UI", 11, "bold"))
nhan_ten_dang_nhap.grid(row=0, column=0, sticky="w", pady=(0, 6))
ten_dang_nhap = tk.Entry(the_dang_nhap, font=("Segoe UI", 11), width=25)
ten_dang_nhap.grid(row=1, column=0, pady=(0, 12))

nhan_mat_khau = tk.Label(the_dang_nhap, text="Mật khẩu", bg=CARD, fg=TEXT_DARK, font=("Segoe UI", 11, "bold"))
nhan_mat_khau.grid(row=2, column=0, sticky="w", pady=(0, 6))
mat_khau = tk.Entry(the_dang_nhap, font=("Segoe UI", 11), width=25, show="*")
mat_khau.grid(row=3, column=0, pady=(0, 12))

thong_bao_loi_dang_nhap = tk.Label(the_dang_nhap, text="", bg=CARD, fg="#b91c1c", font=("Segoe UI", 10, "bold"))
thong_bao_loi_dang_nhap.grid(row=4, column=0, pady=(0, 8))

goi_y_dang_nhap = tk.Label(
    the_dang_nhap,
    text="Nguyễn Hoài Dương",
    bg=CARD,
    fg="#7c4a2e",
    font=("Segoe UI", 9)
)
goi_y_dang_nhap.grid(row=5, column=0, pady=(0, 10))


def xu_ly_dang_nhap():
    username = ten_dang_nhap.get().strip()
    password = mat_khau.get().strip()

    user = database.lay_nguoi_dung(username, password)
    if not user:
        thong_bao_loi_dang_nhap.config(text="Sai tài khoản hoặc mật khẩu")
        return

    nguoi_dung_hien_tai["id"], nguoi_dung_hien_tai["username"], nguoi_dung_hien_tai["role"] = user
    thong_bao_loi_dang_nhap.config(text="")

    if nguoi_dung_hien_tai["role"] == "admin":
        tai_bang()
        tai_bao_loi_admin()
        hien_thi_khung(khung_admin)
    else:
        tai_bao_loi_khach()
        hien_thi_khung(khung_khach)


nut_dang_nhap = tk.Button(
    the_dang_nhap,
    text="Đăng nhập",
    bg=ACCENT,
    fg=TEXT_LIGHT,
    font=("Segoe UI", 11, "bold"),
    width=18,
    relief="flat",
    command=xu_ly_dang_nhap
)
nut_dang_nhap.grid(row=6, column=0, pady=(6, 0))

# ================== ADMIN ==================

khung_admin = tk.Frame(root, bg=BG)

thanh_tren_admin = tk.Frame(khung_admin, bg=BG)
thanh_tren_admin.pack(pady=(10, 0), fill="x")


def dang_xuat():
    nguoi_dung_hien_tai["id"] = None
    nguoi_dung_hien_tai["username"] = None
    nguoi_dung_hien_tai["role"] = None
    ten_dang_nhap.delete(0, tk.END)
    mat_khau.delete(0, tk.END)
    hien_thi_khung(khung_dang_nhap)


nut_menu = tk.Button(
    thanh_tren_admin,
    text="☰",
    bg=TEXT_LIGHT,
    fg=ACCENT,
    font=("Segoe UI", 12, "bold"),
    width=3,
    relief="flat"
)
nut_menu.pack(side="left", padx=(20, 10))

tieu_de_admin = tk.Label(
    thanh_tren_admin,
    text="Hệ thống quản lý xe",
    font=("Segoe UI", 22, "bold"),
    fg=TEXT_LIGHT,
    bg=BG
)
tieu_de_admin.pack(side="left")

nut_dang_xuat = tk.Button(
    thanh_tren_admin,
    text="Đăng xuất",
    bg=TEXT_LIGHT,
    fg=ACCENT,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    command=dang_xuat
)
nut_dang_xuat.pack(side="right", padx=30)

khung_menu = tk.Frame(khung_admin, bg=BG_DARK)


def bat_tat_menu():
    if khung_menu.winfo_ismapped():
        khung_menu.pack_forget()
    else:
        khung_menu.pack(fill="x", padx=20, pady=(5, 10))


nut_menu.config(command=bat_tat_menu)


def den_bai_xe():
    bang_tab.select(tab_bai_xe)
    khung_menu.pack_forget()


def den_bao_loi():
    bang_tab.select(tab_bao_loi)
    khung_menu.pack_forget()


nut_bai_xe = tk.Button(
    khung_menu,
    text="Bãi xe",
    bg=TEXT_LIGHT,
    fg=ACCENT,
    font=("Segoe UI", 10, "bold"),
    width=10,
    relief="flat",
    command=den_bai_xe
)
nut_bai_xe.pack(side="left", padx=6, pady=6)

nut_bao_loi = tk.Button(
    khung_menu,
    text="Báo lỗi",
    bg=TEXT_LIGHT,
    fg=ACCENT,
    font=("Segoe UI", 10, "bold"),
    width=10,
    relief="flat",
    command=den_bao_loi
)
nut_bao_loi.pack(side="left", padx=6, pady=6)

bang_tab = ttk.Notebook(khung_admin, style="Hidden.TNotebook")
bang_tab.pack(padx=20, pady=10, fill="both", expand=True)

# =====  Bãi xe =====

tab_bai_xe = tk.Frame(bang_tab, bg=BG)
bang_tab.add(tab_bai_xe, text="Bãi xe")

khung_nut = tk.Frame(tab_bai_xe, bg=BG)
khung_nut.pack(pady=10)

nhan_loai_xe = tk.Label(khung_nut, text="Loại xe", bg=BG, fg=TEXT_LIGHT, font=("Segoe UI", 11, "bold"))
nhan_loai_xe.grid(row=0, column=0, padx=10, sticky="e")

chon_loai_xe = ttk.Combobox(
    khung_nut,
    values=["Xe máy", "Ô tô"],
    state="readonly",
    width=10
)
chon_loai_xe.current(0)
chon_loai_xe.grid(row=0, column=1, padx=10, sticky="w")


def quet_anh():
    path = filedialog.askopenfilename(
        filetypes=[("Image", "*.jpg *.png *.jpeg")]
    )

    if not path:
        return

    # Disable button to prevent multiple clicks
    nut_quet.config(state="disabled", text="⌛ Đang quét...")
    
    def worker():
        try:
            plate = plate_recognition.nhan_dien_tu_anh(path)
            
            # Update GUI from thread
            def update_gui():
                if plate:
                    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    loai_xe = chon_loai_xe.get()
                    database.them_xe(plate, loai_xe, time_now, database.STATUS_IN)
                    tai_bang()
                    messagebox.showinfo("Thành công", f"Đã nhận diện: {plate}")
                else:
                    messagebox.showwarning("Thất bại", "Không thể nhận diện biển số")
                
                nut_quet.config(state="normal", text="🔎  Quét biển")
            
            root.after(0, update_gui)
            
        except Exception as e:
            root.after(0, lambda: messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {str(e)}"))
            root.after(0, lambda: nut_quet.config(state="normal", text="🔎  Quét biển"))

    threading.Thread(target=worker, daemon=True).start()


nut_quet = tk.Button(
    khung_nut,
    text="🔎  Quét biển",
    bg=TEXT_LIGHT,
    fg=ACCENT,
    font=("Segoe UI", 12, "bold"),
    width=16,
    relief="flat",
    activebackground=TEXT_LIGHT,
    activeforeground=ACCENT,
    command=quet_anh
)
nut_quet.grid(row=0, column=2, padx=10)


def xe_ra():
    plate = o_bien_so.get().strip()

    if plate == "":
        return

    time_out = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    database.xe_ra(plate, time_out)

    tai_bang()

    o_bien_so.delete(0, tk.END)


def chon_xe(event):
    selected = bang_xe.focus()
    values = bang_xe.item(selected, "values")

    if values:
        o_bien_so.delete(0, tk.END)
        o_bien_so.insert(0, values[1])


o_bien_so = tk.Entry(
    khung_nut,
    font=("Segoe UI", 12),
    width=18,
    relief="flat",
    bg="#FFF4E8",
    fg=TEXT_DARK
)
o_bien_so.grid(row=0, column=3, padx=10)

nut_xe_ra = tk.Button(
    khung_nut,
    text="🚗  Xe ra",
    bg=ACCENT,
    fg=TEXT_LIGHT,
    font=("Segoe UI", 12, "bold"),
    width=12,
    relief="flat",
    activebackground=ACCENT,
    activeforeground=TEXT_LIGHT,
    command=xe_ra
)
nut_xe_ra.grid(row=0, column=4, padx=10)

columns = ("ID", "Biển số", "Loại xe", "Thời gian vào", "Thời gian ra", "Trạng thái")

khung_bang = tk.Frame(tab_bai_xe, bg=CARD, highlightbackground=BG_DARK, highlightthickness=2)
khung_bang.pack(padx=30, pady=20, fill="both", expand=True)

bang_xe = ttk.Treeview(khung_bang, columns=columns, show="headings")

for col in columns:
    bang_xe.heading(col, text=col)
    bang_xe.column(col, width=160, anchor="center")

bang_xe.column("ID", width=60, anchor="center")
bang_xe.column("Biển số", width=140, anchor="center")
bang_xe.column("Loại xe", width=140, anchor="center")
bang_xe.column("Trạng thái", width=120, anchor="center")

bang_xe.tag_configure("even", background=CARD)
bang_xe.tag_configure("odd", background=CARD_LIGHT)

bang_xe.pack(padx=6, pady=6, fill="both", expand=True)
bang_xe.bind("<ButtonRelease-1>", chon_xe)


def tai_bang():
    for row in bang_xe.get_children():
        bang_xe.delete(row)

    rows = database.lay_xe_dang_gui()

    for i, r in enumerate(rows):
        tag = "even" if i % 2 == 0 else "odd"
        bang_xe.insert("", tk.END, values=r, tags=(tag,))


# ===== Tab 2: Báo lỗi =====

tab_bao_loi = tk.Frame(bang_tab, bg=BG)
bang_tab.add(tab_bao_loi, text="Báo lỗi")

thanh_bao_loi = tk.Frame(tab_bao_loi, bg=BG)
thanh_bao_loi.pack(pady=10)

nut_tai_bao_loi = tk.Button(
    thanh_bao_loi,
    text="Tải lại",
    bg=TEXT_LIGHT,
    fg=ACCENT,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    command=lambda: tai_bao_loi_admin()
)
nut_tai_bao_loi.grid(row=0, column=0, padx=6)

nhan_trang_thai = tk.Label(thanh_bao_loi, text="Trạng thái", bg=BG, fg=TEXT_LIGHT, font=("Segoe UI", 10, "bold"))
nhan_trang_thai.grid(row=0, column=1, padx=(20, 6))

chon_trang_thai = ttk.Combobox(
    thanh_bao_loi,
    values=[database.REPORT_PENDING, database.REPORT_IN_PROGRESS, database.REPORT_DONE],
    state="readonly",
    width=16
)
chon_trang_thai.current(0)
chon_trang_thai.grid(row=0, column=2, padx=6)


def cap_nhat_trang_thai_bao_loi():
    selected = bang_bao_loi.focus()
    values = bang_bao_loi.item(selected, "values")
    if not values:
        return
    report_id = values[0]
    new_status = chon_trang_thai.get()
    database.cap_nhat_trang_thai_bao_loi(report_id, new_status)
    tai_bao_loi_admin()


nut_cap_nhat = tk.Button(
    thanh_bao_loi,
    text="Cập nhật",
    bg=ACCENT,
    fg=TEXT_LIGHT,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    command=cap_nhat_trang_thai_bao_loi
)
nut_cap_nhat.grid(row=0, column=3, padx=6)

cot_bao_loi = ("ID", "Khách", "Biển số", "Thời gian", "Ghi chú", "Trạng thái")

khung_bao_loi = tk.Frame(tab_bao_loi, bg=CARD, highlightbackground=BG_DARK, highlightthickness=2)
khung_bao_loi.pack(padx=30, pady=10, fill="both", expand=True)

bang_bao_loi = ttk.Treeview(khung_bao_loi, columns=cot_bao_loi, show="headings")

for col in cot_bao_loi:
    bang_bao_loi.heading(col, text=col)
    bang_bao_loi.column(col, width=160, anchor="center")

bang_bao_loi.column("ID", width=60)
bang_bao_loi.column("Khách", width=120)
bang_bao_loi.column("Biển số", width=120)
bang_bao_loi.column("Trạng thái", width=120)
bang_bao_loi.column("Ghi chú", width=260, anchor="w")

bang_bao_loi.tag_configure("even", background=CARD)
bang_bao_loi.tag_configure("odd", background=CARD_LIGHT)

bang_bao_loi.pack(padx=6, pady=6, fill="both", expand=True)


def tai_bao_loi_admin():
    for row in bang_bao_loi.get_children():
        bang_bao_loi.delete(row)

    rows = database.lay_bao_loi()

    for i, r in enumerate(rows):
        tag = "even" if i % 2 == 0 else "odd"
        bang_bao_loi.insert("", tk.END, values=r, tags=(tag,))


# ================== CUSTOMER ==================

khung_khach = tk.Frame(root, bg=BG)

thanh_tren_khach = tk.Frame(khung_khach, bg=BG)
thanh_tren_khach.pack(pady=(10, 0), fill="x")

tieu_de_khach = tk.Label(
    thanh_tren_khach,
    text="Báo lỗi mất xe",
    font=("Segoe UI", 22, "bold"),
    fg=TEXT_LIGHT,
    bg=BG
)
tieu_de_khach.pack(side="left", padx=30)

nut_dang_xuat_khach = tk.Button(
    thanh_tren_khach,
    text="Đăng xuất",
    bg=TEXT_LIGHT,
    fg=ACCENT,
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    command=dang_xuat
)
nut_dang_xuat_khach.pack(side="right", padx=30)

the_khach = tk.Frame(khung_khach, bg=CARD, padx=25, pady=20)
the_khach.pack(pady=10)

nhan_bien_so = tk.Label(the_khach, text="Biển số", bg=CARD, fg=TEXT_DARK, font=("Segoe UI", 11, "bold"))
nhan_bien_so.grid(row=0, column=0, sticky="w")
o_bien_so_khach = tk.Entry(the_khach, font=("Segoe UI", 11), width=24)
o_bien_so_khach.grid(row=1, column=0, pady=(6, 12))

nhan_ghi_chu = tk.Label(the_khach, text="Ghi chú", bg=CARD, fg=TEXT_DARK, font=("Segoe UI", 11, "bold"))
nhan_ghi_chu.grid(row=2, column=0, sticky="w")
o_ghi_chu = tk.Text(the_khach, font=("Segoe UI", 10), width=32, height=4)
o_ghi_chu.grid(row=3, column=0, pady=(6, 12))

thong_bao_gui = tk.Label(the_khach, text="", bg=CARD, fg="#15803d", font=("Segoe UI", 10, "bold"))
thong_bao_gui.grid(row=4, column=0, pady=(0, 8))


def gui_bao_loi():
    plate = o_bien_so_khach.get().strip()
    note = o_ghi_chu.get("1.0", tk.END).strip()

    if plate == "":
        thong_bao_gui.config(text="Vui lòng nhập biển số", fg="#b91c1c")
        return

    time_reported = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    database.them_bao_loi(nguoi_dung_hien_tai["id"], plate, note, time_reported)

    o_bien_so_khach.delete(0, tk.END)
    o_ghi_chu.delete("1.0", tk.END)
    thong_bao_gui.config(text="Đã gửi báo lỗi", fg="#15803d")

    tai_bao_loi_khach()


nut_gui = tk.Button(
    the_khach,
    text="Gửi báo lỗi",
    bg=ACCENT,
    fg=TEXT_LIGHT,
    font=("Segoe UI", 11, "bold"),
    relief="flat",
    command=gui_bao_loi
)
nut_gui.grid(row=5, column=0)

nhan_lich_su = tk.Label(khung_khach, text="Lịch sử báo lỗi", bg=BG, fg=TEXT_LIGHT, font=("Segoe UI", 12, "bold"))
nhan_lich_su.pack(pady=(10, 0))

cot_bao_loi_khach = ("ID", "Biển số", "Thời gian", "Ghi chú", "Trạng thái")

khung_bao_loi_khach = tk.Frame(khung_khach, bg=CARD, highlightbackground=BG_DARK, highlightthickness=2)
khung_bao_loi_khach.pack(padx=30, pady=10, fill="both", expand=True)

bang_bao_loi_khach = ttk.Treeview(khung_bao_loi_khach, columns=cot_bao_loi_khach, show="headings")

for col in cot_bao_loi_khach:
    bang_bao_loi_khach.heading(col, text=col)
    bang_bao_loi_khach.column(col, width=180, anchor="center")

bang_bao_loi_khach.column("ID", width=60)
bang_bao_loi_khach.column("Biển số", width=120)
bang_bao_loi_khach.column("Ghi chú", width=260, anchor="w")

bang_bao_loi_khach.tag_configure("even", background=CARD)
bang_bao_loi_khach.tag_configure("odd", background=CARD_LIGHT)

bang_bao_loi_khach.pack(padx=6, pady=6, fill="both", expand=True)


def tai_bao_loi_khach():
    for row in bang_bao_loi_khach.get_children():
        bang_bao_loi_khach.delete(row)

    rows = database.lay_bao_loi_theo_khach(nguoi_dung_hien_tai["id"]) if nguoi_dung_hien_tai["id"] else []

    for i, r in enumerate(rows):
        tag = "even" if i % 2 == 0 else "odd"
        bang_bao_loi_khach.insert("", tk.END, values=r, tags=(tag,))


# ================== START ==================

hien_thi_khung(khung_dang_nhap)

root.mainloop()
