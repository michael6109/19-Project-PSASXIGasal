import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Raport Digital")
root.geometry("700x500")

# Tempat nyimpen data
data_siswa = []

# =================== FUNGSI PINDAH FRAME ===================
def ganti_hal(frame):
    frame.tkraise()

# =================== BUAT SEMUA FRAME ===================
hal_login = tk.Frame(root)
hal_menu = tk.Frame(root)
hal_input = tk.Frame(root)
hal_tampil = tk.Frame(root)
hal_laporan = tk.Frame(root)

for f in (hal_login, hal_menu, hal_input, hal_tampil, hal_laporan):
    f.grid(row=0, column=0, sticky="nsew")

# =================== 1. HALAMAN LOGIN ===================
tk.Label(hal_login, text="LOGIN", font=("Arial", 18, "bold")).pack(pady=20)

tk.Label(hal_login, text="Username").pack()
e_user = tk.Entry(hal_login)
e_user.pack()

tk.Label(hal_login, text="Password").pack()
e_pass = tk.Entry(hal_login, show="*")
e_pass.pack()

pesan = tk.Label(hal_login, text="")
pesan.pack(pady=5)

def login():
    if e_user.get() == "guru" and e_pass.get() == "123":
        ganti_hal(hal_menu)
        pesan.config(text="")
    else:
        pesan.config(text="Salah! (user=guru, pass=123)", fg="red")

tk.Button(hal_login, text="Masuk", command=login).pack(pady=10)

# =================== 2. HALAMAN MENU ===================
tk.Label(hal_menu, text="MENU UTAMA", font=("Arial", 18, "bold")).pack(pady=20)

tk.Button(hal_menu, text="Input Nilai", width=25, command=lambda:ganti_hal(hal_input)).pack(pady=10)
tk.Button(hal_menu, text="Tampil Data", width=25, command=lambda:ganti_hal(hal_tampil)).pack(pady=10)
tk.Button(hal_menu, text="Laporan Kelas", width=25, command=lambda:ganti_hal(hal_laporan)).pack(pady=10)
tk.Button(hal_menu, text="Logout", width=25, command=lambda:ganti_hal(hal_login)).pack(pady=10)

# =================== 3. HALAMAN INPUT ===================
tk.Label(hal_input, text="INPUT NILAI", font=("Arial", 18, "bold")).pack(pady=10)

tk.Label(hal_input, text="Nama").pack()
in_nama = tk.Entry(hal_input)
in_nama.pack()

tk.Label(hal_input, text="NIS").pack()
in_nis = tk.Entry(hal_input)
in_nis.pack()

tk.Label(hal_input, text="Kelas").pack()
in_kelas = tk.Entry(hal_input)
in_kelas.pack()

# daftar mapel
mapel = [
    'Informatika',
    'Matematika',
    'IPA',
    'IPS',
]

entry_nilai = {}

tk.Label(hal_input, text="Nilai Mata Pelajaran:").pack(pady=5)

for m in mapel:
    tk.Label(hal_input, text=m).pack()
    x = tk.Entry(hal_input)
    x.pack()
    entry_nilai[m] = x

info_simpan = tk.Label(hal_input, text="")
info_simpan.pack(pady=5)

def simpan():
    total = 0
    for m in mapel:
        nilai = entry_nilai[m].get()
        if nilai.isdigit():
            total = total + int(nilai)
        else:
            total = total + 0

    rata = total / len(mapel)

    data_siswa.append({
        "nama": in_nama.get(),
        "nis": in_nis.get(),
        "kelas": in_kelas.get(),
        "rata": rata
    })

    info_simpan.config(text="Data Disimpan!", fg="green")

tk.Button(hal_input, text="Simpan", command=simpan).pack(pady=5)
tk.Button(hal_input, text="Kembali", command=lambda:ganti_hal(hal_menu)).pack()

# =================== 4. HALAMAN TAMPIL DATA ===================
tk.Label(hal_tampil, text="DATA SISWA", font=("Arial", 18, "bold")).pack(pady=10)

kolom = ["NIS", "Nama", "Kelas", "Rata-rata"]
tabel = ttk.Treeview(hal_tampil, columns=kolom, show="headings", height=12)

for k in kolom:
    tabel.heading(k, text=k)
    tabel.column(k, width=150)

tabel.pack(pady=10)

def muat():
    for i in tabel.get_children(): 
        tabel.delete(i)
    for s in data_siswa:
        tabel.insert("", "end", values=(s["nis"], s["nama"], s["kelas"], s["rata"]))

tk.Button(hal_tampil, text="Muat Ulang", command=muat).pack()
tk.Button(hal_tampil, text="Kembali", command=lambda:ganti_hal(hal_menu)).pack(pady=5)

# =================== 5. HALAMAN LAPORAN ===================
tk.Label(hal_laporan, text="LAPORAN KELAS", font=("Arial", 18, "bold")).pack(pady=10)

lap_tabel = ttk.Treeview(hal_laporan, columns=kolom, show="headings", height=12)
for k in kolom:
    lap_tabel.heading(k, text=k)
    lap_tabel.column(k, width=150)
lap_tabel.pack(pady=10)

jumlah_siswa = tk.Label(hal_laporan, text="")
jumlah_siswa.pack()
rata_kelas = tk.Label(hal_laporan, text="")
rata_kelas.pack()

def buat_laporan():
    for i in lap_tabel.get_children():
        lap_tabel.delete(i)

    total = 0
    for s in data_siswa:
        lap_tabel.insert("", "end", values=(s["nis"], s["nama"], s["kelas"], s["rata"]))
        total = total + s["rata"]

    if len(data_siswa) > 0:
        nilai_rata = total / len(data_siswa)
    else:
        nilai_rata = 0

    jumlah_siswa.config(text="Jumlah siswa: " + str(len(data_siswa)))
    rata_kelas.config(text="Rata-rata kelas: " + str(nilai_rata))

tk.Button(hal_laporan, text="Tampilkan Laporan", command=buat_laporan).pack(pady=5)
tk.Button(hal_laporan, text="Kembali", command=lambda:ganti_hal(hal_menu)).pack(pady=5)

# mulai dari login
ganti_hal(hal_login)
root.mainloop()