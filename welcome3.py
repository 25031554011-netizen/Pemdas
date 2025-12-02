import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk 
from functools import partial
import os
import random # Diperlukan untuk quotes

# --- Konfigurasi Awal ---
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green") 

# Path Dasar
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class DashboardApp(ctk.CTk):
    # --- Quotes untuk Setiap Mood ---
    MOOD_QUOTES = {
        "Angry": ["Ambil napas dalam-dalam. Kemarahanmu valid, tapi jangan biarkan ia mengendalikan harimu. Kamu lebih kuat dari emosimu."],
        "Sad": ["Jangan sedih ya, kamu sudah keren banget hari ini! Istirahatlah sejenak, besok kita mulai lagi."],
        "Happy": ["Senyummu menular! Mari jaga energi positif ini sepanjang hari. Bagus sekali, kamu luar biasa!"],
        "Worried": ["Kekhawatiran adalah bayangan, bukan kenyataan. Fokus pada apa yang bisa kamu kendalikan. Kamu pasti bisa melalui ini."],
        "Bored": ["Waktunya bergerak! Coba pose yoga baru atau minum air. Sedikit perubahan bisa menyalakan semangatmu lagi."]
    }
    
    def __init__(self):
        super().__init__()
        self.title("Home Dashboard")
        self.geometry("850x650")
        
        # --- Grid Konfigurasi Utama (Header - Content - Footer) ---
        self.grid_rowconfigure(0, weight=0) # Header
        self.grid_rowconfigure(1, weight=1) # Content
        self.grid_rowconfigure(2, weight=0) # Footer
        self.grid_columnconfigure(0, weight=1)

        # --- Warna-warna CTK dari Desain Anda ---
        self.BG_PINK = '#fce4ec'
        self.PRIMARY_PINK = '#880e4f'
        self.SECONDARY_PINK = '#D81B60'
        
        self.configure(fg_color=self.BG_PINK)
        
        # --- State Aplikasi ---
        self.username = "Poppy more"
        self.cycle_day = 1
        self.cycle_length = 23
        self.water_glasses = [False] * 8 
        self.DINO_TEXT = "🦖"
        self.star_icon_text = "⭐"
        
        # --- Mood Tracker State dan Refs ---
        self.mood_buttons = {} # Digunakan untuk menyimpan referensi tombol Mood
        self.total_water_label = None # Label untuk menampilkan total air (Opsional)
        
        # --- Image Storage ---
        self.dino_icon = None
        self.load_icons()

        # --- SETUP COMPONENTS ---
        self.setup_header()
        self.setup_content()
        self.setup_footer()

    def load_icons(self):
        # Memuat ikon Dino (Diasumsikan path Anda benar untuk 'luna_icon.png')
        try:
             dino_path = os.path.join(BASE_DIR, "assets", "luna_icon.png")
             pil_dino = Image.open(dino_path).resize((60, 60), Image.LANCZOS)
             self.dino_icon = ctk.CTkImage(light_image=pil_dino, size=(60, 60))
        except Exception:
             self.dino_icon = None

    # ------------------------------------------------------------------
    # --- HEADER & CONTENT SETUP (Dipotong) ---
    # ------------------------------------------------------------------
    def setup_header(self):
        header_frame = ctk.CTkFrame(self, fg_color=self.BG_PINK, height=50, corner_radius=0)
        header_frame.grid(row=0, column=0, sticky="ew", padx=20, pady=10)
        header_frame.grid_columnconfigure(1, weight=1)

        ctk.CTkButton(header_frame, text="☰", font=('Arial', 24), text_color=self.PRIMARY_PINK, 
                      fg_color="transparent", hover_color=self.BG_PINK, width=40,
                      command=lambda: messagebox.showinfo("Menu", "Menu Samping dibuka!")
                      ).grid(row=0, column=0, sticky="w")
        
        ctk.CTkButton(header_frame, text="🔔", font=('Arial', 24), text_color=self.PRIMARY_PINK, 
                      fg_color="transparent", hover_color=self.BG_PINK, width=40,
                      command=lambda: messagebox.showinfo("Notifikasi", "Notifikasi dibuka!")
                      ).grid(row=0, column=2, sticky="e")

    def setup_content(self):
        content_frame = ctk.CTkFrame(self, fg_color=self.BG_PINK)
        content_frame.grid(row=1, column=0, sticky="nsew", padx=20, pady=10)
        content_frame.grid_columnconfigure((0, 1), weight=1)

        # --- KOLOM KIRI (Cycle Info & Mood) ---
        left_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
        left_frame.grid(row=0, column=0, sticky="nwe", padx=10, pady=5)
        left_frame.grid_columnconfigure(0, weight=1)
        
        ctk.CTkLabel(left_frame, text=f"Hi, {self.username}", font=('Arial', 18, 'bold'), text_color=self.SECONDARY_PINK
                     ).grid(row=0, column=0, sticky="w", pady=(0, 10))

        cycle_box = ctk.CTkFrame(left_frame, fg_color="white", corner_radius=15, border_color=self.SECONDARY_PINK, border_width=2)
        cycle_box.grid(row=1, column=0, sticky="ew", pady=10)
        cycle_box.grid_columnconfigure((0, 1), weight=1)

        cycle_text_frame = ctk.CTkFrame(cycle_box, fg_color="transparent")
        cycle_text_frame.grid(row=0, column=0, sticky="nsw", padx=15, pady=15)
        
        ctk.CTkLabel(cycle_text_frame, text="Period:", font=('Arial', 18, 'bold'), text_color=self.PRIMARY_PINK
                     ).pack(anchor="w")
        ctk.CTkLabel(cycle_text_frame, text=f"Day {self.cycle_day}", font=('Arial', 32, 'bold'), text_color=self.SECONDARY_PINK
                                             ).pack(anchor="w")
        ctk.CTkLabel(cycle_text_frame, text=f"Cycle lasted {self.cycle_length} days", font=('Arial', 12), text_color='gray'
                     ).pack(anchor="w")

        ctk.CTkButton(cycle_box, text="Edit period test", fg_color=self.SECONDARY_PINK, hover_color=self.PRIMARY_PINK, 
                      command=lambda: messagebox.showinfo("Edit", "Edit Siklus dibuka!")
                      ).grid(row=1, column=0, columnspan=2, padx=15, pady=(0, 15), sticky="ew")

        if self.dino_icon:
            ctk.CTkLabel(cycle_box, image=self.dino_icon, text=""
                         ).grid(row=0, column=1, sticky="se", padx=15, pady=15)
        else:
            ctk.CTkLabel(cycle_box, text=self.DINO_TEXT, font=('Arial', 40), fg_color="transparent"
                         ).grid(row=0, column=1, sticky="se", padx=15, pady=15)


        ctk.CTkLabel(left_frame, text="How are you feeling today?", font=('Arial', 18, 'bold'), text_color=self.PRIMARY_PINK
                     ).grid(row=2, column=0, sticky="w", pady=(20, 5))
        ctk.CTkLabel(left_frame, text="!! Select one", font=('Arial', 12), text_color='red'
                     ).grid(row=3, column=0, sticky="w")
        
        self.setup_mood_tracker(left_frame)

        # --- KOLOM KANAN (Water Tracker) ---
        right_frame = ctk.CTkFrame(content_frame, fg_color="white", corner_radius=15, border_color=self.SECONDARY_PINK, border_width=2)
        right_frame.grid(row=0, column=1, sticky="nwes", padx=10, pady=5, rowspan=2)
        right_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)

        ctk.CTkLabel(right_frame, text="Drink your water!", font=('Arial', 20, 'bold'), text_color=self.SECONDARY_PINK
                     ).grid(row=0, column=0, columnspan=4, pady=15)
        
        # Label Total Air (Opsional: Row 9 akan digunakan)
        self.total_water_label = ctk.CTkLabel(right_frame, text=f"Total: {self.water_glasses.count(True)} / 8 gelas", 
                                              font=('Arial', 12, 'bold'), text_color=self.SECONDARY_PINK)
        self.total_water_label.grid(row=8, column=0, columnspan=4, pady=(10, 5))


        self.setup_water_tracker(right_frame)
        
        ctk.CTkLabel(right_frame, text="*Berikan bintang setiap kali kamu telah minum segelas air", font=('Arial', 8, 'italic'), text_color='gray'
                     ).grid(row=10, column=0, columnspan=4, pady=(10, 5)) # Row 10 setelah row 8 dan water tracker

    # ------------------------------------------------------------------
    # --- FUNGSI MOOD TRACKER (Diperbaiki) ---
    # ------------------------------------------------------------------
    def setup_mood_tracker(self, parent):
        moods = [("Angry", "😡"), ("Sad", "😢"), ("Happy", "😊"), ("Worried", "😟"), ("Bored", "🥱")]
        mood_frame = ctk.CTkFrame(parent, fg_color="transparent")
        mood_frame.grid(row=4, column=0, sticky="ew", pady=10)
        
        for i, (name, icon) in enumerate(moods):
            mood_frame.grid_columnconfigure(i, weight=1)
            
            btn_frame = ctk.CTkFrame(mood_frame, fg_color="transparent")
            btn_frame.grid(row=0, column=i, padx=5)
            
            # Tombol Ikon Emosi
            button = ctk.CTkButton(btn_frame, text=icon, font=('Arial', 36), text_color='black', 
                                    fg_color='white', hover_color='#F0F0F0', width=50, height=50, corner_radius=25,
                                    border_width=0, # Mulai tanpa border
                                    command=partial(self.select_mood, name, name) # Pass Mood Name sebagai Key
                                   )
            button.pack()
            
            # Nama Emosi
            ctk.CTkLabel(btn_frame, text=name, font=('Arial', 10), text_color=self.PRIMARY_PINK).pack()
            
            self.mood_buttons[name] = button # Simpan referensi ke tombolnya

    def select_mood(self, mood_name, button_key):
        # 1. Reset styling semua tombol mood
        for key, btn in self.mood_buttons.items():
            btn.configure(border_width=0)
            
        # 2. Sorot mood yang dipilih
        selected_button = self.mood_buttons[button_key]
        selected_button.configure(border_width=3, border_color=self.SECONDARY_PINK)
        
        # 3. Tampilkan Quotes
        quote = random.choice(self.MOOD_QUOTES.get(mood_name, ["Terima kasih telah berbagi!"]))
        messagebox.showinfo(f"Mood Terpilih: {mood_name}", quote)


    # ------------------------------------------------------------------
    # --- FUNGSI WATER TRACKER (Dipertahankan dan Disinkronkan) ---
    # ------------------------------------------------------------------
    def setup_water_tracker(self, parent):
        glass_size = 70
        
        for i in range(8):
            row = (i // 4) + 1 # Baris 1 atau 2 (dimulai dari grid row 1, karena row 0 adalah header)
            col = i % 4        # Kolom 0, 1, 2, 3
            
            glass_frame = ctk.CTkFrame(parent, fg_color="transparent", width=glass_size, height=glass_size)
            glass_frame.grid(row=row, column=col, padx=5, pady=5, sticky="n")
            glass_frame.grid_columnconfigure(0, weight=1)
            
            # Gelas Air (Placeholder Sederhana)
            ctk.CTkLabel(glass_frame, text="💧", font=('Arial', 40), text_color='#90D5FF', fg_color="transparent").grid(row=0, column=0)
            ctk.CTkLabel(glass_frame, text="250ml", font=('Arial', 10), text_color='gray').grid(row=1, column=0)
            
            # Tombol Bintang (Awalnya tersembunyi/di bawah)
            star_label = ctk.CTkLabel(glass_frame, text=self.star_icon_text, font=('Arial', 20), text_color='gold', fg_color="transparent")
            star_label.place(relx=0.5, rely=0.35, anchor="center") # Disesuaikan sedikit agar di tengah air
            
            if self.water_glasses[i]:
                star_label.lift()
            else:
                star_label.lower() 
            
            # Tombol Klik Transparan di atas gelas (diletakkan terakhir agar bisa diklik)
            ctk.CTkButton(glass_frame, text="", fg_color='transparent', hover_color='#00000010', width=glass_size, height=glass_size,
                          command=partial(self.toggle_water_star, i, star_label)
                          ).place(relx=0.5, rely=0.5, anchor="center")

    def toggle_water_star(self, index, star_label):
        # 1. Mengubah state
        if not self.water_glasses[index]:
            star_label.lift() 
            self.water_glasses[index] = True
        else:
            star_label.lower() 
            self.water_glasses[index] = False
        
        # 2. Sinkronkan dengan Label Total Air
        if self.total_water_label:
             self.total_water_label.configure(text=f"Total: {self.water_glasses.count(True)} / 8 gelas")
        
        # Opsi: Notifikasi pop-up dihapus agar tidak mengganggu, diganti update label.

    # ------------------------------------------------------------------
    # --- FOOTER SETUP ---
    # ------------------------------------------------------------------
    def setup_footer(self):
        footer_frame = ctk.CTkFrame(self, fg_color="white", height=60, corner_radius=0)
        footer_frame.grid(row=2, column=0, sticky="ew")
        footer_frame.grid_columnconfigure((0, 1, 2, 3), weight=1)
        
        nav_items = [
            ("🏠", "Home", 1),       
            ("🗓️", "Calendar", 0), 
            ("♡", "Love", 0),       
            ("💬", "Chat", 0)           
        ]
        
        for i, (icon_char, name, is_active) in enumerate(nav_items):
            color = self.SECONDARY_PINK if is_active else 'gray'
            weight = 'bold' if is_active else 'normal'
            
            def create_command(name):
                return lambda: messagebox.showinfo("Navigasi", f"Menuju halaman {name}!")
            
            nav_button = ctk.CTkButton(
                footer_frame, 
                text=icon_char, 
                font=('Arial', 30, weight), 
                text_color=color, 
                fg_color="transparent",
                hover_color=self.BG_PINK, 
                command=create_command(name),
                width=50
            ) 
            nav_button.grid(row=0, column=i, sticky="nsew", padx=5, pady=5)


if __name__ == "__main__":
    app = DashboardApp()
    app.mainloop()