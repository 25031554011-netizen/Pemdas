import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk 
from functools import partial
import os

# --- Konfigurasi Awal ---
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green") 

# Path Dasar
try:
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
except NameError:
    BASE_DIR = os.getcwd()

class DashboardApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Home Dashboard")
        self.geometry("850x650")
        
        self.grid_rowconfigure(0, weight=0) 
        self.grid_rowconfigure(1, weight=1) 
        self.grid_rowconfigure(2, weight=0) 
        self.grid_columnconfigure(0, weight=1)

        self.BG_PINK = '#fce4ec'
        self.PRIMARY_PINK = '#880e4f'
        self.SECONDARY_PINK = '#D81B60'
        
        self.configure(fg_color=self.BG_PINK)
        
        self.username = "Poppy more"
        self.cycle_day = 1
        self.cycle_length = 23
        self.water_glasses = [False] * 8 
        self.DINO_TEXT = "🦖"
        self.mood_buttons = {} 
        self.total_water_label = None 
        
        self.dino_icon = None
        self.glass_icon = None 
        self.star_icon_text = "⭐" 
        self.load_icons()

        self.setup_header()
        self.setup_content()
        self.setup_footer()

    def load_icons(self):
        # Memuat ikon Dino
        try:
             dino_path = os.path.join(BASE_DIR, "assets", "luna_icon.png")
             if not os.path.exists(dino_path): raise FileNotFoundError
             pil_dino = Image.open(dino_path).resize((60, 60), Image.LANCZOS)
             self.dino_icon = ctk.CTkImage(light_image=pil_dino, size=(60, 60))
        except Exception:
             self.dino_icon = None
             
        # MEMUAT IKON GELAS KUSTOM (gelas_icon.png)
        try:
             # Catatan: File ini harus transparan di bagian putih tengah dan harus PNG.
             glass_path = os.path.join(BASE_DIR, "assets", "gelas_icon.png") 
             if not os.path.exists(glass_path): raise FileNotFoundError
             
             pil_glass = Image.open(glass_path).resize((80, 80), Image.LANCZOS) 
             self.glass_icon = ctk.CTkImage(light_image=pil_glass, size=(80, 80))
        except Exception as e:
             self.glass_icon = None
             print(f"ERROR PATH GAGAL: File gelas_icon.png tidak ditemukan. Detail: {e}")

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
        
        self.total_water_label = ctk.CTkLabel(right_frame, text=f"Total: {self.water_glasses.count(True)} / 8 gelas", 
                                              font=('Arial', 12, 'bold'), text_color=self.SECONDARY_PINK)
        self.total_water_label.grid(row=3, column=0, columnspan=4, pady=(10, 5))

        self.setup_water_tracker(right_frame)
        
        ctk.CTkLabel(right_frame, text="*Berikan bintang setiap kali kamu telah minum segelas air", font=('Arial', 8, 'italic'), text_color='gray'
                     ).grid(row=4, column=0, columnspan=4, pady=(10, 5))

    # --- FUNGSI MOOD TRACKER ---
    def setup_mood_tracker(self, parent):
        moods = [("Angry", "😡"), ("Sad", "😢"), ("Happy", "😊"), ("Worried", "😟"), ("Bored", "🥱")]
        mood_frame = ctk.CTkFrame(parent, fg_color="transparent")
        mood_frame.grid(row=4, column=0, sticky="ew", pady=10)
        
        for i, (name, icon) in enumerate(moods):
            mood_frame.grid_columnconfigure(i, weight=1)
            
            btn_container = ctk.CTkFrame(mood_frame, fg_color="transparent")
            btn_container.grid(row=0, column=i, padx=5)
            
            button = ctk.CTkButton(btn_container, text=icon, font=('Arial', 36), text_color='black', 
                                    fg_color='white', hover_color='#F0F0F0', width=50, height=50, corner_radius=25,
                                    border_width=0,
                                    command=partial(self.select_mood, name, name) 
                                   )
            button.pack()
            
            ctk.CTkLabel(btn_container, text=name, font=('Arial', 10), text_color=self.PRIMARY_PINK).pack()
            
            self.mood_buttons[name] = button 

    def select_mood(self, mood_name, button_key):
        for btn in self.mood_buttons.values():
            btn.configure(border_width=0)
            
        selected_button = self.mood_buttons[button_key]
        selected_button.configure(border_width=3, border_color=self.SECONDARY_PINK)
        
        messagebox.showinfo("Mood Selected", f"Anda merasa: {mood_name}")
        
    
    # ------------------------------------------------------------------
    # --- FUNGSI WATER TRACKER (Perbaikan Hover Transparan) ---
    # ------------------------------------------------------------------
    def setup_water_tracker(self, parent):
        
        right_frame_bg = parent.cget("fg_color") 
        
        for i in range(8):
            row = (i // 4) + 1 
            col = i % 4
            
            glass_frame = ctk.CTkFrame(parent, fg_color="transparent", width=80, height=110) 
            glass_frame.grid(row=row, column=col, padx=5, pady=5, sticky="n")
            glass_frame.grid_columnconfigure(0, weight=1)
            
            # 1. Ikon Gelas Kustom (CTkImage)
            if self.glass_icon:
                glass_label = ctk.CTkLabel(glass_frame, image=self.glass_icon, text="", fg_color="transparent")
                glass_label.grid(row=0, column=0, pady=(5, 0))
            else:
                # Fallback akan muncul jika file tidak ditemukan
                glass_label = ctk.CTkLabel(glass_frame, text="[Gelas Gagal]", font=('Arial', 14), text_color=self.SECONDARY_PINK)
                glass_label.grid(row=0, column=0, pady=(5, 0))

            # 2. Label Volume
            ctk.CTkLabel(glass_frame, text="250ml", font=('Arial', 10), text_color='gray').grid(row=1, column=0) 
            
            # 3. Tombol Bintang (Overlay)
            star_label = ctk.CTkLabel(glass_frame, text=self.star_icon_text, font=('Arial', 25), text_color='gold', fg_color="transparent")
            star_label.place(relx=0.5, rely=0.15, anchor="center") 
            
            if self.water_glasses[i]:
                star_label.lift()
            else:
                star_label.lower() 
            
            # 4. Tombol Klik Transparan (Mengaktifkan bintang)
            # Hover color diset ke warna latar belakang frame kanan (putih)
            # Ini menghilangkan efek highlight pada CustomTkinter.
            ctk.CTkButton(glass_frame, 
                          text="", 
                          fg_color='transparent', 
                          hover_color=right_frame_bg, 
                          width=80, height=85,
                          command=partial(self.toggle_water_star, i, star_label)
                          ).place(relx=0.5, rely=0.4, anchor="center")

    def toggle_water_star(self, index, star_label):
        if not self.water_glasses[index]:
            star_label.lift() 
            self.water_glasses[index] = True
        else:
            star_label.lower() 
            self.water_glasses[index] = False
        
        if self.total_water_label:
             self.total_water_label.configure(text=f"Total: {self.water_glasses.count(True)} / 8 gelas")

    # --- FOOTER SETUP ---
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