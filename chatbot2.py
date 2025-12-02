import customtkinter
from functools import partial
import os

# Set appearance mode (Tema Global: Light, Dark, System)
customtkinter.set_appearance_mode("Light") 
customtkinter.set_default_color_theme("green") # Tema warna (pink akan di-override di kode)

class LunaAppDesktop(customtkinter.CTk):
    # --- Data Jawaban ---
    ANSWERS = {
        "Haid aku telat, wajar nggak?": 
            "Wajar, tapi perlu dilihat seberapa telatnya. Siklus haid normal berkisar antara 21 hingga 35 hari. Keterlambatan sesekali, terutama karena stres, perubahan berat badan, atau pola hidup, sering terjadi dan normal. Namun, jika telat lebih dari seminggu dan Anda aktif secara seksual, tes kehamilan mungkin diperlukan. Jika telat lebih dari 3 bulan (amenore), konsultasikan dengan dokter.",
        "Haid aku sedikit, normal?": 
            "Bisa normal, bisa juga tidak. Normal jika volume darah memang selalu sedikit atau terjadi di awal/akhir siklus. Namun, jika tiba-tiba menjadi sangat sedikit dari biasanya (hipomenore) atau siklusnya lebih pendek, ini bisa disebabkan oleh stres, penggunaan KB hormonal, atau kondisi medis lain. Sebaiknya perhatikan konsistensi selama 2-3 siklus ke depan.",
        "Darah haid warnanya coklat, kenapa?": 
            "Itu sangat normal! Darah coklat adalah darah haid lama yang membutuhkan waktu lebih lama untuk keluar dari rahim. Warna coklat berarti darah tersebut telah teroksidasi. Biasanya muncul di awal atau akhir periode haid Anda.",
        "Normal nggak kalau ada gumpalan darah?": 
            "Ya, normal, selama ukurannya tidak terlalu besar. Gumpalan darah terjadi ketika aliran darah sangat deras, sehingga zat anti-pembekuan tubuh tidak sempat bekerja. Gumpalan sebesar koin Rp500 atau lebih kecil masih dianggap wajar. Jika gumpalan sangat besar atau banyak, dan Anda merasa lemas/pusing, segera konsultasi ke dokter karena bisa jadi indikasi perdarahan hebat.",
        "Hari pertama/terakhir darahnya sedikit banget, wajar?": 
            "Wajar banget! Di awal siklus, darah baru mulai keluar dan alirannya belum deras. Di akhir siklus, darah yang tersisa di rahim hanya tinggal sedikit. Ini adalah pola yang sangat umum.",
        "Hari pertama haid sakit banget, normal?": 
            "Nyeri haid (dismenore) itu umum, tapi sakit yang sangat mengganggu perlu diwaspadai. Rasa kram ringan hingga sedang di hari pertama/kedua haid adalah normal (dismenore primer). Minum pereda nyeri OTC atau kompres air hangat bisa membantu. Namun, jika rasa sakitnya sangat hebat, tidak mempan dengan obat biasa, atau sampai mengganggu aktivitas harian, sebaiknya konsultasikan dengan dokter untuk menyingkirkan kemungkinan kondisi seperti endometriosis.",
        "Kenapa mood gampang jelek pas mau haid?": 
            "Itu karena sindrom pramenstruasi (PMS). Beberapa hari hingga dua minggu sebelum haid, kadar hormon estrogen dan progesteron dalam tubuh berfluktuasi drastis. Perubahan hormon ini memengaruhi zat kimia di otak (seperti serotonin), yang kemudian memicu perubahan suasana hati, cepat marah, atau mudah sedih.",
        "Kenapa perut kembung waktu haid?": 
            "Kembung adalah keluhan PMS/haid yang umum. Ini disebabkan oleh peningkatan kadar hormon progesteron sebelum dan selama haid. Progesteron dapat menyebabkan usus Anda bekerja lebih lambat, sehingga gas menumpuk. Selain itu, tubuh juga cenderung menahan cairan (retensi air) selama periode ini.",
        "Minum es pas haid boleh nggak?": 
            "Boleh, itu hanya mitos. Tidak ada bukti ilmiah yang menunjukkan bahwa minum es atau air dingin dapat memengaruhi siklus haid, menyebabkan kram, atau membekukan darah di rahim. Haid dipengaruhi oleh hormon, bukan suhu minuman Anda.",
        "Olahraga pas haid boleh?": 
            "Sangat dianjurkan! Olahraga ringan hingga sedang (seperti yoga, jalan kaki, atau berenang) justru dapat membantu meredakan kram dan meningkatkan mood karena tubuh melepaskan endorfin (pereda nyeri alami). Hindari olahraga yang terlalu berat jika Anda merasa sangat lemas atau nyeri. Dengarkan saja tubuh Anda.",

        "Apa lagi yang ingin Anda tanyakan?": "Saya senang membantu! Silakan pilih kategori atau ketik pertanyaan baru yang Anda miliki.",
        "Kembali ke Kategori Utama": "Silakan pilih salah satu kategori di bawah ini untuk memulai sesi chat yang baru."
    }

    def __init__(self):
        super().__init__()
        
        self.title("Period Care Assistant - CustomTkinter")
        self.geometry("800x600")
        
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.current_page = 0 

        # --- Warna-warna CustomTkinter (Pink Palette) ---
        self.primary_pink = "#FCE4EC"        # Background utama (sangat muda)
        self.secondary_pink = "#D81B60"      # Warna utama tombol/aksen (medium)
        self.light_pink = "#FFEBEE"          # Warna bubble chat Bot (paling muda)
        self.dark_pink = "#880E4F"           # Warna teks Bot/Header (paling gelap)
        self.user_bubble_color = "#E0F7FA"   # Warna bubble chat User (light cyan)
        self.user_text_color = "#006064"     # Warna teks User (dark cyan)
        self.bot_icon_color = "#4CAF50"      # Warna untuk ikon teks Dino

        # --- Muat Gambar Ikon ---
        self.luna_icon = None
        self.dino_start_image = None
        self.dino_icon_text = "🦖" 
        
        # CTk Image object
        self.luna_ctk_icon = None
        self.dino_ctk_start_image = None

        try:
            # Menggunakan mode 'RGBA' untuk transparansi
            from PIL import Image
            icon_path = os.path.join(os.path.dirname(__file__), "assets", "luna_icon.png")
            avatar_path = os.path.join(os.path.dirname(__file__), "assets", "dino_avatar.png")
            
            if os.path.exists(icon_path):
                self.luna_ctk_icon = customtkinter.CTkImage(
                    light_image=Image.open(icon_path).resize((30, 30)), # Ukuran di header
                    dark_image=Image.open(icon_path).resize((30, 30))
                )
            
            if os.path.exists(avatar_path):
                self.dino_ctk_start_image = customtkinter.CTkImage(
                    light_image=Image.open(avatar_path).resize((150, 150)), # Ukuran besar di start page
                    dark_image=Image.open(avatar_path).resize((150, 150))
                )
        except Exception as e:
            # print(f"Peringatan: Gagal memuat gambar CTk. {e}. Menggunakan ikon Dino Teks.")
            pass
            
        # --- Frame Utama dan Background ---
        self.main_frame = customtkinter.CTkFrame(self, fg_color=self.primary_pink, corner_radius=0)
        self.main_frame.grid(row=1, column=0, sticky="nsew") 

        # Container untuk Dino Image di halaman Start
        self.dino_image_container = customtkinter.CTkFrame(self.main_frame, fg_color=self.primary_pink)
        self.dino_image_label = None
        
        # Inisialisasi komponen UI
        self.setup_header()
        self.setup_chat_area()
        self.setup_start_button()
        self.setup_footer()
        
        # Tampilkan halaman awal
        self.reset_to_start()
        
    # ----------------------------------------------------------------------
    # --- UI Setup Functions ---
    # ----------------------------------------------------------------------

    def setup_header(self):
        """Membuat bagian header dengan tombol kembali dan info Bot Luna."""
        header_frame = customtkinter.CTkFrame(self, fg_color="white", height=80, corner_radius=0)
        header_frame.grid(row=0, column=0, sticky="ew")
        header_frame.grid_propagate(False)
        header_frame.grid_columnconfigure(1, weight=1)

        # Tombol Kembali (Grid di kolom 0)
        self.back_button_label = customtkinter.CTkLabel(
            header_frame, 
            text="←", 
            font=customtkinter.CTkFont(family='Arial', size=30, weight='bold'), 
            text_color=self.secondary_pink, 
            cursor="hand2"
        )
        self.back_button_label.grid(row=0, column=0, padx=(20, 0), pady=10)
        self.back_button_label.bind("<Button-1>", self.reset_to_start) 
        self.back_button_label.grid_forget() # Sembunyikan default

        # Container Ikon dan Teks Luna (Grid di kolom 1)
        luna_container = customtkinter.CTkFrame(header_frame, fg_color="white")
        luna_container.grid(row=0, column=1, padx=15, sticky="w")
        luna_container.grid_columnconfigure((0, 1), weight=0)

        # Ikon Dino
        if self.luna_ctk_icon:
            customtkinter.CTkLabel(luna_container, image=self.luna_ctk_icon, text="").grid(row=0, column=0, rowspan=2, sticky="nswe")
        else:
            customtkinter.CTkLabel(luna_container, text=self.dino_icon_text, font=customtkinter.CTkFont(family='Arial', size=24), text_color=self.bot_icon_color).grid(row=0, column=0, rowspan=2, padx=(0, 10))

        # Teks Nama dan Status (Grid di kolom 1)
        customtkinter.CTkLabel(luna_container, text="Bot Luna", font=customtkinter.CTkFont(family='Arial', size=18, weight='bold'), text_color=self.dark_pink).grid(row=0, column=1, sticky="w")
        customtkinter.CTkLabel(luna_container, text="Online", font=customtkinter.CTkFont(family='Arial', size=12), text_color=self.bot_icon_color).grid(row=1, column=1, sticky="w") 

        # Ikon Opsi (Grid di kolom 2)
        customtkinter.CTkLabel(header_frame, text="⋮", font=customtkinter.CTkFont(family='Arial', size=30, weight='bold'), text_color=self.secondary_pink).grid(row=0, column=2, padx=(0, 20), pady=10)

    def setup_chat_area(self):
        """Membuat area obrolan yang dapat di-scroll."""
        
        # Menggunakan CTkScrollableFrame untuk area chat
        self.chat_area_frame = customtkinter.CTkScrollableFrame(self.main_frame, fg_color=self.primary_pink, corner_radius=0)
        
        # Sembunyikan chat area frame saat inisialisasi (halaman start)
        self.chat_area_frame.grid_forget() 

    def setup_start_button(self):
        """Membuat tombol 'Start' di halaman awal."""
        # Frame penampung start button di halaman awal
        self.start_button_container = customtkinter.CTkFrame(self.main_frame, fg_color=self.primary_pink)
        
        self.start_button = customtkinter.CTkButton(self.start_button_container, 
                                     text="Mulai Chatting!", 
                                     font=customtkinter.CTkFont(family='Arial', size=16, weight='bold'), 
                                     text_color='white', 
                                     fg_color=self.secondary_pink, 
                                     hover_color=self.dark_pink,
                                     height=50,
                                     border_width=0, 
                                     corner_radius=10,
                                     command=self.show_chat)
        
        self.start_button.pack(fill="x", ipady=5)
        self.start_button_container.place_forget() 

    def setup_footer(self):
        """Membuat footer navigasi."""
        self.footer_frame = customtkinter.CTkFrame(self, fg_color="white", height=70, corner_radius=0)
        self.footer_frame.grid(row=2, column=0, sticky="ew")
        self.footer_frame.grid_propagate(False)
        self.footer_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)

        self.update_footer_colors()

    # ----------------------------------------------------------------------
    # --- Core Logic & State Management ---
    # ----------------------------------------------------------------------
    
    def reset_to_start(self, event=None):
        """Kembali ke halaman awal (menampilkan gambar Dino dan tombol Start)."""
        
        # 1. Hapus semua konten dari chat area dan sembunyikan
        for widget in self.chat_area_frame.winfo_children():
            widget.destroy()
            
        self.chat_area_frame.grid_forget()
        self.dino_image_container.place_forget()
            
        # 2. Tampilkan gambar Dino di halaman start
        if self.dino_ctk_start_image:
            if not self.dino_image_label:
                self.dino_image_label = customtkinter.CTkLabel(self.dino_image_container, image=self.dino_ctk_start_image, text="", fg_color=self.primary_pink)
                self.dino_image_label.pack(pady=20)
            else:
                self.dino_image_label.configure(image=self.dino_ctk_start_image)
                self.dino_image_label.pack(pady=20)
            
            self.dino_image_container.place(relx=0.5, rely=0.35, anchor="center")
        else:
            # Fallback teks ikon
            if not self.dino_image_label:
                self.dino_image_label = customtkinter.CTkLabel(self.dino_image_container, text=self.dino_icon_text, font=customtkinter.CTkFont(family='Arial', size=100), text_color=self.bot_icon_color, fg_color=self.primary_pink)
                self.dino_image_label.pack(pady=20)
            else:
                self.dino_image_label.configure(text=self.dino_icon_text, font=customtkinter.CTkFont(family='Arial', size=100), text_color=self.bot_icon_color, fg_color=self.primary_pink)
                self.dino_image_label.pack(pady=20)
            self.dino_image_container.place(relx=0.5, rely=0.35, anchor="center")
            
        # 3. Tampilkan tombol Start
        self.start_button_container.place(relx=0.5, rely=0.65, anchor="center", relwidth=0.5)
        
        # 4. Sembunyikan tombol kembali
        self.back_button_label.grid_forget()
        
        # 5. Update state ke halaman Start (0) dan update footer
        self.current_page = 0 
        self.update_footer_colors()
        
    def update_footer_colors(self):
        """Memperbarui warna ikon footer sesuai current_page."""
        
        for widget in self.footer_frame.winfo_children():
            widget.destroy()
            
        footer_elements = [
            ("🏠", "Home", 0), 
            ("🗓️", "Calendar", 0), 
            ("♡", "Heart", 0), 
            ("💬", "Chat", 1) 
        ]

        for i, (icon_char, name, page_index) in enumerate(footer_elements):
            color = self.secondary_pink if page_index == self.current_page else 'gray'
            
            nav_label = customtkinter.CTkLabel(self.footer_frame, 
                                 text=icon_char, 
                                 font=customtkinter.CTkFont(family='Arial', size=30, weight='bold' if page_index == self.current_page else 'normal'), 
                                 text_color=color, 
                                 fg_color="white",
                                 cursor="hand2")
            nav_label.grid(row=0, column=i, sticky="nsew", pady=5)

            # Bind event klik
            if page_index == 1:
                nav_label.bind("<Button-1>", lambda e: self.show_chat())
            elif page_index == 0 and self.current_page == 1:
                nav_label.bind("<Button-1>", self.reset_to_start)


    def _create_chat_bubble(self, parent_frame, text, is_bot=True):
        """Membuat gelembung obrolan yang custom menggunakan CTk."""
        
        bg_color = self.light_pink if is_bot else self.user_bubble_color
        text_color = self.dark_pink if is_bot else self.user_text_color
        align_sticky = "w" if is_bot else "e"
        
        chat_container = customtkinter.CTkFrame(parent_frame, fg_color=self.primary_pink)
        chat_container.pack(anchor=align_sticky, pady=(10, 0), padx=20, fill='x' if not is_bot else 'none')
        chat_container.grid_columnconfigure(0, weight=1) # Agar elemen di dalamnya bisa align

        # --- Ikon Bot di Kiri (Hanya untuk Bot) ---
        if is_bot:
            icon_container = customtkinter.CTkFrame(chat_container, fg_color=self.primary_pink)
            icon_container.grid(row=0, column=0, sticky="nw", padx=(0, 5))
            
            if self.luna_ctk_icon:
                customtkinter.CTkLabel(icon_container, image=self.luna_ctk_icon, text="").pack(anchor="sw")
            else:
                customtkinter.CTkLabel(icon_container, text=self.dino_icon_text, font=customtkinter.CTkFont(family='Arial', size=18), text_color=self.bot_icon_color).pack(anchor="sw")
                
            # Gelembung di samping ikon
            bubble_col = 1
            bubble_sticky = "w"
        else:
            # User bubble: menggunakan kolom penuh dan sticky 'e'
            bubble_col = 0
            bubble_sticky = "e"
            
        # --- Membuat Gelembung ---
        bubble_frame = customtkinter.CTkFrame(chat_container, 
                                fg_color=bg_color, 
                                border_color=self.secondary_pink,
                                border_width=1.5,
                                corner_radius=15)
        
        # Posisikan gelembung
        if is_bot:
            # Gunakan grid untuk menempatkan bubble di sebelah ikon
            bubble_frame.grid(row=0, column=1, sticky=bubble_sticky, padx=(0, 0))
        else:
             # Gunakan grid untuk menempatkan bubble di kanan (kolom 0)
            bubble_frame.grid(row=0, column=0, sticky=bubble_sticky, padx=(0, 0))

        # Label Teks di dalam gelembung
        chat_label = customtkinter.CTkLabel(bubble_frame, 
                              text=text, 
                              font=customtkinter.CTkFont(family='Arial', size=12), 
                              text_color=text_color, 
                              fg_color=bg_color,
                              justify='left', 
                              wraplength=450, 
                              padx=15, 
                              pady=10)
        chat_label.pack(fill="both", expand=True)
        
        # Auto-scroll ke bawah
        parent_frame.update_idletasks()
        parent_frame.yview_moveto(1.0)


    def handle_category_click(self, category_name):
        """Menangani klik kategori, menghapus tombol lama, menampilkan pertanyaan."""
        
        for widget in self.chat_area_frame.winfo_children():
            if isinstance(widget, customtkinter.CTkButton):
                widget.destroy()

        self._create_chat_bubble(self.chat_area_frame, category_name, is_bot=False)

        if category_name == "Pelacakan Siklus":
            questions = ["Haid aku telat, wajar nggak?", "Haid aku sedikit, normal?", "Darah haid warnanya coklat, kenapa?", "Normal nggak kalau ada gumpalan darah?", "Hari pertama/terakhir darahnya sedikit banget, wajar?"]
        elif category_name == "Keluhan Fisik & PMS":
            questions = ["Hari pertama haid sakit banget, normal?", "Kenapa mood gampang jelek pas mau haid?", "Kenapa perut kembung waktu haid?"]
        elif category_name == "Aktivitas & Kebiasaan Saat Haid":
            questions = ["Minum es pas haid boleh nggak?", "Olahraga pas haid boleh?"]
        else:
            questions = ["Apa lagi yang ingin Anda tanyakan?", "Kembali ke Kategori Utama"]
        
        self._create_chat_bubble(self.chat_area_frame, "Tentu, mari kita mulai. Silakan pilih pertanyaan di bawah ini:", is_bot=True)

        # Tampilkan tombol-tombol pertanyaan
        for q in questions:
            q_button = customtkinter.CTkButton(self.chat_area_frame, 
                                 text=q, 
                                 font=customtkinter.CTkFont(family='Arial', size=12), 
                                 text_color=self.dark_pink, 
                                 fg_color='white', 
                                 hover_color=self.light_pink,
                                 border_color=self.secondary_pink,
                                 border_width=1,
                                 corner_radius=8,
                                 command=partial(self.handle_question_click, q))
            
            q_button.pack(anchor="w", padx=40, pady=(8, 0)) 

    def handle_question_click(self, question):
        """Menangani klik pertanyaan, menampilkan jawaban, dan memunculkan kembali kategori."""
        
        for widget in self.chat_area_frame.winfo_children():
            if isinstance(widget, customtkinter.CTkButton):
                widget.destroy()

        self._create_chat_bubble(self.chat_area_frame, question, is_bot=False)
        
        response_text = self.ANSWERS.get(question, "Maaf, saya belum memiliki jawaban spesifik untuk pertanyaan ini. Apakah ada hal lain yang bisa saya bantu?")
        
        self._create_chat_bubble(self.chat_area_frame, response_text, is_bot=True)
        
        self.show_categories_after_answer()


    def show_categories_after_answer(self):
        """Menampilkan kembali tombol-tombol kategori setelah Bot memberikan jawaban."""
        
        self._create_chat_bubble(self.chat_area_frame, "Ada lagi yang ingin ditanyakan? Silakan pilih kategori di bawah:", is_bot=True)

        categories = ["Pelacakan Siklus", "Keluhan Fisik & PMS", "Aktivitas & Kebiasaan Saat Haid"]
        
        for cat in categories:
            category_button = customtkinter.CTkButton(self.chat_area_frame, 
                                        text=cat, 
                                        font=customtkinter.CTkFont(family='Arial', size=12, weight='bold'), 
                                        text_color='white', 
                                        fg_color=self.secondary_pink, 
                                        hover_color=self.dark_pink,
                                        border_width=0, 
                                        corner_radius=15,
                                        height=35,
                                        command=partial(self.handle_category_click, cat))
            
            category_button.pack(anchor="w", padx=40, pady=(10, 0)) 
            
    def show_chat(self):
        """Fungsi yang dipanggil saat tombol 'Start' diklik atau navigasi Chat."""
        
        # 1. Sembunyikan gambar Dino dan tombol Start
        self.start_button_container.place_forget()
        self.dino_image_container.place_forget()
        
        # 2. Hapus konten lama di chat area dan tampilkan scrollable frame
        for widget in self.chat_area_frame.winfo_children():
            widget.destroy()
            
        self.chat_area_frame.grid(row=0, column=0, sticky="nsew", padx=0, pady=0)
            
        # 3. Update state ke halaman chat (1) dan update footer
        self.current_page = 1
        self.update_footer_colors()

        # 4. Tampilkan tombol kembali di header
        self.back_button_label.grid(row=0, column=0, padx=(20, 0), pady=10)

        # 5. Tampilkan Chat Bubble Sambutan
        chat_text = (
            "Hi! Welcome to Period Care Assistant 🌸\n"
            "Saya di sini untuk membantu Anda memahami tubuh dan mendukung Anda melalui siklus menstruasi Anda. \n"
            "Untuk memulai, silakan pilih kategori yang sesuai dengan kebutuhan Anda."
        )
        
        self._create_chat_bubble(self.chat_area_frame, chat_text, is_bot=True)
        self.show_categories_after_answer() # Tampilkan kategori awal


if __name__ == "__main__":
    app = LunaAppDesktop()
    app.mainloop()