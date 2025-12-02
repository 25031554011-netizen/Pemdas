import customtkinter as ctk
import tkinter as tk
from tkinter import PhotoImage, font
from functools import partial

# Atur tampilan global CustomTkinter
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green") 

class LunaAppDesktop(ctk.CTk):
    # --- Data Jawaban (Dipotong untuk kerapihan, aslinya lengkap) ---
    ANSWERS = {
        "Haid aku telat, wajar nggak?": 
            "Wajar, tapi perlu dilihat seberapa telatnya. Siklus haid normal berkisar antara 21 hingga 35 hari...",
        "Normal nggak kalau ada gumpalan darah?": 
            "Ya, normal, selama ukurannya tidak terlalu besar. Gumpalan darah terjadi ketika aliran darah sangat deras...",
        "Haid aku sedikit, normal?": "Bisa normal, bisa juga tidak. Normal jika volume darah memang selalu sedikit atau terjadi di awal/akhir siklus...",
        "Darah haid warnanya coklat, kenapa?": "Itu sangat normal! Darah coklat adalah darah haid lama yang membutuhkan waktu lebih lama untuk keluar dari rahim...",
        "Hari pertama/terakhir darahnya sedikit banget, wajar?": "Wajar banget! Di awal siklus, darah baru mulai keluar dan alirannya belum deras...",
        "Hari pertama haid sakit banget, normal?": "Nyeri haid (dismenore) itu umum, tapi sakit yang sangat mengganggu perlu diwaspadai...",
        "Kenapa mood gampang jelek pas mau haid?": "Itu karena sindrom pramenstruasi (PMS). Beberapa hari hingga dua minggu sebelum haid, kadar hormon estrogen dan progesteron dalam tubuh berfluktuasi drastis...",
        "Kenapa perut kembung waktu haid?": "Kembung adalah keluhan PMS/haid yang umum. Ini disebabkan oleh peningkatan kadar hormon progesteron sebelum dan selama haid...",
        "Minum es pas haid boleh nggak?": "Boleh, itu hanya mitos. Tidak ada bukti ilmiah yang menunjukkan bahwa minum es atau air dingin dapat memengaruhi siklus haid...",
        "Olahraga pas haid boleh?": "Sangat dianjurkan! Olahraga ringan hingga sedang (seperti yoga, jalan kaki, atau berenang) justru dapat membantu meredakan kram...",
        "Apa lagi yang ingin Anda tanyakan?": "Saya senang membantu! Silakan pilih kategori atau ketik pertanyaan baru yang Anda miliki.",
        "Kembali ke Kategori Utama": "Silakan pilih salah satu kategori di bawah ini untuk memulai sesi chat yang baru."
    }

    def __init__(self, root):
        super().__init__()
        self.title("Period Care Assistant - CustomTkinter")
        self.geometry("800x600")
        
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.current_page = 0 

        # --- Warna-warna CustomTkinter (CTK) ---
        self.primary_pink = "#FCE4EC" 
        self.secondary_pink = "#D81B60" 
        self.light_pink = "#FFEBEE"
        self.dark_pink = "#880E4F" 
        
        # --- Muat Gambar Ikon ---
        self.luna_icon_header = None # Ikon kecil untuk header
        self.luna_image_start = None # Gambar besar untuk halaman Start
        self.dino_icon_text = "🦖" 
        self.luna_icon_text_color = '#4CAF50' # Hijau

        try:
            # --- PERBAIKAN: Menggunakan file luna_icon.png untuk kedua ukuran ---
            # Ikon kecil (Header)
            self.luna_icon_header = PhotoImage(file="assets/luna_icon.png").subsample(2, 2) 
            # Gambar besar (Halaman Start)
            self.luna_image_start = PhotoImage(file="assets/luna_icon.png").subsample(1, 1) 
        except tk.TclError as e:
            print(f"Peringatan: Gagal memuat gambar. {e}. Menggunakan ikon Dino Teks.")
            
        # --- Frame Utama dan Background ---
        self.main_frame = ctk.CTkFrame(self, fg_color=self.primary_pink)
        self.main_frame.grid(row=1, column=0, sticky="nsew") 

        # Container untuk Luna Image di halaman Start
        self.luna_image_container = ctk.CTkFrame(self.main_frame, fg_color=self.primary_pink)
        self.luna_image_label = None
        
        # --- Setup UI ---
        self.setup_header(self)
        self.setup_chat_area()
        self.setup_start_button()
        self.setup_footer(self)
        
        # Inisialisasi tampilan ke halaman Start
        self.reset_to_start()
        
    # ----------------------------------------------------------------------
    # --- UI Setup Functions ---
    # ----------------------------------------------------------------------

    def setup_header(self, root):
        header_frame = ctk.CTkFrame(root, fg_color="white", height=80, corner_radius=0)
        header_frame.grid(row=0, column=0, sticky="ew")
        header_frame.grid_columnconfigure(1, weight=1)

        self.back_button_label = ctk.CTkButton(
            header_frame, text="←", font=('Arial', 30), text_color=self.secondary_pink, 
            fg_color="transparent", hover_color="#F0F0F0", width=50, command=self.reset_to_start
        )
        self.back_button_label.grid(row=0, column=0, padx=10, pady=10)

        luna_container = ctk.CTkFrame(header_frame, fg_color="transparent")
        luna_container.grid(row=0, column=1, sticky="w")
        
        # Menggunakan ikon header
        if self.luna_icon_header:
            ctk.CTkLabel(luna_container, image=self.luna_icon_header, text="").grid(row=0, column=0, rowspan=2, padx=(0, 10))
        else:
            ctk.CTkLabel(luna_container, text=self.dino_icon_text, font=('Arial', 24), text_color=self.luna_icon_text_color).grid(row=0, column=0, rowspan=2, padx=(0, 10))

        luna_text_frame = ctk.CTkFrame(luna_container, fg_color="transparent")
        luna_text_frame.grid(row=0, column=1, sticky="w")
        ctk.CTkLabel(luna_text_frame, text="Bot Luna", font=('Arial', 18, 'bold'), text_color=self.dark_pink).grid(row=0, column=0, sticky="w")
        ctk.CTkLabel(luna_text_frame, text="Online", font=('Arial', 12), text_color=self.secondary_pink).grid(row=1, column=0, sticky="w")

        ctk.CTkButton(header_frame, text="...", font=('Arial', 30, 'bold'), text_color=self.secondary_pink, fg_color="transparent", hover_color="#F0F0F0", width=50).grid(row=0, column=2, padx=10)

    def setup_chat_area(self):
        self.chat_area_scroll_frame = ctk.CTkScrollableFrame(self.main_frame, fg_color=self.primary_pink)
        self.chat_area_scroll_frame.pack(fill="both", expand=True)
        
        self.chat_area_frame = self.chat_area_scroll_frame
        self.chat_area_frame.grid_columnconfigure(0, weight=1) 

    def setup_start_button(self):
        self.start_button_container = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        
        self.start_button = ctk.CTkButton(self.start_button_container, 
                                        text="Start", 
                                        font=('Arial', 20, 'bold'), text_color="white", 
                                        fg_color=self.secondary_pink, hover_color=self.dark_pink, 
                                        corner_radius=25, height=50,
                                        command=self.show_chat)
        
        self.start_button.pack(fill="x", ipady=5, padx=20)
        
        self.start_button_container.place_forget() 

    def setup_footer(self, root):
        self.footer_frame = ctk.CTkFrame(root, fg_color="white", height=70, corner_radius=0)
        self.footer_frame.grid(row=2, column=0, sticky="ew")
        self.footer_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        
        self.nav_items = [
            ("🏠", "Home", 0, self.reset_to_start),      
            ("🗓️", "Calendar", 2, self.show_polos_page), 
            ("♡", "Love", 2, self.show_polos_page),       
            ("💬", "Chat", 1, self.show_chat)            
        ]
        
        self.update_footer_colors()

    def _create_chat_bubble(self, parent_frame, text, is_bot=True):
        
        chat_container = ctk.CTkFrame(parent_frame, fg_color="transparent")
        chat_container.pack(anchor="w" if is_bot else "e", pady=(10, 0), padx=20)
        
        bubble_frame = ctk.CTkFrame(chat_container, 
                                 fg_color=self.light_pink, 
                                 border_color=self.secondary_pink,
                                 border_width=2,
                                 corner_radius=15)
        
        bubble_frame.pack(side="left", anchor="w" if is_bot else "e", padx=(10 if is_bot else 0, 10))

        chat_label = ctk.CTkLabel(bubble_frame, 
                              text=text, font=('Arial', 14), text_color=self.dark_pink, 
                              fg_color=self.light_pink, justify='left', wraplength=400,
                              padx=20, pady=15)
        chat_label.pack(fill="both", expand=True)
        
        self.chat_area_scroll_frame.update_idletasks()
        self.chat_area_scroll_frame._parent_canvas.yview_moveto(1.0)

    # ----------------------------------------------------------------------
    # --- Core Logic & State Management ---
    # ----------------------------------------------------------------------

    def clear_content(self):
        for widget in self.chat_area_scroll_frame.winfo_children():
            widget.destroy()
        
        self.start_button_container.place_forget()
        self.luna_image_container.place_forget()

    def reset_to_start(self, event=None):
        """Kembali ke halaman awal (Gambar Dino & Tombol Start)."""
        
        self.clear_content() 

        # 1. Tampilkan Gambar Luna di halaman start
        if self.luna_image_start:
            if not self.luna_image_label:
                # Menggunakan gambar besar
                self.luna_image_label = ctk.CTkLabel(self.luna_image_container, image=self.luna_image_start, text="", fg_color=self.primary_pink)
                self.luna_image_label.pack(pady=20) 
            
            self.luna_image_container.place(relx=0.5, rely=0.35, anchor="center") 
        else:
            # Fallback jika gambar gagal dimuat
            if not self.luna_image_label: 
                self.luna_image_label = ctk.CTkLabel(self.luna_image_container, text=self.dino_icon_text, font=('Arial', 100), text_color=self.luna_icon_text_color, fg_color=self.primary_pink)
                self.luna_image_label.pack(pady=20)
            else:
                self.luna_image_label.config(text=self.dino_icon_text, font=('Arial', 100), text_color=self.luna_icon_text_color, fg_color=self.primary_pink)
                self.luna_image_label.pack(pady=20)
            self.luna_image_container.place(relx=0.5, rely=0.35, anchor="center")
            
        # 2. Tampilkan tombol Start (geser sedikit ke atas)
        self.start_button_container.place(relx=0.5, rely=0.65, anchor="center", relwidth=0.5) 
        
        # 3. Update state
        self.current_page = 0 
        self.update_footer_colors()
        
    def show_polos_page(self, event=None):
        """Menampilkan halaman polos (untuk Home, Kalender, Love)."""
        
        self.clear_content() 
        
        ctk.CTkLabel(self.chat_area_scroll_frame, 
                 text="Halaman Polos", 
                 font=('Arial', 24, 'bold'), 
                 text_color='gray', 
                 fg_color=self.primary_pink).pack(pady=100)
                 
        self.current_page = 2
        self.update_footer_colors()

    def update_footer_colors(self):
        """Memperbarui warna ikon footer sesuai current_page."""
        
        for widget in self.footer_frame.winfo_children():
            widget.destroy()
            
        for i, (icon_char, name, page_index, command_func) in enumerate(self.nav_items):
            color = self.secondary_pink if page_index == self.current_page else 'gray'
            weight = 'bold' if page_index == self.current_page else 'normal'
            
            nav_button = ctk.CTkButton(self.footer_frame, 
                                 text=icon_char, 
                                 font=('Arial', 30, weight), 
                                 text_color=color, 
                                 fg_color="transparent",
                                 hover_color=self.secondary_pink + "1A", 
                                 command=command_func if name == "Chat" else self.show_polos_page, # Bind command
                                 width=50) 

            nav_button.grid(row=0, column=i, sticky="nsew", padx=5, pady=5)


    def handle_category_click(self, category_name):
        
        for widget in self.chat_area_frame.winfo_children():
            if isinstance(widget, ctk.CTkButton):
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
            q_button = ctk.CTkButton(self.chat_area_frame, 
                                 text=q, font=('Arial', 12), text_color=self.dark_pink, fg_color="white", 
                                 hover_color="#F0F0F0", corner_radius=10, 
                                 command=partial(self.handle_question_click, q))
            q_button.pack(anchor="w", padx=40, pady=(5, 0)) 

    def handle_question_click(self, question):
        
        for widget in self.chat_area_frame.winfo_children():
            if isinstance(widget, ctk.CTkButton):
                widget.destroy()

        self._create_chat_bubble(self.chat_area_frame, question, is_bot=False)
        
        response_text = self.ANSWERS.get(question, "Maaf, saya belum memiliki jawaban spesifik untuk pertanyaan ini. Apakah ada hal lain yang bisa saya bantu?")
        
        self._create_chat_bubble(self.chat_area_frame, response_text, is_bot=True)
        
        self.show_categories()


    def show_categories(self):
        """Menampilkan tombol-tombol kategori."""
        categories = ["Pelacakan Siklus", "Keluhan Fisik & PMS", "Aktivitas & Kebiasaan Saat Haid"]
        
        for cat in categories:
            category_button = ctk.CTkButton(self.chat_area_frame, 
                                        text=cat, font=('Arial', 12, 'bold'), text_color='white', 
                                        fg_color=self.secondary_pink, hover_color=self.dark_pink, corner_radius=20,
                                        padx=15, pady=8,
                                        command=partial(self.handle_category_click, cat))
            
            category_button.pack(anchor="w", padx=40, pady=(10, 0)) 

    def show_chat(self, event=None):
        """Fungsi yang dipanggil saat tombol 'Start' atau ikon Chat diklik."""
        
        self.clear_content() 
            
        self.current_page = 1
        self.update_footer_colors()

        chat_text = (
            "Hi! Welcome to Period Care Assistant 🌸\n"
            "I'm here to help you understand your body and support you through your\n"
            "menstrual cycle. To get started, choose the category that fits your needs."
        )
        
        self._create_chat_bubble(self.chat_area_frame, chat_text, is_bot=True)
        self.show_categories()


if __name__ == "__main__":
    app = LunaAppDesktop(tk.Tk()) 
    app.mainloop()