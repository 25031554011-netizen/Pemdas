import customtkinter as ctk
from tkinter import messagebox
from PIL import Image, ImageTk
from datetime import datetime, timedelta

# --- SETUP CUSTOMTKINTER (PENTING!) ---
# Mode penampilan: "System" (default), "Dark", "Light"
ctk.set_appearance_mode("Light") 
# Tema warna: "blue" (default), "green", "dark-blue"
ctk.set_default_color_theme("green") 
# --------------------------------------

# --- KONFIGURASI DAN PATH ---
LOGO_PATH = "logo herday.png" 
ILLUSTRATION_PATH = "assets/wanita haid.png" 
CALENDAR_ICON_PATH = "logo herday.png" 
LOGIN_SUCCESS_IMAGE_PATH = "1000336913.png" 
HOMEPAGE_ILLUSTRATION_PATH = "assets/dino_poppy.png" 

# Warna-warna (Dikonversi untuk Skema CTk)
BAR_COLOR = "#A00B32" # Merah Marun (Digunakan sebagai text_color atau fg_color utama)
BACKGROUND_COLOR = "#F4C2C2" # Pink muda (Digunakan di Splash & Button tertentu)
HOMEPAGE_BG = "#FDF0F3"      # Warna latar belakang Homepage (putih/pink sangat muda)
WATER_CONTAINER_COLOR = "#FFFFFF" # Warna kotak background Water Tracker
WATER_GLASS_COLOR = "#90D5FF" # Warna air

# Global variable untuk menyimpan Entry widget agar bisa diakses
email_entry_ref = None
periode_length_entry = None  
cycle_length_entry = None   
period_start_entry = None    
username_entry_ref = None
password_entry_ref = None
login_username_entry_ref = None 
login_password_entry_ref = None 
date_var = None

# 🌟 DATA PENGGUNA GLOBAL (PENTING UNTUK HOMEPAGE)
USER_DATA = {
    "username": "Pengguna",
    "periode_length": 5,    
    "cycle_length": 28,     
    "last_period_date": datetime.now() - timedelta(days=30),
    "water_count": 0,
}
# ----------------------------------------------------------------------
#                         FUNGSI TRACE DAN NAVIGASI
# ----------------------------------------------------------------------

def trace_date_input(*args):
    """
    Fungsi Callback yang secara otomatis memformat input tanggal menjadi dd/mm/yyyy.
    (Tidak ada perubahan, karena hanya menggunakan tk.StringVar)
    """
    global date_var
    
    current_text = date_var.get()
    
    digits_only = ''.join(filter(str.isdigit, current_text))
    
    formatted_text = ''
    
    if len(digits_only) > 8:
        digits_only = digits_only[:8]
        
    for i, char in enumerate(digits_only):
        if i == 2 or i == 4: 
            formatted_text += '/'
        formatted_text += char
        
    if formatted_text != current_text:
        if hasattr(date_var, '_trace_id'):
            date_var.trace_remove('write', date_var._trace_id)
        
        if len(formatted_text) > 10:
            formatted_text = formatted_text[:10]
            
        date_var.set(formatted_text)
        
        date_var._trace_id = date_var.trace_add('write', trace_date_input)

# --- Navigasi (tetap sama) ---
def clear_window():
    """Membersihkan semua widget dari jendela utama (root)."""
    for widget in root.winfo_children():
        widget.destroy()

def go_to_homepage():
    tampilkan_homepage()
def kembali_ke_halaman_awal():
    tampilkan_halaman_awal()
def kembali_ke_input_email():
    tampilkan_input_email()
def kembali_ke_buat_akun():
    tampilkan_buat_akun()
def kembali_ke_siklus_1():
    tampilkan_input_siklus_1()
def kembali_ke_siklus_2():
    tampilkan_input_siklus_2()

# --- Aksi Input Siklus & Login (Tetap sama) ---

def aksi_siklus_1():
    global periode_length_entry
    try:
        days = int(periode_length_entry.get().strip())
        if 1 <= days <= 15: 
            USER_DATA["periode_length"] = days
            tampilkan_input_siklus_2() 
        else:
            messagebox.showerror("Error", "Masukkan jumlah hari yang valid (1-15 hari).")
    except ValueError:
        messagebox.showerror("Error", "Masukkan angka saja.")

def aksi_siklus_2():
    global cycle_length_entry
    try:
        days = int(cycle_length_entry.get().strip())
        if 21 <= days <= 35: 
            USER_DATA["cycle_length"] = days
            tampilkan_input_siklus_3() 
        else:
            messagebox.showerror("Error", "Masukkan panjang siklus yang valid (biasanya 21-35 hari).")
    except ValueError:
        messagebox.showerror("Error", "Masukkan angka saja.")

def aksi_siklus_3():
    global period_start_entry
    date_str = period_start_entry.get().strip()
    try:
        date_obj = datetime.strptime(date_str, '%d/%m/%Y')
        USER_DATA["last_period_date"] = date_obj
        tampilkan_halaman_sukses() 
    except ValueError:
        messagebox.showerror("Error", "Format tanggal tidak valid. Pastikan format DD/MM/YYYY dan tanggalnya valid.")

def aksi_buat_akun():
    global username_entry_ref, password_entry_ref
    username = username_entry_ref.get().strip()
    password = password_entry_ref.get() 
    if not username:
        messagebox.showerror("Error", "Username tidak boleh kosong.")
        return
    if len(password) < 6:
        messagebox.showerror("Error", "Password harus memiliki minimal 6 karakter.")
        return
    USER_DATA["username"] = username
    tampilkan_input_siklus_1() 

def aksi_login_restore():
    global login_username_entry_ref, login_password_entry_ref
    username_input = login_username_entry_ref.get().strip()
    password_input = login_password_entry_ref.get()
    VALID_USERNAME = "userherday"
    VALID_PASSWORD = "password123"
    if username_input == VALID_USERNAME and password_input == VALID_PASSWORD:
        USER_DATA["username"] = username_input
        USER_DATA["periode_length"] = 5
        USER_DATA["cycle_length"] = 28
        USER_DATA["last_period_date"] = datetime.now() - timedelta(days=20)
        tampilkan_halaman_sukses_login()
    else:
        messagebox.showerror("Login Gagal", "Username atau Password salah. Silakan coba lagi.")

def aksi_pulihkan_data():
    tampilkan_login_restore() 

def aksi_lanjut_email():
    global email_entry_ref
    if email_entry_ref:
        email = email_entry_ref.get().strip()
        if "@" in email and "." in email and len(email) > 5:
            tampilkan_buat_akun() 
        else:
            messagebox.showerror("Error", "Masukkan format email yang valid.")
    else:
        messagebox.showerror("Error", "Error: Entry email tidak ditemukan.")

def aksi_mulai_baru():
    tampilkan_registrasi_email()

# ----------------------------------------------------------------------
#                      FUNGSI LOGIKA SIKLUS (Tetap sama)
# ----------------------------------------------------------------------
def hitung_dan_tampilkan_siklus():
    last_date = USER_DATA["last_period_date"].replace(hour=0, minute=0, second=0, microsecond=0)
    cycle_len = USER_DATA["cycle_length"]
    period_len = USER_DATA["periode_length"]
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    next_expected_period = last_date + timedelta(days=cycle_len)
    days_since_last_period = (today - last_date).days
    
    if 0 <= days_since_last_period < period_len:
        period_day = days_since_last_period + 1
        status_text = f"Period:\nDay {period_day}"
        cycle_info = f"Cycle lasted {days_since_last_period} days"
    elif days_since_last_period < cycle_len:
        days_until_next_period = (next_expected_period - today).days
        status_text = "Period Coming:"
        cycle_info = f"H-{days_until_next_period} days"
    else:
        status_text = "Period Due"
        cycle_info = f"Late by {days_since_last_period - cycle_len} days"
    
    return status_text, cycle_info

# ----------------------------------------------------------------------
#                       TAMPILAN HOMEPAGE (Dikonversi)
# ----------------------------------------------------------------------
def tampilkan_homepage():
    clear_window()
    root.title("HerDay - Homepage")

    water_glasses_state = [ctk.IntVar(value=0) for _ in range(8)]
    
    def toggle_water_glass(index):
        if water_glasses_state[index].get() == 0:
            water_glasses_state[index].set(1)
            USER_DATA["water_count"] += 1
        else:
            water_glasses_state[index].set(0)
            USER_DATA["water_count"] -= 1

    # --- BAR ATAS ---
    top_bar = ctk.CTkFrame(root, fg_color="transparent")
    top_bar.pack(fill="x", padx=15, pady=(20, 10))

    ctk.CTkLabel(top_bar, text="≡", font=ctk.CTkFont("Inter", 24), text_color=BAR_COLOR).pack(side="left")
    ctk.CTkLabel(top_bar, text="🔔", font=ctk.CTkFont("Inter", 20), text_color=BAR_COLOR).pack(side="right")

    # --- KONTEN UTAMA ---
    content_frame = ctk.CTkFrame(root, fg_color="transparent")
    content_frame.pack(fill="both", expand=True, padx=15, pady=5)

    # 1. BAGIAN KIRI: SIKLUS & MOOD
    left_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
    left_frame.pack(side="left", fill="y", expand=True)

    username = USER_DATA["username"]
    ctk.CTkLabel(left_frame, text=f"Hi, {username}", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(anchor="w", pady=(0, 10))

    status_text, cycle_info = hitung_dan_tampilkan_siklus()
    
    ctk.CTkLabel(left_frame, text=status_text, font=ctk.CTkFont("Inter", 24, "bold"), text_color=BAR_COLOR).pack(anchor="w")
    ctk.CTkLabel(left_frame, text=cycle_info, font=ctk.CTkFont("Inter", 14), text_color=BAR_COLOR).pack(anchor="w")
    
    ctk.CTkButton(left_frame, text="Edit period test", font=ctk.CTkFont("Inter", 10), text_color=BAR_COLOR, fg_color="transparent", hover_color=HOMEPAGE_BG).pack(anchor="w", pady=(5, 20))
    
    # Dinosaurus (Placeholder Image)
    try:
        dino_img = Image.open(HOMEPAGE_ILLUSTRATION_PATH) 
        dino_img = dino_img.resize((100, 100), Image.Resampling.LANCZOS)
        dino_photo = ImageTk.PhotoImage(dino_img)
        dino_label = ctk.CTkLabel(left_frame, image=dino_photo, text="", fg_color="transparent")
        dino_label.image_ref = dino_photo
        dino_label.pack(anchor="w", pady=(0, 20))
    except FileNotFoundError:
        ctk.CTkLabel(left_frame, text="🦖 Dino Placeholder", font=ctk.CTkFont("Inter", 14), text_color=BAR_COLOR).pack(anchor="w", pady=(0, 20))

    # Mood Tracker (Placeholder)
    ctk.CTkLabel(left_frame, text="How are you feeling today?", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(anchor="w", pady=(10, 5))
    ctk.CTkLabel(left_frame, text="!!Select one", font=ctk.CTkFont("Inter", 10), text_color=BAR_COLOR).pack(anchor="w", pady=(0, 10))

    mood_frame = ctk.CTkFrame(left_frame, fg_color="transparent")
    mood_frame.pack(anchor="w", pady=(0, 20))
    
    moods = ["😠\nAngry", "😢\nSad", "😊\nHappy", "😟\nWorried", "😒\nBored"]
    for mood in moods:
        ctk.CTkLabel(mood_frame, text=mood, font=ctk.CTkFont("Inter", 12), text_color=BAR_COLOR, padx=5).pack(side="left")


    # 2. BAGIAN KANAN: WATER TRACKER
    right_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
    right_frame.pack(side="right", fill="both", expand=True, padx=(10, 0))

    ctk.CTkLabel(right_frame, text="Drink your water!", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(anchor="w", pady=(0, 10))

    # Water container menggunakan fg_color, border_width, corner_radius
    water_container = ctk.CTkFrame(right_frame, fg_color=WATER_CONTAINER_COLOR, border_width=1, border_color="#DDDDDD", corner_radius=10)
    water_container.pack(fill="x")

    def create_water_glass(parent_frame, glass_index, is_top_row):
        glass_frame = ctk.CTkFrame(parent_frame, fg_color=WATER_CONTAINER_COLOR)
        
        # Canvas masih diperlukan untuk menggambar bentuk kustom
        canvas_glass = ctk.CTkCanvas(glass_frame, width=60, height=80, bg=WATER_CONTAINER_COLOR, highlightthickness=0)
        
        canvas_glass.create_rectangle(10, 10, 50, 70, outline=WATER_GLASS_COLOR, width=2)
        canvas_glass.create_rectangle(11, 40, 49, 69, fill=WATER_GLASS_COLOR, outline="")

        ctk.CTkLabel(glass_frame, text="250ml", font=ctk.CTkFont("Inter", 8), text_color="#888888", fg_color=WATER_CONTAINER_COLOR).pack()
        
        def draw_star(event):
            toggle_water_glass(glass_index)
            canvas_glass.delete("star")

            if water_glasses_state[glass_index].get() == 1:
                cx, cy = 30, 55
                size = 10
                points = [
                    cx, cy - size, cx + size // 4, cy + size // 4, 
                    cx + size, cy + size // 4, cx + size // 4, cy + size // 2, 
                    cx + size // 2, cy + size, cx, cy + size // 2, 
                    cx - size // 2, cy + size, cx - size // 4, cy + size // 2, 
                    cx - size, cy + size // 4, cx - size // 4, cy + size // 4
                ]
                canvas_glass.create_polygon(points, fill="#FFD700", outline="#FFA500", tags="star")

        canvas_glass.bind("<Button-1>", draw_star)
        canvas_glass.pack()
        
        return glass_frame

    # Row 1
    row1 = ctk.CTkFrame(water_container, fg_color=WATER_CONTAINER_COLOR)
    row1.pack(pady=5)
    for i in range(4):
        glass_frame = create_water_glass(row1, i, True)
        glass_frame.pack(side="left", padx=5)

    # Row 2
    row2 = ctk.CTkFrame(water_container, fg_color=WATER_CONTAINER_COLOR)
    row2.pack(pady=5)
    for i in range(4):
        glass_frame = create_water_glass(row2, i + 4, False)
        glass_frame.pack(side="left", padx=5)

    ctk.CTkLabel(water_container, text="*Berikan bintang setiap kali kamu minum segelas air", font=ctk.CTkFont("Inter", 8, "italic"), text_color="#888888", fg_color=WATER_CONTAINER_COLOR).pack(pady=(10, 0))


    # --- BOTTOM BAR ---
    bottom_bar = ctk.CTkFrame(root, fg_color="#FFFFFF", border_width=1, border_color="#DDDDDD", corner_radius=0)
    bottom_bar.pack(side="bottom", fill="x")
    
    nav_icons = ["🏠", "📅", "❤", "💬"]
    for icon in nav_icons:
        ctk.CTkLabel(bottom_bar, text=icon, font=ctk.CTkFont("Inter", 24), text_color=BAR_COLOR, fg_color="#FFFFFF", padx=20, pady=5).pack(side="left", expand=True)

# ----------------------------------------------------------------------
#                      TAMPILAN HALAMAN APLIKASI (Dikonversi)
# ----------------------------------------------------------------------

## 🟢 FUNGSI SUKSES LOGIN
def tampilkan_halaman_sukses_login():
    clear_window()
    root.title("HerDay - Login Sukses")
    
    LOGIN_BACKGROUND_COLOR = "#F7C3C9" 
    root.configure(fg_color=LOGIN_BACKGROUND_COLOR)
    
    content_frame = ctk.CTkFrame(root, fg_color=LOGIN_BACKGROUND_COLOR)
    content_frame.pack(expand=True)

    CHECKMARK_COLOR = BAR_COLOR 
    
    canvas_check = ctk.CTkCanvas(content_frame, width=120, height=120, bg=LOGIN_BACKGROUND_COLOR, highlightthickness=0)
    canvas_check.create_oval(10, 10, 110, 110, fill="white", outline="white")
    canvas_check.create_line(35, 60, 55, 80, fill=CHECKMARK_COLOR, width=8, capstyle=ctk.ROUND) 
    canvas_check.create_line(55, 80, 85, 40, fill=CHECKMARK_COLOR, width=8, capstyle=ctk.ROUND) 
    canvas_check.pack(pady=50)

    ctk.CTkLabel(
        content_frame, 
        text="Login successful", 
        font=ctk.CTkFont("Inter", 16, "bold"), 
        fg_color=LOGIN_BACKGROUND_COLOR, 
        text_color="white"
    ).pack(pady=20)
    
    root.after(1000, tampilkan_homepage)


## 🔄 FUNGSI SUKSES REGISTRASI
def tampilkan_halaman_sukses():
    clear_window()
    root.title("HerDay - Akun Sukses")
    root.configure(fg_color=BACKGROUND_COLOR) 
    
    content_frame = ctk.CTkFrame(root, fg_color=BACKGROUND_COLOR)
    content_frame.pack(expand=True)
    
    CHECKMARK_COLOR = BAR_COLOR 

    canvas_check = ctk.CTkCanvas(content_frame, width=120, height=120, bg=BACKGROUND_COLOR, highlightthickness=0)
    canvas_check.create_oval(10, 10, 110, 110, fill="white", outline="white")
    canvas_check.create_line(35, 60, 55, 80, fill=CHECKMARK_COLOR, width=8, capstyle=ctk.ROUND) 
    canvas_check.create_line(55, 80, 85, 40, fill=CHECKMARK_COLOR, width=8, capstyle=ctk.ROUND) 
    canvas_check.pack(pady=50)

    ctk.CTkLabel(
        content_frame, 
        text="You have successfully\ncreated an account", 
        font=ctk.CTkFont("Inter", 16, "bold"), 
        fg_color=BACKGROUND_COLOR, 
        text_color="white"
    ).pack(pady=20)
    
    root.after(1000, tampilkan_homepage)


# --- Halaman Input Siklus 3/3 ---
def tampilkan_input_siklus_3():
    global period_start_entry, date_var 
    clear_window()
    root.title("HerDay - Input Siklus 3/3")
    root.configure(fg_color="white") # Set background putih
    
    # Tombol Kembali
    btn_back = ctk.CTkButton(root, text="←", command=kembali_ke_siklus_2, font=ctk.CTkFont("Inter", 20), width=40, height=40, fg_color="transparent", text_color=BAR_COLOR, hover_color="#F9F9F9")
    btn_back.place(x=10, y=10)

    content_frame = ctk.CTkFrame(root, fg_color="transparent")
    content_frame.pack(pady=100, padx=20, fill="x")

    ctk.CTkLabel(content_frame, text="3/3", font=ctk.CTkFont("Inter", 18, "bold"), text_color=BAR_COLOR).pack(pady=(20, 10))
    ctk.CTkLabel(content_frame, text="What's the start date of your period?", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(pady=(0, 30))

    date_var = ctk.StringVar(root) 
    date_var.set("dd/mm/yyyy") 
    date_var._trace_id = date_var.trace_add('write', trace_date_input) 

    period_start_entry = ctk.CTkEntry( 
        content_frame,
        textvariable=date_var, 
        font=ctk.CTkFont("Inter", 18),
        height=50,
        corner_radius=8,
        border_color=BAR_COLOR, 
        text_color="black", 
        justify="center"
    )
    period_start_entry.bind("<FocusIn>", lambda event: date_var.set('') if date_var.get() == "dd/mm/yyyy" else None)
    period_start_entry.bind("<FocusOut>", lambda event: date_var.set("dd/mm/yyyy") if not date_var.get() else None)
    
    period_start_entry.pack(fill="x", padx=0) 
    
    btn_next = ctk.CTkButton(content_frame, text="Next", command=aksi_siklus_3, font=ctk.CTkFont("Inter", 16, "bold"), fg_color=BACKGROUND_COLOR, text_color=BAR_COLOR, height=50, corner_radius=10)
    btn_next.pack(pady=50, padx=0, fill="x")


# --- Halaman Input Siklus 2/3 ---
def tampilkan_input_siklus_2():
    global cycle_length_entry
    clear_window()
    root.title("HerDay - Input Siklus 2/3")
    root.configure(fg_color="white")

    btn_back = ctk.CTkButton(root, text="←", command=kembali_ke_siklus_1, font=ctk.CTkFont("Inter", 20), width=40, height=40, fg_color="transparent", text_color=BAR_COLOR, hover_color="#F9F9F9")
    btn_back.place(x=10, y=10)

    content_frame = ctk.CTkFrame(root, fg_color="transparent")
    content_frame.pack(pady=100, padx=20, fill="x")

    ctk.CTkLabel(content_frame, text="2/3", font=ctk.CTkFont("Inter", 18, "bold"), text_color=BAR_COLOR).pack(pady=(20, 10))
    ctk.CTkLabel(content_frame, text="How many days does your cycle usually last?", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(pady=(0, 5))
    ctk.CTkLabel(content_frame, text="The duration of two period start date, usually 21-35 days", font=ctk.CTkFont("Inter", 10), text_color="#888888").pack(pady=(0, 30))

    cycle_length_entry = ctk.CTkEntry(
        content_frame,
        font=ctk.CTkFont("Inter", 18),
        height=50,
        corner_radius=8,
        border_color=BAR_COLOR, 
        text_color="black", 
        justify="center"
    )
    cycle_length_entry.pack(fill="x", padx=0) 
    
    btn_next = ctk.CTkButton(content_frame, text="Next", command=aksi_siklus_2, font=ctk.CTkFont("Inter", 16, "bold"), fg_color=BACKGROUND_COLOR, text_color=BAR_COLOR, height=50, corner_radius=10)
    btn_next.pack(pady=50, padx=0, fill="x")


# --- Halaman Input Siklus 1/3 ---
def tampilkan_input_siklus_1():
    global periode_length_entry
    clear_window()
    root.title("HerDay - Input Siklus 1/3")
    root.configure(fg_color="white")

    btn_back = ctk.CTkButton(root, text="←", command=kembali_ke_buat_akun, font=ctk.CTkFont("Inter", 20), width=40, height=40, fg_color="transparent", text_color=BAR_COLOR, hover_color="#F9F9F9")
    btn_back.place(x=10, y=10)

    content_frame = ctk.CTkFrame(root, fg_color="transparent")
    content_frame.pack(pady=100, padx=20, fill="x")

    ctk.CTkLabel(content_frame, text="1/3", font=ctk.CTkFont("Inter", 18, "bold"), text_color=BAR_COLOR).pack(pady=(20, 10))
    ctk.CTkLabel(content_frame, text="How many days does your period usually last?", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(pady=(0, 5))
    ctk.CTkLabel(content_frame, text="Bleeding usually lasts between 4-7 days", font=ctk.CTkFont("Inter", 10), text_color="#888888").pack(pady=(0, 30))

    periode_length_entry = ctk.CTkEntry(
        content_frame,
        font=ctk.CTkFont("Inter", 18),
        height=50,
        corner_radius=8,
        border_color=BAR_COLOR, 
        text_color="black", 
        justify="center"
    )
    periode_length_entry.pack(fill="x", padx=0) 
    
    btn_next = ctk.CTkButton(content_frame, text="Next", command=aksi_siklus_1, font=ctk.CTkFont("Inter", 16, "bold"), fg_color=BACKGROUND_COLOR, text_color=BAR_COLOR, height=50, corner_radius=10)
    btn_next.pack(pady=50, padx=0, fill="x")


# --- Halaman Login/Restore ---
def tampilkan_login_restore():
    global login_username_entry_ref, login_password_entry_ref 
    clear_window()
    root.title("HerDay - Login/Pulihkan")
    root.configure(fg_color="white")

    btn_back = ctk.CTkButton(root, text="←", command=kembali_ke_halaman_awal, font=ctk.CTkFont("Inter", 20), width=40, height=40, fg_color="transparent", text_color=BAR_COLOR, hover_color="#F9F9F9")
    btn_back.place(x=10, y=10)

    content_frame = ctk.CTkFrame(root, fg_color="transparent")
    content_frame.pack(pady=100, padx=20, fill="x")

    ctk.CTkLabel(content_frame, text="Enter your username/email", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(pady=(20, 5), anchor="w")
    
    login_username_entry_ref = ctk.CTkEntry(
        content_frame,
        font=ctk.CTkFont("Inter", 14),
        height=40,
        corner_radius=8,
        border_color=BAR_COLOR,
        text_color="black",
        justify="left"
    )
    login_username_entry_ref.pack(fill="x", ipady=5, padx=0)
    
    ctk.CTkLabel(content_frame, text="Enter your password", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(pady=(30, 5), anchor="w")
    
    login_password_entry_ref = ctk.CTkEntry(
        content_frame,
        font=ctk.CTkFont("Inter", 14),
        height=40,
        corner_radius=8,
        border_color=BAR_COLOR,
        text_color="black",
        justify="left",
        show="*" 
    )
    login_password_entry_ref.pack(fill="x", ipady=5, padx=0)
    
    btn_next = ctk.CTkButton(content_frame, text="Login / Restore", command=aksi_login_restore, font=ctk.CTkFont("Inter", 16, "bold"), fg_color=BAR_COLOR, text_color="white", height=50, corner_radius=10)
    btn_next.pack(pady=40, padx=0, fill="x")


# --- Halaman Registrasi 3: Buat Username dan Password ---
def tampilkan_buat_akun():
    global username_entry_ref, password_entry_ref 
    clear_window()
    root.title("HerDay - Buat Akun")
    root.configure(fg_color="white")

    btn_back = ctk.CTkButton(root, text="←", command=kembali_ke_input_email, font=ctk.CTkFont("Inter", 20), width=40, height=40, fg_color="transparent", text_color=BAR_COLOR, hover_color="#F9F9F9")
    btn_back.place(x=10, y=10)

    content_frame = ctk.CTkFrame(root, fg_color="transparent")
    content_frame.pack(pady=100, padx=20, fill="x")

    ctk.CTkLabel(content_frame, text="Create a username", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(pady=(20, 5), anchor="w")
    
    username_entry_ref = ctk.CTkEntry( 
        content_frame,
        font=ctk.CTkFont("Inter", 14),
        height=40,
        corner_radius=8,
        border_color=BAR_COLOR,
        text_color="black",
        justify="left"
    )
    username_entry_ref.pack(fill="x", ipady=5, padx=0)
    
    ctk.CTkLabel(content_frame, text="Create a password *minimum 6 characters", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(pady=(30, 5), anchor="w")
    
    password_entry_ref = ctk.CTkEntry( 
        content_frame,
        font=ctk.CTkFont("Inter", 14),
        height=40,
        corner_radius=8,
        border_color=BAR_COLOR,
        text_color="black",
        justify="left",
        show="*" 
    )
    password_entry_ref.pack(fill="x", ipady=5, padx=0)
    
    btn_next = ctk.CTkButton(content_frame, text="Next", command=aksi_buat_akun, font=ctk.CTkFont("Inter", 16, "bold"), fg_color=BACKGROUND_COLOR, text_color=BAR_COLOR, height=50, corner_radius=10)
    btn_next.pack(pady=40, padx=0, fill="x")


# --- Halaman Registrasi 2: Input Email ---
def tampilkan_input_email():
    global email_entry_ref
    clear_window()
    root.title("HerDay - Masukkan Email")
    root.configure(fg_color="white")

    btn_back = ctk.CTkButton(root, text="←", command=tampilkan_registrasi_email, font=ctk.CTkFont("Inter", 20), width=40, height=40, fg_color="transparent", text_color=BAR_COLOR, hover_color="#F9F9F9")
    btn_back.place(x=10, y=10)

    content_frame = ctk.CTkFrame(root, fg_color="transparent")
    content_frame.pack(pady=100, padx=20, fill="x")

    ctk.CTkLabel(content_frame, text="Enter your email", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(pady=20)
    
    email_entry_ref = ctk.CTkEntry(
        content_frame,
        font=ctk.CTkFont("Inter", 14),
        height=40,
        corner_radius=8,
        border_color=BAR_COLOR,
        text_color="black",
        justify="left"
    )
    email_entry_ref.pack(fill="x", ipady=5, padx=0)
    
    btn_next = ctk.CTkButton(content_frame, text="Next", command=aksi_lanjut_email, font=ctk.CTkFont("Inter", 16, "bold"), fg_color=BACKGROUND_COLOR, text_color=BAR_COLOR, height=50, corner_radius=10)
    btn_next.pack(pady=30, padx=0, fill="x")


# --- Halaman Registrasi 1: Pilihan Lanjut dengan Email ---
def tampilkan_registrasi_email():
    clear_window()
    root.title("HerDay - Registrasi")
    root.configure(fg_color="white")

    btn_back = ctk.CTkButton(root, text="←", command=kembali_ke_halaman_awal, font=ctk.CTkFont("Inter", 20), width=40, height=40, fg_color="transparent", text_color=BAR_COLOR, hover_color="#F9F9F9")
    btn_back.place(x=10, y=10)

    content_frame = ctk.CTkFrame(root, fg_color="transparent")
    content_frame.pack(pady=100, padx=20, fill="both", expand=True)
    
    # Ikon Kalender
    try:
        cal_image = Image.open(CALENDAR_ICON_PATH)
        cal_image = cal_image.resize((100, 100), Image.Resampling.LANCZOS)
        cal = ImageTk.PhotoImage(cal_image)
        
        label_cal = ctk.CTkLabel(content_frame, image=cal, text="", fg_color="transparent")
        label_cal.image_ref = cal 
        label_cal.pack(pady=20)
        
    except FileNotFoundError:
        ctk.CTkLabel(content_frame, text="[Ikon Kalender tidak ditemukan]", font=ctk.CTkFont("Inter", 14), text_color=BAR_COLOR).pack(pady=20)

    ctk.CTkLabel(content_frame, text="Register to start recording your cycle", font=ctk.CTkFont("Inter", 16, "bold"), text_color=BAR_COLOR).pack(pady=10)
    
    # Tombol Continue with email (Menggunakan fg_color dan text_color CTk)
    btn_email = ctk.CTkButton(
        content_frame, 
        text="Continue with email", 
        command=tampilkan_input_email, 
        font=ctk.CTkFont("Inter", 16, "bold"),
        fg_color=BACKGROUND_COLOR, 
        text_color=BAR_COLOR,  
        height=70,  
        corner_radius=10
    )
    btn_email.pack(pady=50, padx=0, fill="x") 

    ctk.CTkLabel(content_frame, text="Already have an account?", font=ctk.CTkFont("Inter", 10), text_color=BAR_COLOR).pack(pady=(50, 0))

    # Tombol Enter (Tombol transparan/Link)
    btn_enter = ctk.CTkButton(
        content_frame, 
        text="Enter", 
        command=aksi_pulihkan_data, 
        font=ctk.CTkFont("Inter", 12, "bold", underline=True),
        fg_color="transparent",
        text_color=BAR_COLOR,
        hover_color="#F9F9F9"
    )
    btn_enter.pack() 


# --- Halaman Awal (Onboarding: Let's Start / Restore) ---
def tampilkan_halaman_awal():
    
    root.deiconify() 
    root.title("HerDay - Halaman Awal")
    root.geometry("400x600")
    root.configure(fg_color="white")
    
    clear_window()

    content_frame = ctk.CTkFrame(root, fg_color="transparent")
    content_frame.pack(pady=30, padx=20, fill="both", expand=True)
    
    # Gambar Ilustrasi
    try:
        illus_image = Image.open(ILLUSTRATION_PATH)
        illus_image = illus_image.resize((250, 250), Image.Resampling.LANCZOS)
        illus = ImageTk.PhotoImage(illus_image)
        label_illus = ctk.CTkLabel(content_frame, image=illus, text="", fg_color="transparent")
        label_illus.image_ref = illus 
        label_illus.pack(pady=20)
    except FileNotFoundError:
        ctk.CTkLabel(content_frame, text="[Ilustrasi tidak ditemukan]", font=ctk.CTkFont("Inter", 14), text_color="#888888").pack(pady=20)

    # Tombol 1: Let's Start (Pink Muda)
    btn_start = ctk.CTkButton(
        content_frame, 
        text="Let's start\nI'm a new member", 
        command=aksi_mulai_baru, 
        font=ctk.CTkFont("Inter", 16, "bold"),
        fg_color=BACKGROUND_COLOR, 
        text_color=BAR_COLOR,
        height=70, 
        corner_radius=10
    )
    btn_start.pack(fill="x", pady=(30, 10), padx=20) 

    # Tombol 2: Restore my data (Pink Gelap - Dikonversi jadi Outline)
    btn_restore = ctk.CTkButton(
        content_frame, 
        text="Restore my data\nUsed app before", 
        command=aksi_pulihkan_data, 
        font=ctk.CTkFont("Inter", 16, "bold"),
        fg_color="transparent", # Membuat transparan
        border_color=BAR_COLOR, # Memberi border warna
        border_width=2,
        text_color=BAR_COLOR,  
        height=70,  
        corner_radius=10
    )
    btn_restore.pack(fill="x", pady=10, padx=20) 


# ----------------------------------------------------------------------
#                       SPLASH SCREEN DAN PROGRESS BAR
# ----------------------------------------------------------------------

# --- Fungsi untuk Animasi Progress Bar ---
def update_progress(splash, canvas, bar_item, current_width, target_width, max_width, delay, step):
    """Mengupdate lebar bilah kemajuan secara bertahap."""
    if current_width < target_width:
        new_width = min(current_width + step, target_width)
        canvas.delete(bar_item)
        bar_item = canvas.create_rectangle(
            (max_width - 200) / 2, 415, 
            (max_width - 200) / 2 + new_width, 425, 
            fill=BAR_COLOR, outline=BAR_COLOR
        )
        splash.after(delay, update_progress, splash, canvas, bar_item, new_width, target_width, max_width, delay, step)
    else:
        splash.after(500, splash.destroy) 
        tampilkan_halaman_awal() 

# --- Fungsi untuk Menampilkan Splash Screen ---
def tampilkan_splash():
    """Membuat dan menampilkan jendela splash screen."""
    
    root.withdraw() 
    
    splash = ctk.CTkToplevel(root) # Menggunakan CTkToplevel
    splash.title("HerDay Loading")
    WINDOW_WIDTH = 500 
    WINDOW_HEIGHT = 500
    splash.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
    splash.configure(fg_color=BACKGROUND_COLOR) # Set background CTk
    splash.overrideredirect(True) 
    
    # Posisi tengah layar
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x_c = int((screen_width / 2) - (WINDOW_WIDTH / 2))
    y_c = int((screen_height / 2) - (WINDOW_HEIGHT / 2))
    splash.geometry(f"+{x_c}+{y_c}")
    
    # Canvas masih dari Tkinter, tapi dipanggil dari CTk
    canvas = ctk.CTkCanvas(splash, width=WINDOW_WIDTH, height=WINDOW_HEIGHT, bg=BACKGROUND_COLOR, highlightthickness=0)
    canvas.pack(fill="both", expand=True)

    # Logo
    try:
        logo_image = Image.open(LOGO_PATH) 
        logo_image = logo_image.resize((150, 150), Image.Resampling.LANCZOS)
        logo = ImageTk.PhotoImage(logo_image)
        canvas.create_image(WINDOW_WIDTH/2, 170, image=logo, anchor="center")
        splash.logo_ref = logo 
    except FileNotFoundError:
        canvas.create_text(WINDOW_WIDTH/2, 170, text="[Logo tidak ditemukan]", fill=BAR_COLOR, font=("Inter", 16, "bold"))

    # Teks "HerDay"
    canvas.create_text(
        WINDOW_WIDTH/2, 270, 
        text="HerDay", 
        fill=BAR_COLOR, 
        font=("Inter", 20, "bold")
    )
    
    # Progress Bar Initialization
    MAX_BAR_LENGTH = 200 
    
    # Latar belakang Putih
    canvas.create_rectangle(
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 415,  
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2 + MAX_BAR_LENGTH, 425, 
        fill="white", outline="white"
    )
    
    # Bilah Pink (awal)
    initial_bar = canvas.create_rectangle(
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 415,  
        (WINDOW_WIDTH - MAX_BAR_LENGTH) / 2, 425, 
        fill=BAR_COLOR, outline=BAR_COLOR
    )

    DURATION_MS = 3000
    FRAME_RATE_MS = 30 
    TOTAL_FRAMES = DURATION_MS // FRAME_RATE_MS
    STEP_SIZE = MAX_BAR_LENGTH / TOTAL_FRAMES
    
    update_progress(
        splash, canvas, initial_bar, 0, MAX_BAR_LENGTH, WINDOW_WIDTH, FRAME_RATE_MS, STEP_SIZE 
    )
    
    
# ----------------------------------------------------------------------
#                             PROGRAM UTAMA
# ----------------------------------------------------------------------
root = ctk.CTk() # Ganti dari tk.Tk() ke ctk.CTk()
root.title("HerDay - Aplikasi Siklus Menstruasi")
root.geometry("400x600") 
root.configure(fg_color="white") # Set background default root

# Mulai dengan menampilkan splash screen
tampilkan_splash()

# Menjalankan loop utama Tkinter
root.mainloop()