import tkinter as tk
from tkinter import messagebox, PhotoImage, font
from calendar import monthrange, weekday, day_abbr

# --- KONFIGURASI WARNA DAN DATA (Sama, tapi diterapkan lebih tegas) ---
PRIMARY_PINK = "#F9C4D3"   # Background utama (Pink Muda)
SECONDARY_PINK = "#EA8C9C"  # Warna elemen (Tombol, Garis kuat)
LIGHT_PINK = "#FFE8EE"     # Warna Bubble Chat & Mood buttons (Pink Sangat Muda)
DARK_PINK = "#B7004B"      # Warna Teks & Border (Pink Gelap)
WHITE_BG = "#FFFFFF"       # Latar belakang putih

MOOD_QUOTES = {
    "Angry": "Ketika marah, tarik napas dalam-dalam. Kemarahan adalah tamu, jangan biarkan ia menjadi tuan rumah.",
    "Sad": "Tidak apa-apa untuk merasa sedih. Ingat, setelah badai selalu ada pelangi.",
    "Happy": "Nikmati momen indah ini! Rasa syukur melipatgandakan kebahagiaan.",
    "Worried": "Kekhawatiran jarang mengubah hasil. Fokus pada apa yang bisa kamu kendalikan hari ini.",
    "Bored": "Kejenuhan adalah panggilan untuk petualangan. Coba pelajari sesuatu yang baru!",
}

CHATBOT_RESPONSES = {
    "haid telat": "Haid telat wajar jika hanya sesekali. Jika siklus Anda teratur, telat bisa karena stres. Jika sering, konsultasikan ke dokter!",
    "haid sedikit": "Volume haid sedikit bisa normal untuk Anda, tapi jika drastis berkurang, ada kemungkinan faktor hormonal.",
    "darah coklat": "Darah haid berwarna coklat biasanya menandakan darah lama. Ini sangat normal, terutama di awal atau akhir siklus.",
    "gumpalan darah": "Gumpalan darah kecil normal. Jika sangat besar (melebihi koin 500 rupiah) atau sangat sering, konsultasikan.",
    "darah hari pertama/terakhir sedikit": "Sangat wajar! Pendarahan ringan (flek) di awal atau akhir haid adalah hal yang normal.",
    "sakit banget hari pertama": "Nyeri parah (dismenore) umum terjadi. Coba kompres hangat atau obat pereda nyeri. Jika tak tertahankan, segera hubungi dokter.",
    "mood gampang jelek": "Perubahan mood adalah gejala PMS umum karena fluktuasi hormon. Atasi dengan istirahat dan olahraga ringan.",
    "perut kembung": "Kembung saat haid disebabkan retensi air. Kurangi garam dan perbanyak minum air!",
    "minum es": "Mitos bahwa minum es saat haid berbahaya itu tidak benar! Anda boleh minum es.",
    "olahraga": "Olahraga ringan hingga sedang saat haid sangat disarankan! Membantu meredakan kram dan meningkatkan mood.",
    "default": "Maaf, aku Bot Luna! Aku hanya bisa menjawab pertanyaan seputar menstruasi dan keluhan yang ada di daftar kategori. Silakan pilih pertanyaan yang relevan ya! 🌸"
}

# --- KELAS UTAMA APLIKASI ---

class LunaAppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Period Care Assistant - Luna")
        self.root.geometry("800x600") 

        # --- Muat Gambar Ikon ---
        try:
            self.luna_icon = PhotoImage(file="luna_icon.png").subsample(2, 2) 
            self.water_glass_icon = PhotoImage(file="water_glass.png").subsample(4, 4)
            self.star_icon = PhotoImage(file="star_icon.png").subsample(4, 4)
            self.mood_icons = {m: PhotoImage(file=f"mood_{m.lower()}.png").subsample(4, 4) for m in MOOD_QUOTES.keys()}
        except tk.TclError:
            self.luna_icon = None
            self.water_glass_icon = None
            self.star_icon = None
            self.mood_icons = {} 
            print("Peringatan: Beberapa ikon tidak ditemukan. Menggunakan teks placeholder.")

        # --- Data State ---
        self.water_count = 0
        self.max_water = 8
        self.glass_labels = [] 
        self.page_history = [] 
        self.current_page = None

        # --- Frame Kontainer Utama ---
        container = tk.Frame(root, bg=PRIMARY_PINK)
        container.pack(fill="both", expand=True)

        self.frames = {}
        
        # --- Frame Inisialisasi: Start Page ---
        self.create_start_page(container)
        
        # --- Frame untuk Header Utama (Luna & Back Button) ---
        self.create_header(container)
        
        # --- Frame Halaman Aplikasi ---
        self.pages_to_create = [HomePage, CalendarPage, SelfCarePage, ChatPage]

    # --- FUNGSI NAVIGASI & SETUP APLIKASI ---
    
    def create_header(self, container):
        # Header Utama, digunakan setelah tombol Start diklik
        self.header_frame = tk.Frame(container, bg=WHITE_BG, height=80)
        self.header_frame.pack_propagate(False)

        # Tombol Kembali (panah)
        self.back_button = tk.Label(self.header_frame, text="←", font=('Arial', 30), fg=SECONDARY_PINK, bg=WHITE_BG, cursor="hand2")
        self.back_button.pack(side="left", padx=(20, 0), pady=10)
        self.back_button.bind("<Button-1>", lambda e: self.go_back()) 
        
        # Kontainer untuk Luna
        luna_container = tk.Frame(self.header_frame, bg=WHITE_BG)
        luna_container.pack(side="left", padx=15)
        
        if self.luna_icon:
            tk.Label(luna_container, image=self.luna_icon, bg=WHITE_BG).pack(side="left")
        
        # Teks Bot Luna
        luna_text_frame = tk.Frame(luna_container, bg=WHITE_BG)
        luna_text_frame.pack(side="left", padx=(10, 0))
        tk.Label(luna_text_frame, text="Bot Luna", font=('Arial', 18, 'bold'), fg=DARK_PINK, bg=WHITE_BG).pack(anchor="w")
        tk.Label(luna_text_frame, text="Online", font=('Arial', 12), fg='gray', bg=WHITE_BG).pack(anchor="w")
        
        tk.Label(self.header_frame, text="...", font=('Arial', 30, 'bold'), fg=SECONDARY_PINK, bg=WHITE_BG).pack(side="right", padx=(0, 20), pady=10)
        
        self.header_frame.pack_forget()

    def create_start_page(self, container):
        # Frame Awal (Loading/Login)
        self.start_frame = tk.Frame(container, bg=PRIMARY_PINK)
        self.start_frame.pack(fill="both", expand=True)

        # Header awal (copy dari header utama)
        header_start = tk.Frame(self.start_frame, bg=WHITE_BG, height=80)
        header_start.pack(fill="x", side="top")
        header_start.pack_propagate(False)
        tk.Label(header_start, text="←", font=('Arial', 30), fg=SECONDARY_PINK, bg=WHITE_BG).pack(side="left", padx=(20, 0), pady=10)
        luna_container = tk.Frame(header_start, bg=WHITE_BG)
        luna_container.pack(side="left", padx=15)
        if self.luna_icon:
            tk.Label(luna_container, image=self.luna_icon, bg=WHITE_BG).pack(side="left")
        luna_text_frame = tk.Frame(luna_container, bg=WHITE_BG)
        luna_text_frame.pack(side="left", padx=(10, 0))
        tk.Label(luna_text_frame, text="Bot Luna", font=('Arial', 18, 'bold'), fg=DARK_PINK, bg=WHITE_BG).pack(anchor="w")
        tk.Label(luna_text_frame, text="Online", font=('Arial', 12), fg='gray', bg=WHITE_BG).pack(anchor="w")
        tk.Label(header_start, text="...", font=('Arial', 30, 'bold'), fg=SECONDARY_PINK, bg=WHITE_BG).pack(side="right", padx=(0, 20), pady=10)


        # Tombol Start
        start_button_container = tk.Frame(self.start_frame, bg=PRIMARY_PINK)
        start_button_container.place(relx=0.5, rely=0.8, anchor="center", relwidth=0.8) 

        start_button = tk.Button(start_button_container, 
                                       text="Start", 
                                       font=('Arial', 20, 'bold'),
                                       fg='white', 
                                       bg=SECONDARY_PINK, 
                                       relief='flat',
                                       bd=0,
                                       height=2,
                                       command=self.init_app_pages)
        
        start_button.pack(fill="x", ipady=10)
        start_button.configure(highlightbackground=SECONDARY_PINK, highlightthickness=3, borderwidth=0)
        
    def init_app_pages(self):
        # Dipanggil setelah Start diklik
        self.start_frame.destroy()
        self.header_frame.pack(fill="x", side="top")
        
        container = self.header_frame.master
        for F in self.pages_to_create:
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=1, column=0, sticky="nsew") 
        
        container.grid_rowconfigure(1, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.show_frame(HomePage)
        
    def go_back(self):
        # Logika kembali menggunakan riwayat
        if len(self.page_history) > 1:
            self.page_history.pop() 
            previous_page_name = self.page_history[-1]
            
            frame = self.frames[previous_page_name]
            frame.tkraise()
            self.current_page = previous_page_name
        elif self.current_page != HomePage.__name__ and HomePage.__name__ in self.frames:
             self.show_frame(HomePage)
        # Jika sudah di Home, tidak melakukan apa-apa


    def show_frame(self, page_name):
        # Logika pindah halaman dan mencatat riwayat
        page_name_str = page_name.__name__
        
        # Cegah penambahan duplikat jika pindah ke halaman yang sama
        if self.current_page != page_name_str:
            self.page_history.append(page_name_str)
            
        frame = self.frames[page_name_str]
        frame.tkraise()
        self.current_page = page_name_str


# ====================================================================
# --- KELAS UNTUK SETIAP HALAMAN (FRAME) ---
# ====================================================================

class BasePage(tk.Frame):
    """Kelas dasar untuk setiap halaman di aplikasi."""
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg=PRIMARY_PINK)
        self.controller = controller
        
        # Tombol Navigasi Cepat (Pengganti Footer)
        nav_frame = tk.Frame(self, bg=PRIMARY_PINK, bd=1, relief="raised")
        nav_frame.pack(side="bottom", fill="x", pady=10)
        
        pages = {
            "🏠 Home": HomePage, 
            "🗓️ Kalender": CalendarPage, 
            "💖 SelfCare": SelfCarePage, 
            "💬 Chat": ChatPage
        }
        
        for name, target_page in pages.items():
            if target_page.__name__ != self.__class__.__name__:
                 tk.Button(nav_frame, text=name, 
                           command=lambda page=target_page: controller.show_frame(page),
                           bg=SECONDARY_PINK, fg="white", relief="flat", padx=10, pady=5).pack(side="left", expand=True)

# --- 1. HALAMAN HOME (Lucu & Interaktif) ---
class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent, bg=PRIMARY_PINK)
        self.controller = controller
        
        # Grid Layout
        self.grid_rowconfigure(0, weight=0) 
        self.grid_rowconfigure(1, weight=1) 
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        # Bagian Atas: "Hi, Poppy more"
        top_greeting_frame = tk.Frame(self, bg=PRIMARY_PINK)
        top_greeting_frame.grid(row=0, column=0, columnspan=2, sticky="nw", padx=40, pady=(20,0))
        
        # Chat Bubble (Bordered)
        bubble_frame = tk.Frame(top_greeting_frame, bg=LIGHT_PINK, bd=1, relief="solid", highlightbackground=SECONDARY_PINK, highlightcolor=SECONDARY_PINK, highlightthickness=1)
        bubble_frame.pack(side="left", padx=(0,5))
        tk.Label(bubble_frame, text="Hi, Poppy more", font=('Arial', 12, 'bold'), fg=DARK_PINK, bg=LIGHT_PINK, padx=10, pady=5).pack()
        
        if self.controller.luna_icon:
            tk.Label(top_greeting_frame, image=self.controller.luna_icon, bg=PRIMARY_PINK).pack(side="left", padx=(5,0))

        # --- Panel Kiri: Period Info & Mood Tracker ---
        left_panel = tk.Frame(self, bg=PRIMARY_PINK)
        left_panel.grid(row=1, column=0, sticky="nsew", padx=(40, 20), pady=(20, 0))

        # Period Info
        period_frame = tk.Frame(left_panel, bg=PRIMARY_PINK)
        period_frame.pack(anchor="nw", pady=(0, 20))
        tk.Label(period_frame, text="Period:", font=('Arial', 16, 'bold'), fg=DARK_PINK, bg=PRIMARY_PINK).pack(anchor="w")
        tk.Label(period_frame, text="Day 1", font=('Arial', 32, 'bold'), fg=DARK_PINK, bg=PRIMARY_PINK).pack(anchor="w")
        tk.Button(period_frame, text="Edit period test", font=('Arial', 12), fg="white", bg=SECONDARY_PINK, relief="flat").pack(anchor="w", ipady=5, padx=5)

        # Mood Tracker
        mood_frame = tk.Frame(left_panel, bg=PRIMARY_PINK)
        mood_frame.pack(anchor="nw", pady=(20, 0))
        tk.Label(mood_frame, text="How are you feeling today?", font=('Arial', 16, 'bold'), fg=DARK_PINK, bg=PRIMARY_PINK).pack(anchor="w", pady=(0, 10))

        mood_buttons_frame = tk.Frame(mood_frame, bg=PRIMARY_PINK)
        mood_buttons_frame.pack(anchor="w")
        
        moods = ["Angry", "Sad", "Happy", "Worried", "Bored"]

        for text in moods:
            # Setiap Mood dalam frame terpisah untuk styling border pink
            btn_frame = tk.Frame(mood_buttons_frame, bg=LIGHT_PINK, bd=1, relief="solid", highlightbackground=SECONDARY_PINK, highlightthickness=1)
            btn_frame.pack(side="left", padx=5, pady=5)
            
            btn_frame.bind("<Button-1>", lambda e, m=text: self.display_quote(m)) 
            
            icon = self.controller.mood_icons.get(text)
            if icon:
                icon_label = tk.Label(btn_frame, image=icon, bg=LIGHT_PINK)
            else:
                icon_label = tk.Label(btn_frame, text=text[0], font=('Arial', 14), width=2, bg=LIGHT_PINK, fg=DARK_PINK) 
                
            icon_label.pack(pady=(5,0))
            icon_label.bind("<Button-1>", lambda e, m=text: self.display_quote(m))
                
            text_label = tk.Label(btn_frame, text=text, font=('Arial', 10), fg=DARK_PINK, bg=LIGHT_PINK)
            text_label.pack(pady=(0,5))
            text_label.bind("<Button-1>", lambda e, m=text: self.display_quote(m)) 

        # --- Panel Kanan: Drink Your Water ---
        right_panel = tk.Frame(self, bg=PRIMARY_PINK)
        right_panel.grid(row=1, column=1, sticky="nsew", padx=(20, 40), pady=(20, 0))
        
        tk.Label(right_panel, text="Drink your water!", font=('Arial', 20, 'bold'), fg=DARK_PINK, bg=PRIMARY_PINK).pack(anchor="nw", pady=(0, 15))
        
        self.water_glasses_frame = tk.Frame(right_panel, bg=PRIMARY_PINK)
        self.water_glasses_frame.pack(anchor="nw")
        
        if not self.controller.glass_labels:
             self.create_water_glasses()
        else:
             self.update_water_display()
        
        tk.Label(right_panel, text="*Berikan bintang setiap kali kamu minum segelas air!", font=('Arial', 9, 'italic'), fg='gray', bg=PRIMARY_PINK).pack(anchor="nw", pady=(15, 0))
        
        # Tambahkan tombol navigasi cepat
        BasePage.init_navigation(self, self.controller)


    def create_water_glasses(self):
        self.controller.glass_labels.clear()

        for i in range(self.controller.max_water):
            glass_frame = tk.Frame(self.water_glasses_frame, bg=PRIMARY_PINK)
            glass_frame.grid(row=i//4, column=i%4, padx=5, pady=5)
            
            icon = self.controller.water_glass_icon
            if icon:
                glass_label = tk.Label(glass_frame, image=icon, bg=PRIMARY_PINK, cursor="hand2")
            else:
                 glass_label = tk.Label(glass_frame, text="[GL]", font=('Arial', 12), width=4, bg=LIGHT_PINK, fg=DARK_PINK, relief="raised")
                
            glass_label.pack()
            self.controller.glass_labels.append(glass_label) 
            
            glass_label.bind("<Button-1>", lambda e, index=i: self.mark_water(index)) 
            
            tk.Label(glass_frame, text="250ml", font=('Arial', 10), fg=DARK_PINK, bg=PRIMARY_PINK).pack()
        
        self.update_water_display()


    def display_quote(self, mood):
        messagebox.showinfo(f"Mood Terpilih: {mood}", MOOD_QUOTES.get(mood))
        
    def mark_water(self, index):
        self.controller.water_count = index + 1
        self.update_water_display()

    def update_water_display(self):
        star_icon = self.controller.star_icon

        for i, glass_label in enumerate(self.controller.glass_labels):
            for widget in glass_label.winfo_children():
                 widget.destroy()

            if i < self.controller.water_count:
                if star_icon:
                    star_label = tk.Label(glass_label, image=star_icon, bg=PRIMARY_PINK)
                    star_label.place(relx=0.5, rely=0.5, anchor="center") 
                else:
                    star_label = tk.Label(glass_label, text="★", font=('Arial', 16, 'bold'), fg='#FFD700', bg=PRIMARY_PINK)
                    star_label.place(relx=0.5, rely=0.5, anchor="center") 
                    
# --- Tambahkan fungsi navigasi ke BasePage (agar bisa dipanggil di Home)
def init_navigation(self, controller):
    nav_frame = tk.Frame(self, bg=PRIMARY_PINK, bd=1, relief="raised")
    nav_frame.grid(row=2, column=0, columnspan=2, sticky="s", pady=10) # Grid di Home
    
    pages = {
        "🗓️ Kalender": CalendarPage, 
        "💖 SelfCare": SelfCarePage, 
        "💬 Chat": ChatPage
    }
    
    for name, target_page in pages.items():
         tk.Button(nav_frame, text=name, 
                       command=lambda page=target_page: controller.show_frame(page),
                       bg=SECONDARY_PINK, fg="white", relief="flat", padx=10, pady=5).pack(side="left", padx=5)

BasePage.init_navigation = init_navigation
# --- END BasePage Navigasi Fix ---


# --- 2. HALAMAN KALENDER ---
class CalendarPage(BasePage):
    def __init__(self, parent, controller):
        BasePage.__init__(self, parent, controller)
        
        tk.Label(self, text="[HALAMAN KALENDER 2025]", bg=PRIMARY_PINK, font=('Arial', 24, 'bold'), fg=SECONDARY_PINK).pack(pady=20)
        
        self.current_year = 2025
        self.calendar_container = tk.Frame(self, bg=PRIMARY_PINK)
        self.calendar_container.pack(pady=10)
        self.create_year_view()
        
    def create_year_view(self):
        for widget in self.calendar_container.winfo_children():
            widget.destroy()
            
        months_frame = tk.Frame(self.calendar_container, bg=PRIMARY_PINK)
        months_frame.pack()

        for i in range(1, 13):
            month_name = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"][i-1]
            
            month_frame = tk.Frame(months_frame, bd=2, relief="groove", padx=5, pady=5, bg=WHITE_BG) 
            month_frame.grid(row=(i-1)//4, column=(i-1)%4, padx=10, pady=10) 
            
            tk.Label(month_frame, text=f"🌸 {month_name} {self.current_year}", font=('Arial', 12, 'bold'), bg=WHITE_BG, fg=DARK_PINK).pack()
            tk.Label(month_frame, text="[Tanggal 1-31]", bg=WHITE_BG, fg="gray").pack()
            
            mark_btn = tk.Button(month_frame, text="Tandai Haid", 
                                  command=lambda m=month_name: self.mark_day(m),
                                  bg=SECONDARY_PINK, fg="white", relief="raised")
            mark_btn.pack(pady=5)
            
    def mark_day(self, month):
        messagebox.showinfo("Kalender", f"Anda bisa membuat kalender interaktif untuk {month} di sini untuk menandai hari haid!")

# --- 3. HALAMAN SELF-CARE ---
class SelfCarePage(BasePage):
    def __init__(self, parent, controller):
        BasePage.__init__(self, parent, controller)
        tk.Label(self, text="[HALAMAN SELF-CARE/LOVE]", bg=PRIMARY_PINK, font=('Arial', 24, 'bold'), fg=SECONDARY_PINK).pack(pady=20)
        tk.Label(self, text="💕 Tempat untuk artikel dan tips self-care Anda 💕", bg=PRIMARY_PINK, fg=DARK_PINK, font=('Arial', 14)).pack()

# --- 4. HALAMAN CHATBOT (Fungsionalitas Konsultasi) ---
class ChatPage(BasePage):
    def __init__(self, parent, controller):
        BasePage.__init__(self, parent, controller)
        
        # Grid layout untuk Chat
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)

        tk.Label(self, text="[KONSULTASI CHAT BOT]", bg=PRIMARY_PINK, font=('Arial', 24, 'bold'), fg=SECONDARY_PINK).grid(row=0, column=0, pady=10, sticky="n")
        
        # Bingkai untuk kotak chat
        chat_frame = tk.Frame(self, bg=LIGHT_PINK, bd=2, relief="sunken")
        chat_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")

        self.chat_box = tk.Text(chat_frame, bg=LIGHT_PINK, fg=DARK_PINK, font=('Arial', 12), state="disabled", wrap="word")
        self.chat_box.pack(padx=10, pady=10, fill="both", expand=True)

        # Bingkai untuk input
        entry_frame = tk.Frame(self, bg=PRIMARY_PINK)
        entry_frame.grid(row=2, column=0, pady=10)
        
        self.user_input = tk.Entry(entry_frame, width=40, font=('Arial', 12))
        self.user_input.pack(side="left", padx=5)
        
        send_button = tk.Button(entry_frame, text="Kirim", bg=SECONDARY_PINK, fg="white", relief="flat", command=self.send_message)
        send_button.pack(side="left")

        # Inisiasi awal chat
        self.append_chat("Luna", "Halo! Ketik pertanyaanmu atau pilih dari kategori di bawah:", is_luna=True)
        
        # Tambahkan tombol kategori (sederhana)
        self.create_category_buttons()


    def create_category_buttons(self):
        category_frame = tk.Frame(self, bg=PRIMARY_PINK)
        category_frame.grid(row=3, column=0, pady=10)
        
        categories = {
            "Siklus & Volume": "haid telat", 
            "Keluhan Fisik": "sakit banget hari pertama", 
            "Aktivitas & Kebiasaan": "olahraga"
        }
        
        for name, key_query in categories.items():
            tk.Button(category_frame, text=name, 
                      command=lambda k=key_query: self.simulate_category_query(k),
                      bg=SECONDARY_PINK, fg="white", relief="raised", padx=10).pack(side="left", padx=5)

    def simulate_category_query(self, key):
        self.send_message(key) # Kirim key sebagai simulasi pertanyaan


    def send_message(self, initial_key=None):
        message = initial_key if initial_key else self.user_input.get()
        if not message:
            return

        self.append_chat("Anda", message, is_luna=False)
        
        # Logika jawaban
        # Mencari jawaban berdasarkan kata kunci di pesan
        response_key = "default"
        for key in CHATBOT_RESPONSES.keys():
            if key in message.lower():
                response_key = key
                break
        
        response = CHATBOT_RESPONSES.get(response_key)
        self.append_chat("Luna", response, is_luna=True)
        
        if not initial_key:
            self.user_input.delete(0, tk.END)


    def append_chat(self, sender, text, is_luna):
        self.chat_box.configure(state="normal")
        
        prefix = f"**{sender}:** " if is_luna else f"**{sender}:** "
        text_color = DARK_PINK if is_luna else SECONDARY_PINK
        
        # Format untuk Tkinter Text Widget
        self.chat_box.insert(tk.END, prefix, "prefix")
        self.chat_box.insert(tk.END, text + "\n", "text")
        
        # Konfigurasi tag
        self.chat_box.tag_config("prefix", font=('Arial', 12, 'bold'), foreground=text_color)
        self.chat_box.tag_config("text", font=('Arial', 12), foreground=DARK_PINK)
        
        self.chat_box.see(tk.END)
        self.chat_box.configure(state="disabled")


if __name__ == "__main__":
    root = tk.Tk()
    app = LunaAppTkinter(root)
    root.mainloop()