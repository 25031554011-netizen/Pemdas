import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from functools import partial
from PIL import Image, ImageTk 
import os 

# --- Konfigurasi Awal ---
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green") 
# Gunakan os.path.dirname(__file__) untuk mendapatkan direktori skrip, ini membuat path lebih aman
BASE_DIR = os.path.dirname(os.path.abspath(__file__)) 

# --- Data Pose Yoga (PATH GAMBAR DIUBAH KE STRING LANGSUNG, SESUAI PERMINTAAN) ---
yoga_poses_data = [
    {
        "name": "Butterfly Pose (Baddha Konasana)",
        "image_path": "assets/butterfly_pose.jpeg", 
        "benefits": "Membantu melancarkan sirkulasi darah di daerah panggul | Memperbaiki ketidakteraturan siklus menstruasi.",
        "instructions": ["Duduk dengan tubuh tegak lurus ke atas.", "Perlahan satukan telapak kaki berlawanan, dan tarik tumit ke selangkangan.", "Tekan kedua lutut secara perlahan dengan pernapasan konstan dan tahan selama 30-60 detik.", "Kemudian tarik napas, perlahan angkat lutut, pegang bagian depan betis dengan kedua tangan, rilekskan punggung, dan ulangi latihan."]
    },
    {
        "name": "Cat Pose (Marjaryasana)",
        "image_path": "assets/cat_pose.jpeg", 
        "benefits": "Memperkuat kembalinya darah ke rongga perut | Melancarkan keluarnya darah haid | Meredakan nyeri haid dan ketidaknyamanan, serta meredakan sakit pinggang.",
        "instructions": ["Ambil posisi merangkak dengan paha tegak lurus dengan betis dan dada.", "Tahan telapak tangan di atas lantai, lengan tegak lurus dengan tanah, selebar bahu, dan ujung jari mengarah ke depan.", "Jaga pinggang agar tetap lurus, betis dan punggung kaki menyentuh lantai.", "Saat menarik napas, perlahan angkat pinggul, tekuk pinggang sedikit ke bawah, lihat ke depan, turunkan bahu, dan jaga tulang belakang, leher, serta tulang belakang dalam garis lurus."]
    },
    {
        "name": "Reclining Bound Angle Pose (Supta Baddha Konasana)",
        "image_path": "assets/reclining_bound_angle_pose.jpeg", 
        "benefits": "Mengatur tekanan darah | Meredakan nyeri punggung bawah | Meredakan nyeri haid.",
        "instructions": ["Berbaring telentang, letakkan salah satu ujung bantal di pantat dan letakkan selimut di ujung atas kepala (sebagai penyangga).", "Satukan kaki (seperti Butterfly Pose), tumit diselipkan ke selangkangan, paha mengarah ke samping luar.", "Rentangkan kedua tangan ke samping dengan siku di lantai, telapak tangan mengarah ke atas.", "Pada awal latihan, tetap dalam pose ini selama 1 menit. Dengan latihan terus menerus, waktu dapat diperpanjang menjadi 5-10 menit."]
    },
    {
        "name": "Pillow Baby Pose (Modifikasi Balasana)",
        "image_path": "assets/pillow_baby_pose.jpeg", 
        "benefits": "Meregangkan otot-otot punggung bawah | Mengendurkan seluruh tubuh | Mengurangi stres mental.",
        "instructions": ["Ambil posisi berlutut, letakkan bantal di antara kedua kaki, dengan dua kaki saling bersentuhan.", "Baringkan kepala dan tubuh di atas bantal. Dahi atau pipi berada di atas bantal, dan leher sejajar dengan tulang belakang.", "Letakkan tangan di atas lantai atau di sisi tubuh.", "Bekerja sama dengan pernapasan perut, pertahankan pose ini untuk waktu yang tak terbatas. Ingat untuk beralih ke sisi lain untuk mempertahankan peregangan yang merata di kedua sisi leher."]
    }
]

class LunaAppDesktop(ctk.CTk):
    # --- Data Jawaban Chatbot (Dipotong) ---
    ANSWERS = {
        "Haid aku telat, wajar nggak?": "Wajar, tapi perlu dilihat seberapa telatnya. Siklus haid normal berkisar antara 21 hingga 35 hari...",
        "Normal nggak kalau ada gumpalan darah?": "Ya, normal, selama ukurannya tidak terlalu besar. Gumpalan darah terjadi ketika aliran darah sangat deras...",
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
        self.title("Period Care Assistant")
        self.geometry("800x600")
        
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.current_page = 0 

        # --- Warna-warna CTK ---
        self.primary_pink = "#FCE4EC" 
        self.secondary_pink = "#D81B60" 
        self.light_pink = "#FFEBEE"
        self.dark_pink = "#880E4F" 
        
        # --- Image Storage ---
        self.luna_icon_header = None 
        self.luna_image_start = None 
        self.dino_icon_text = "🦖" 
        self.luna_icon_text_color = '#4CAF50' 
        self.sc_tk_image_ref = None # PENTING: Untuk gambar Canvas di SelfCare

        try:
            # Gunakan path yang lebih aman untuk memuat gambar utama
            img_path = os.path.join(BASE_DIR, "assets", "luna_icon.png")
            pil_image = Image.open(img_path)
            
            # Simpan objek CTkImage sebagai atribut kelas untuk mencegah GC
            self.luna_icon_header = ctk.CTkImage(light_image=pil_image, size=(35, 35))
            self.luna_image_start = ctk.CTkImage(light_image=pil_image, size=(150, 150))
        except Exception as e:
            print(f"Peringatan: Gagal memuat gambar utama. Pastikan assets/luna_icon.png ada. Error: {e}")
            self.luna_icon_header = None
            self.luna_image_start = None
            
        # --- Setup UI ---
        self.main_frame = ctk.CTkFrame(self, fg_color=self.primary_pink)
        self.main_frame.grid(row=1, column=0, sticky="nsew") 

        self.luna_image_container = ctk.CTkFrame(self.main_frame, fg_color=self.primary_pink)
        self.luna_image_label = None
        
        self.setup_header(self)
        self.setup_chat_area()
        self.setup_start_button()
        self.setup_footer(self)
        
        self.reset_to_start()
        
    # ----------------------------------------------------------------------
    # --- UI Setup (Header, Footer, Chat Area, Start Button) ---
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
                                        text="Start", font=('Arial', 20, 'bold'), text_color="white", 
                                        fg_color=self.secondary_pink, hover_color=self.dark_pink, 
                                        corner_radius=25, height=50, command=self.show_chat)
        
        self.start_button.pack(fill="x", ipady=5, padx=20)
        self.start_button_container.place_forget() 

    def setup_footer(self, root):
        self.footer_frame = ctk.CTkFrame(root, fg_color="white", height=70, corner_radius=0)
        self.footer_frame.grid(row=2, column=0, sticky="ew")
        self.footer_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        
        self.nav_items = [
            ("🏠", "Home", 0, self.reset_to_start),      
            ("🗓️", "Calendar", 2, self.show_polos_page), 
            ("♡", "Love", 3, self.show_selfcare_page), 
            ("💬", "Chat", 1, self.show_chat)            
        ]
        
        self.update_footer_colors()

    # ----------------------------------------------------------------------
    # --- LOGIC UTILITY FUNCTIONS (Chat Bubbles & Clearing) ---
    # ----------------------------------------------------------------------

    def clear_content(self):
        for widget in self.chat_area_scroll_frame.winfo_children():
            widget.destroy()
        
        self.start_button_container.place_forget()
        self.luna_image_container.place_forget()
        
        self.chat_area_scroll_frame.grid_columnconfigure(0, weight=1)
        self.chat_area_scroll_frame.grid_columnconfigure(1, weight=0)
        self.chat_area_scroll_frame.grid_columnconfigure(2, weight=0)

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

    def update_footer_colors(self):
        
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
                                 command=command_func,
                                 width=50) 

            nav_button.grid(row=0, column=i, sticky="nsew", padx=5, pady=5)
            
    # ----------------------------------------------------------------------
    # --- PAGE LOGIC FUNCTIONS (Halaman Chat, Polos, Start) ---
    # ----------------------------------------------------------------------

    def reset_to_start(self, event=None):
        """Halaman 0: Halaman Awal (Default)"""
        
        self.clear_content() 

        # 1. Tampilkan Gambar Luna di halaman start
        if self.luna_image_start:
            if not self.luna_image_label:
                self.luna_image_label = ctk.CTkLabel(self.luna_image_container, image=self.luna_image_start, text="", fg_color=self.primary_pink)
                self.luna_image_label.pack(pady=20) 
            
            self.luna_image_container.place(relx=0.5, rely=0.35, anchor="center") 
        else:
            if not self.luna_image_label: 
                self.luna_image_label = ctk.CTkLabel(self.luna_image_container, text=self.dino_icon_text, font=('Arial', 100), text_color=self.luna_icon_text_color, fg_color=self.primary_pink)
                self.luna_image_label.pack(pady=20)
            self.luna_image_container.place(relx=0.5, rely=0.35, anchor="center")
            
        # 2. Tampilkan tombol Start
        self.start_button_container.place(relx=0.5, rely=0.65, anchor="center", relwidth=0.5) 
        
        self.current_page = 0 
        self.update_footer_colors()

    def show_polos_page(self, event=None):
        """Halaman 2: Halaman Polos/Placeholder"""
        
        self.clear_content() 
        
        ctk.CTkLabel(self.chat_area_scroll_frame, 
                 text="Halaman Polos", 
                 font=('Arial', 24, 'bold'), 
                 text_color='gray', 
                 fg_color=self.primary_pink).pack(pady=100)
                 
        self.current_page = 2
        self.update_footer_colors()

    def show_chat(self, event=None):
        """Halaman 1: Chatbot Interface"""
        
        self.clear_content() 
            
        self.current_page = 1
        self.update_footer_colors()

        chat_text = (
            "Hi! Welcome to Period Care Assistant 🌸\n"
            "I'm here to help you understand your body and support you through your\n"
            "menstrual cycle. To get started, choose the category that fits your needs."
        )
        
        self._create_chat_bubble(self.chat_area_frame, chat_text, is_bot=True)
        
        self.update() 
        self.show_categories()
        
    # ----------------------------------------------------------------------
    # --- CHATBOT LOGIC ---
    # ----------------------------------------------------------------------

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

    # ----------------------------------------------------------------------
    # --- SELF-CARE LOGIC ---
    # ----------------------------------------------------------------------

    def show_selfcare_page(self, event=None):
        """Halaman 3: Self-Care Interface (Yoga Pose)"""
        
        self.clear_content() 
            
        self.current_page = 3 
        self.update_footer_colors()
        
        self.setup_selfcare_ui()
        
    def setup_selfcare_ui(self):
        """Menyiapkan semua widget di halaman Yoga Pose."""
        
        # Atur grid kolom khusus untuk layout 2 kolom Self-Care
        self.chat_area_scroll_frame.grid_columnconfigure(0, weight=1)
        self.chat_area_scroll_frame.grid_columnconfigure(1, weight=3) 

        # --- Title ---
        title_label = ctk.CTkLabel(self.chat_area_scroll_frame, 
                                   text="🧘‍♀️ Self-Care Saat Haid: Yoga Pose", 
                                   font=('Segoe UI', 18, 'bold'), text_color=self.dark_pink,
                                   fg_color=self.primary_pink)
        title_label.grid(row=0, column=0, columnspan=2, pady=10, sticky="n")

        # --- Frame Kiri (Daftar Pose) ---
        pose_list_container = ctk.CTkFrame(self.chat_area_scroll_frame, fg_color=self.primary_pink)
        pose_list_container.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        pose_list_container.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(pose_list_container, text="Pilih Pose:", 
                     font=('Segoe UI', 14, 'bold'), text_color=self.dark_pink).grid(row=0, column=0, pady=5, padx=5, sticky="w")
        
        self.sc_pose_list_frame = ctk.CTkScrollableFrame(pose_list_container, fg_color="#fff8fb", width=250)
        self.sc_pose_list_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
        self.sc_pose_list_frame.grid_columnconfigure(0, weight=1)

        # --- Frame Kanan (Detail Pose) ---
        self.sc_detail_frame = ctk.CTkFrame(self.chat_area_scroll_frame, fg_color="#fff8fb", corner_radius=10)
        self.sc_detail_frame.grid(row=1, column=1, sticky="nsew", padx=(0, 10), pady=10)
        self.sc_detail_frame.grid_columnconfigure(0, weight=1)
        self.sc_detail_frame.grid_rowconfigure(5, weight=1) 

        # Canvas untuk gambar (harus Tkinter Canvas di dalam CTkFrame)
        self.sc_image_canvas = tk.Canvas(self.sc_detail_frame, width=300, height=300, bg='#fff8fb', highlightbackground=self.secondary_pink, highlightthickness=2)
        self.sc_image_canvas.grid(row=2, column=0, pady=15)
        
        self.sc_pose_name_label = ctk.CTkLabel(self.sc_detail_frame, text="Pilih pose dari daftar di kiri", 
                                            font=('Segoe UI', 16, 'bold'), text_color=self.secondary_pink, wraplength=480)
        self.sc_pose_name_label.grid(row=1, column=0, pady=10)

        self.sc_benefits_label = ctk.CTkLabel(self.sc_detail_frame, text="Manfaat:", 
                                           font=('Segoe UI', 12, 'italic'), text_color=self.dark_pink, 
                                           wraplength=480, justify=tk.LEFT)
        self.sc_benefits_label.grid(row=3, column=0, pady=5, sticky="w", padx=15)

        self.sc_instructions_label = ctk.CTkLabel(self.sc_detail_frame, text="Cara Melakukan:", 
                                               font=('Segoe UI', 12), text_color='#333', 
                                               wraplength=480, justify=tk.LEFT)
        self.sc_instructions_label.grid(row=4, column=0, pady=5, sticky="w", padx=15)

        ctk.CTkLabel(self.sc_detail_frame, text="**Penting:** Selalu dengarkan tubuh Anda. Jika rasa sakit bertambah, segera hentikan gerakan.",
                     font=('Segoe UI', 9, 'italic'), text_color='#c2185b', fg_color="#fff8fb", wraplength=480).grid(row=5, column=0, pady=15, sticky="s")
        
        self.create_pose_buttons_sc()
        self.display_pose_details(0) # Tampilkan pose pertama saat dimuat

    def create_pose_buttons_sc(self):
        """Membuat tombol-tombol di CTkScrollableFrame (SelfCare)."""
        for index, pose in enumerate(yoga_poses_data):
            button = ctk.CTkButton(self.sc_pose_list_frame, 
                                   text=pose["name"],
                                   command=partial(self.display_pose_details, index),
                                   font=('Segoe UI', 12), 
                                   fg_color=self.secondary_pink, 
                                   text_color='white',
                                   hover_color=self.dark_pink,
                                   corner_radius=8,
                                   anchor="w")
            button.grid(row=index, column=0, padx=5, pady=5, sticky="ew")

    def display_pose_details(self, index):
        """Menampilkan detail pose yang dipilih (SelfCare)."""
        pose = yoga_poses_data[index]

        self.sc_pose_name_label.configure(text=pose["name"])
        
        try:
            # Gunakan path langsung (sesuai permintaan)
            img = Image.open(pose["image_path"]) 
            img = img.resize((300, 300), Image.LANCZOS) 
            
            # PENTING: Simpan referensi ke Canvas (self.sc_image_canvas)
            self.sc_image_canvas.image = ImageTk.PhotoImage(img)
            self.sc_tk_image_ref = self.sc_image_canvas.image
            
            self.sc_image_canvas.delete("all") 
            self.sc_image_canvas.config(width=self.sc_tk_image_ref.width(), height=self.sc_tk_image_ref.height())
            self.sc_image_canvas.create_image(0, 0, anchor=tk.NW, image=self.sc_tk_image_ref)
            
        except FileNotFoundError:
            messagebox.showerror("Error Gambar", f"Gambar tidak ditemukan di path: {pose['image_path']}")
            self.sc_image_canvas.delete("all") 
            self.sc_image_canvas.config(width=300, height=300) 
            self.sc_tk_image_ref = None
        except Exception as e:
            messagebox.showerror("Error Gambar", f"Gagal memuat gambar: {e}")
            self.sc_image_canvas.delete("all")
            self.sc_image_canvas.config(width=300, height=300)
            self.sc_tk_image_ref = None

        self.sc_benefits_label.configure(text=f"Manfaat:\n{pose['benefits']}")
        instructions_text = "Cara Melakukan:\n" + "\n".join([f"• {instr}" for i, instr in enumerate(pose["instructions"])])
        self.sc_instructions_label.configure(text=instructions_text)
        
        for widget in self.sc_pose_list_frame.winfo_children():
            if isinstance(widget, ctk.CTkButton):
                if widget.cget("text") == pose["name"]:
                    widget.configure(fg_color=self.dark_pink)
                else:
                    widget.configure(fg_color=self.secondary_pink)


if __name__ == "__main__":
    app = LunaAppDesktop(tk.Tk()) 
    app.mainloop()