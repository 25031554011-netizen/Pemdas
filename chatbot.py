import tkinter as tk
from tkinter import PhotoImage, font
from functools import partial

class LunaAppDesktop:
    # --- Data Jawaban (Sudah Diperbarui) ---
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

    def __init__(self, root):
        self.root = root
        self.root.title("Period Care Assistant - Desktop")
        self.root.geometry("800x600")
        
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

        self.current_page = 0 # Mulai di halaman Start (0), Chat (1), atau halaman lain (2)

        # --- Warna-warna dari desain ---
        self.primary_pink = "#FCE4EC"      
        self.secondary_pink = "#D81B60"    
        self.light_pink = "#FFEBEE"        
        self.dark_pink = "#880E4F"         

        # --- Muat Gambar Ikon ---
        self.luna_icon = None # Ini akan jadi ikon Dino di Header
        self.dino_start_image = None # Ini akan jadi gambar Dino di halaman Start
        self.calendar_icon = None
        self.dino_icon_text = "🦖" 

        try:
            # Untuk ikon Dino di Header
            self.luna_icon = PhotoImage(file="assets/luna_icon.png").subsample(2, 2)
            # Untuk gambar Dino di halaman Start (Ukuran yang lebih besar)
            self.dino_start_image = PhotoImage(file="assets/dino_avatar.png").subsample(1, 1) # Sesuaikan subsample jika perlu
        except tk.TclError as e:
            print(f"Peringatan: Gagal memuat gambar. {e}. Menggunakan ikon Dino Teks.")
            
        # --- Frame Utama dan Background ---
        self.main_frame = tk.Frame(root, bg=self.primary_pink)
        self.main_frame.grid(row=1, column=0, sticky="nsew") 

        # Container untuk Dino Image di halaman Start
        self.dino_image_container = tk.Frame(self.main_frame, bg=self.primary_pink)
        self.dino_image_label = None # Akan dibuat di reset_to_start
        
        self.setup_header(root)
        self.setup_chat_area()
        self.setup_start_button()
        self.setup_footer(root)
        
        # Inisialisasi tampilan ke halaman Start
        self.reset_to_start()
        
    # ----------------------------------------------------------------------
    # --- UI Setup Functions ---
    # ----------------------------------------------------------------------

    def setup_header(self, root):
        header_frame = tk.Frame(root, bg="white", height=80)
        header_frame.grid(row=0, column=0, sticky="ew")
        header_frame.grid_propagate(False)

        self.back_button_label = tk.Label(
            header_frame, 
            text="←", 
            font=('Arial', 30), 
            fg=self.secondary_pink, 
            bg="white"
        )
        self.back_button_label.pack(side="left", padx=(20, 0), pady=10)
        self.back_button_label.bind("<Button-1>", self.reset_to_start) 


        luna_container = tk.Frame(header_frame, bg="white")
        luna_container.pack(side="left", padx=15)
        
        if self.luna_icon:
            tk.Label(luna_container, image=self.luna_icon, bg="white").pack(side="left")
        else:
            tk.Label(luna_container, text=self.dino_icon_text, font=('Arial', 24), fg='#4CAF50', bg="white").pack(side="left")

        luna_text_frame = tk.Frame(luna_container, bg="white")
        luna_text_frame.pack(side="left", padx=(10, 0))
        tk.Label(luna_text_frame, text="Bot Luna", font=('Arial', 18, 'bold'), fg=self.dark_pink, bg="white").pack(anchor="w")
        tk.Label(luna_text_frame, text="Online", font=('Arial', 12), fg=self.secondary_pink, bg="white").pack(anchor="w")

        tk.Label(header_frame, text="...", font=('Arial', 30, 'bold'), fg=self.secondary_pink, bg="white").pack(side="right", padx=(0, 20), pady=10)

    def setup_chat_area(self):
        canvas_container = tk.Frame(self.main_frame, bg=self.primary_pink)
        canvas_container.pack(fill="both", expand=True)
        
        self.chat_area_canvas = tk.Canvas(canvas_container, bg=self.primary_pink, highlightthickness=0)
        self.chat_area_canvas.pack(side="left", fill="both", expand=True)
        
        scrollbar = tk.Scrollbar(canvas_container, orient="vertical", command=self.chat_area_canvas.yview)
        scrollbar.pack(side="right", fill="y")
        self.chat_area_canvas.config(yscrollcommand=scrollbar.set)
        
        self.chat_area_frame = tk.Frame(self.chat_area_canvas, bg=self.primary_pink)
        self.canvas_window = self.chat_area_canvas.create_window((0, 0), window=self.chat_area_frame, anchor="nw")
        
        self.chat_area_frame.bind("<Configure>", lambda e: self.chat_area_canvas.configure(scrollregion = self.chat_area_canvas.bbox("all")))
        self.chat_area_canvas.bind('<Configure>', self._resize_frame_width)

    def _resize_frame_width(self, event):
        self.chat_area_canvas.itemconfig(self.canvas_window, width=event.width)

    def setup_start_button(self):
        # Frame penampung start button di halaman awal
        self.start_button_container = tk.Frame(self.main_frame, bg=self.primary_pink)
        
        self.start_button = tk.Button(self.start_button_container, 
                                        text="Start", 
                                        font=('Arial', 20, 'bold'), fg='white', bg=self.secondary_pink, 
                                        relief='flat', bd=0, height=2, command=self.show_chat)
        
        self.start_button.pack(fill="x", ipady=5)
        self.start_button.configure(highlightbackground=self.secondary_pink, highlightthickness=3, borderwidth=0)
        
        # Sembunyikan secara default saat inisialisasi
        self.start_button_container.place_forget() 


    def setup_footer(self, root):
        self.footer_frame = tk.Frame(root, bg="white", height=70)
        self.footer_frame.grid(row=2, column=0, sticky="ew")
        self.footer_frame.grid_propagate(False)
        
        self.nav_icons = [("🏠", 0), ("🗓️", 0), ("♡", 0), ("💬", 1)] 
        
        # Untuk inisialisasi, warna akan diatur oleh update_footer_colors
        self.update_footer_colors()

    # ----------------------------------------------------------------------
    # --- Core Logic & State Management ---
    # ----------------------------------------------------------------------
    
    def reset_to_start(self, event=None):
        """Kembali ke halaman awal (menampilkan gambar Dino dan tombol Start)."""
        
        # 1. Hapus semua konten dari chat area
        for widget in self.chat_area_frame.winfo_children():
            widget.destroy()
        self.dino_image_container.place_forget() # Sembunyikan container gambar dulu
            
        # 2. Tampilkan gambar Dino di halaman start
        if self.dino_start_image:
            if not self.dino_image_label:
                self.dino_image_label = tk.Label(self.dino_image_container, image=self.dino_start_image, bg=self.primary_pink)
                self.dino_image_label.pack(pady=20) # Padding atas untuk gambar
            else:
                self.dino_image_label.config(image=self.dino_start_image)
                self.dino_image_label.pack(pady=20) # Pastikan tetap ada padding
            
            # Posisikan gambar Dino di atas tombol start
            self.dino_image_container.place(relx=0.5, rely=0.35, anchor="center") # Sesuaikan 'rely'
        else:
            # Fallback jika gambar Dino tidak dimuat
            if not self.dino_image_label: # Jika label teks belum ada
                self.dino_image_label = tk.Label(self.dino_image_container, text=self.dino_icon_text, font=('Arial', 100), fg='#4CAF50', bg=self.primary_pink)
                self.dino_image_label.pack(pady=20)
            else:
                self.dino_image_label.config(text=self.dino_icon_text, font=('Arial', 100), fg='#4CAF50', bg=self.primary_pink)
                self.dino_image_label.pack(pady=20)
            self.dino_image_container.place(relx=0.5, rely=0.35, anchor="center")
            
        # 3. Tampilkan tombol Start (geser sedikit ke atas)
        self.start_button_container.place(relx=0.5, rely=0.65, anchor="center", relwidth=0.5) # Sesuaikan 'rely'
        
        # 4. Update state ke halaman Start (0) dan update footer
        self.current_page = 0 
        self.update_footer_colors()
        
    def update_footer_colors(self):
        """Memperbarui warna ikon footer sesuai current_page."""
        
        for widget in self.footer_frame.winfo_children():
            widget.destroy()
            
        # Icons for footer (e.g., ("🏠", "Home", 0), ("🗓️", "Calendar", 0), ("♡", "Heart", 0), ("💬", "Chat", 1))
        # Menggunakan tuple (ikon, nama, page_index) untuk fleksibilitas
        footer_elements = [
            ("🏠", "Home", 0), # Halaman Home (misal: ini halaman utama non-chat)
            ("🗓️", "Calendar", 0), 
            ("♡", "Heart", 0), 
            ("💬", "Chat", 1) # Halaman Chat
        ]

        for icon_char, name, page_index in footer_elements:
            color = self.secondary_pink if page_index == self.current_page else 'gray'
            weight = 'bold' if page_index == self.current_page else 'normal'
            
            # Jika ada icon khusus untuk kalender
            if name == "Calendar" and self.calendar_icon:
                # Membuat frame kecil untuk menampung label gambar dan teks (jika diperlukan)
                icon_frame = tk.Frame(self.footer_frame, bg="white")
                icon_frame.pack(side="left", expand=True)
                tk.Label(icon_frame, image=self.calendar_icon, bg="white").pack()
                # Jika ingin menambahkan teks nama di bawah ikon:
                # tk.Label(icon_frame, text=name, font=('Arial', 8), fg=color, bg="white").pack()
            else:
                # Teks ikon biasa
                nav_label = tk.Label(self.footer_frame, 
                                     text=icon_char, 
                                     font=('Arial', 30, weight), 
                                     fg=color, 
                                     bg="white")
                nav_label.pack(side="left", expand=True)

    def _create_chat_bubble(self, parent_frame, text, is_bot=True):
        chat_container = tk.Frame(parent_frame, bg=self.primary_pink)
        chat_container.pack(anchor="w" if is_bot else "e", pady=(10, 0), padx=20)

        if is_bot:
            tail_canvas = tk.Canvas(chat_container, width=15, height=15, bg=self.primary_pink, highlightthickness=0)
            tail_canvas.pack(side="left", anchor="sw", padx=(0, 0)) 
            tail_canvas.create_polygon(0, 15, 15, 15, 15, 0, fill=self.light_pink, outline=self.secondary_pink, tags="tail_fill")
            tail_canvas.create_line(0, 15, 15, 0, fill=self.secondary_pink, tags="tail_border")
        
        bubble_frame = tk.Frame(chat_container, 
                                 bg=self.light_pink, highlightbackground=self.secondary_pink,
                                 highlightcolor=self.secondary_pink, highlightthickness=2)
        
        bubble_frame.pack(side="left", anchor="w" if is_bot else "e", padx=(0, 0))

        chat_label = tk.Label(bubble_frame, 
                              text=text, font=('Arial', 14), fg=self.dark_pink, bg=self.light_pink,
                              justify='left', wraplength=400, padx=20, pady=15)
        chat_label.pack(fill="both", expand=True)
        
        self.chat_area_canvas.update_idletasks()
        self.chat_area_canvas.yview_moveto(1.0)


    def handle_category_click(self, category_name):
        
        for widget in self.chat_area_frame.winfo_children():
            if isinstance(widget, tk.Button):
                widget.destroy()

        self._create_chat_bubble(self.chat_area_frame, f"Saya ingin tahu tentang {category_name}", is_bot=False)

        if category_name == "Pelacakan Siklus":
            questions = ["Haid aku telat, wajar nggak?", "Haid aku sedikit, normal?", "Darah haid warnanya coklat, kenapa?", "Normal nggak kalau ada gumpalan darah?", "Hari pertama/terakhir darahnya sedikit banget, wajar?"]
        elif category_name == "Keluhan Fisik & PMS":
            questions = ["Hari pertama haid sakit banget, normal?", "Kenapa mood gampang jelek pas mau haid?", "Kenapa perut kembung waktu haid?"]
        elif category_name == "Aktivitas & Kebiasaan Saat Haid":
            questions = ["Minum es pas haid boleh nggak?", "Olahraga pas haid boleh?"]
        else:
            questions = ["Apa lagi yang ingin Anda tanyakan?", "Kembali ke Kategori Utama"]
        
        self._create_chat_bubble(self.chat_area_frame, "Tentu, mari kita mulai. Silakan pilih pertanyaan di bawah ini:", is_bot=True)

        for q in questions:
            q_button = tk.Button(self.chat_area_frame, 
                                 text=q, font=('Arial', 12), fg=self.dark_pink, bg='white', 
                                 relief='flat', bd=1, padx=10, 
                                 command=partial(self.handle_question_click, q))
            q_button.pack(anchor="w", padx=40, pady=(5, 0)) 

    def handle_question_click(self, question):
        
        for widget in self.chat_area_frame.winfo_children():
            if isinstance(widget, tk.Button):
                widget.destroy()

        self._create_chat_bubble(self.chat_area_frame, question, is_bot=False)
        
        response_text = self.ANSWERS.get(question, "Maaf, saya belum memiliki jawaban spesifik untuk pertanyaan ini. Apakah ada hal lain yang bisa saya bantu?")
        
        self._create_chat_bubble(self.chat_area_frame, response_text, is_bot=True)
        
        self.show_categories()


    def show_categories(self):
        """Menampilkan tombol-tombol kategori."""
        categories = ["Pelacakan Siklus", "Keluhan Fisik & PMS", "Aktivitas & Kebiasaan Saat Haid"]
        
        for cat in categories:
            category_button = tk.Button(self.chat_area_frame, 
                                        text=cat, font=('Arial', 12, 'bold'), fg='white', 
                                        bg=self.secondary_pink, relief='flat', bd=0, padx=15, pady=8,
                                        command=partial(self.handle_category_click, cat))
            
            category_button.pack(anchor="w", padx=40, pady=(10, 0)) 

    def show_chat(self):
        """Fungsi yang dipanggil saat tombol 'Start' diklik atau saat inisialisasi chat."""
        
        # 1. Sembunyikan gambar Dino dan tombol Start
        self.start_button_container.place_forget()
        self.dino_image_container.place_forget()
        
        # 2. Hapus konten lama di chat area
        for widget in self.chat_area_frame.winfo_children():
            widget.destroy()
            
        # 3. Update state ke halaman chat (1) dan update footer
        self.current_page = 1
        self.update_footer_colors()

        # 4. Tampilkan Chat Bubble Sambutan
        chat_text = (
            "Hi! Welcome to Period Care Assistant 🌸\n"
            "I'm here to help you understand your body and support you through your\n"
            "menstrual cycle. To get started, choose the category that fits your needs."
        )
        
        self._create_chat_bubble(self.chat_area_frame, chat_text, is_bot=True)
        self.show_categories()


if __name__ == "__main__":
    root = tk.Tk()
    app = LunaAppDesktop(root)
    root.mainloop()