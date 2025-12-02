import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk 
from functools import partial
import os

# --- Konfigurasi CTK ---
ctk.set_appearance_mode("Light")
ctk.set_default_color_theme("green") 

# --- Data Pose Yoga (TIDAK BERUBAH) ---
yoga_poses_data = [
    {
        "name": "Butterfly Pose (Baddha Konasana)",
        "image_path": "assets/butterfly_pose.jpeg", 
        "benefits": "Membantu melancarkan sirkulasi darah di daerah panggul | Memperbaiki ketidakteraturan siklus menstruasi.",
        "instructions": [
            "Duduk dengan tubuh tegak lurus ke atas.",
            "Perlahan satukan telapak kaki berlawanan, dan tarik tumit ke selangkangan.",
            "Tekan kedua lutut secara perlahan dengan pernapasan konstan dan tahan selama 30-60 detik.",
            "Kemudian tarik napas, perlahan angkat lutut, pegang bagian depan betis dengan kedua tangan, rilekskan punggung, dan ulangi latihan."
        ]
    },
    {
        "name": "Cat Pose (Marjaryasana)",
        "image_path": "assets/cat_pose.jpeg", 
        "benefits": "Memperkuat kembalinya darah ke rongga perut | Melancarkan keluarnya darah haid | Meredakan nyeri haid dan ketidaknyamanan, serta meredakan sakit pinggang.",
        "instructions": [
            "Ambil posisi merangkak dengan paha tegak lurus dengan betis dan dada.",
            "Tahan telapak tangan di atas lantai, lengan tegak lurus dengan tanah, selebar bahu, dan ujung jari mengarah ke depan.",
            "Jaga pinggang agar tetap lurus, betis dan punggung kaki menyentuh lantai.",
            "Saat menarik napas, perlahan angkat pinggul, tekuk pinggang sedikit ke bawah, lihat ke depan, turunkan bahu, dan jaga tulang belakang, leher, serta tulang belakang dalam garis lurus."
        ]
    },
    {
        "name": "Reclining Bound Angle Pose (Supta Baddha Konasana)",
        "image_path": "assets/reclining_bound_angle_pose.jpeg", 
        "benefits": "Mengatur tekanan darah | Meredakan nyeri punggung bawah | Meredakan nyeri haid.",
        "instructions": [
            "Berbaring telentang, letakkan salah satu ujung bantal di pantat dan letakkan selimut di ujung atas kepala (sebagai penyangga).",
            "Satukan kaki (seperti Butterfly Pose), tumit diselipkan ke selangkangan, paha mengarah ke samping luar.",
            "Rentangkan kedua tangan ke samping dengan siku di lantai, telapak tangan mengarah ke atas.",
            "Pada awal latihan, tetap dalam pose ini selama 1 menit. Dengan latihan terus menerus, waktu dapat diperpanjang menjadi 5-10 menit."
        ]
    },
    {
        "name": "Pillow Baby Pose (Modifikasi Balasana)",
        "image_path": "assets/pillow_baby_pose.jpeg", 
        "benefits": "Meregangkan otot-otot punggung bawah | Mengendurkan seluruh tubuh | Mengurangi stres mental.",
        "instructions": [
            "Ambil posisi berlutut, letakkan bantal di antara kedua kaki, dengan dua kaki saling bersentuhan.",
            "Baringkan kepala dan tubuh di atas bantal. Dahi atau pipi berada di atas bantal, dan leher sejajar dengan tulang belakang.",
            "Letakkan tangan di atas lantai atau di sisi tubuh.",
            "Bekerja sama dengan pernapasan perut, pertahankan pose ini untuk waktu yang tak terbatas. Ingat untuk beralih ke sisi lain untuk mempertahankan peregangan yang merata di kedua sisi leher."
        ]
    }
]

class SelfCareApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("🧘‍♀️ Self-Care Saat Haid: Yoga Pose")
        self.geometry("1000x750") # Ukuran disesuaikan untuk layout CTK
        
        # Grid konfigurasi untuk Main Frame
        self.grid_rowconfigure(1, weight=1) # Konten utama
        self.grid_columnconfigure((0, 1), weight=1) # Dua kolom: Daftar Pose dan Detail Pose

        # --- Warna CTK (Mirip Desain Pink Anda) ---
        self.BG_PINK = '#fce4ec'
        self.PRIMARY_TEXT = '#880e4f'
        self.ACCENT_PINK = '#ad1457'
        self.LIGHT_BG = '#fff8fb'
        
        # Set warna background jendela utama
        self.configure(fg_color=self.BG_PINK)

        # Variabel untuk menyimpan objek gambar CTK yang sedang ditampilkan
        self.current_ctk_image = None
        # Variabel untuk menyimpan objek gambar Tkinter (Canvas memerlukan ini)
        self.tk_image_ref = None 

        # --- Title ---
        self.title_label = ctk.CTkLabel(self, text="Self-Care Saat Haid: Yoga Pose untuk Kenyamanan", 
                                        font=('Segoe UI', 18, 'bold'), text_color=self.PRIMARY_TEXT,
                                        fg_color=self.BG_PINK)
        self.title_label.grid(row=0, column=0, columnspan=2, pady=10)

        # --- Frame Kiri (Daftar Pose - Scrollable) ---
        self.pose_list_container = ctk.CTkFrame(self, fg_color=self.BG_PINK)
        self.pose_list_container.grid(row=1, column=0, sticky="nsew", padx=15, pady=(0, 15))
        self.pose_list_container.grid_rowconfigure(1, weight=1)

        self.pose_list_label = ctk.CTkLabel(self.pose_list_container, text="Pilih Pose:", 
                                            font=('Segoe UI', 14, 'bold'), text_color=self.PRIMARY_TEXT)
        self.pose_list_label.grid(row=0, column=0, pady=5, padx=5, sticky="w")
        
        # Menggunakan CTkScrollableFrame sebagai pengganti Listbox
        self.pose_list_frame = ctk.CTkScrollableFrame(self.pose_list_container, 
                                                      fg_color=self.LIGHT_BG, width=250)
        self.pose_list_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
        self.pose_list_frame.grid_columnconfigure(0, weight=1)


        # --- Frame Kanan (Detail Pose) ---
        self.detail_frame = ctk.CTkFrame(self, fg_color=self.LIGHT_BG, corner_radius=10)
        self.detail_frame.grid(row=1, column=1, sticky="nsew", padx=(0, 15), pady=(0, 15))
        self.detail_frame.grid_columnconfigure(0, weight=1)

        # Menggunakan Canvas Tkinter di dalam CTkFrame untuk menampilkan gambar (Pillow & PhotoImage bekerja lebih baik di Canvas)
        self.image_canvas = tk.Canvas(self.detail_frame, width=300, height=300, bg='#fff8fb', highlightbackground=self.BG_PINK, highlightthickness=2)
        self.image_canvas.grid(row=2, column=0, pady=15)
        
        # Label Detail
        self.pose_name_label = ctk.CTkLabel(self.detail_frame, text="Pilih pose dari daftar di kiri", 
                                            font=('Segoe UI', 16, 'bold'), text_color=self.ACCENT_PINK, wraplength=480)
        self.pose_name_label.grid(row=1, column=0, pady=10)

        self.benefits_label = ctk.CTkLabel(self.detail_frame, text="Manfaat:", 
                                           font=('Segoe UI', 12, 'italic'), text_color=self.PRIMARY_TEXT, 
                                           wraplength=680, justify=tk.LEFT)
        self.benefits_label.grid(row=3, column=0, pady=5, sticky="w", padx=15)

        self.instructions_label = ctk.CTkLabel(self.detail_frame, text="Cara Melakukan:", 
                                               font=('Segoe UI', 12), text_color='#333', 
                                               wraplength=680, justify=tk.LEFT)
        self.instructions_label.grid(row=4, column=0, pady=5, sticky="w", padx=15)

        # --- Footer ---
        self.footer_label = ctk.CTkLabel(self, text="**Penting:** Selalu dengarkan tubuh Anda. Jika rasa sakit bertambah, segera hentikan gerakan.",
                                         font=('Segoe UI', 9, 'italic'), text_color='#c2185b', fg_color=self.BG_PINK, wraplength=850)
        self.footer_label.grid(row=2, column=0, columnspan=2, pady=15)
        
        # Inisialisasi daftar pose
        self.create_pose_buttons()

    def create_pose_buttons(self):
        """Membuat tombol-tombol di CTkScrollableFrame (menggantikan Listbox)."""
        for index, pose in enumerate(yoga_poses_data):
            button = ctk.CTkButton(self.pose_list_frame, 
                                   text=pose["name"],
                                   command=partial(self.display_pose_details, index),
                                   font=('Segoe UI', 12), 
                                   fg_color=self.ACCENT_PINK, 
                                   text_color='white',
                                   hover_color=self.PRIMARY_TEXT,
                                   corner_radius=8,
                                   anchor="w")
            button.grid(row=index, column=0, padx=5, pady=5, sticky="ew")

    def display_pose_details(self, index):
        """Menampilkan detail pose yang dipilih."""
        pose = yoga_poses_data[index]

        self.pose_name_label.configure(text=pose["name"])
        
        # Muat dan tampilkan gambar
        try:
            # Menggunakan PIL untuk membuka gambar
            img = Image.open(pose["image_path"])
            
            # RESIZE GAMBAR KE UKURAN STANDAR (300x300)
            img = img.resize((300, 300), Image.LANCZOS) 
            
            # Simpan objek PhotoImage/ImageTk (Tkinter) karena Canvas memerlukannya
            self.tk_image_ref = ImageTk.PhotoImage(img) 
            
            # Hapus konten lama di canvas
            self.image_canvas.delete("all") 
            
            # SESUAIKAN UKURAN CANVAS
            self.image_canvas.config(width=self.tk_image_ref.width(), height=self.tk_image_ref.height())
            
            # Masukkan gambar baru ke canvas
            self.image_canvas.create_image(0, 0, anchor=tk.NW, image=self.tk_image_ref)
            
        except FileNotFoundError:
            messagebox.showerror("Error Gambar", f"Gambar tidak ditemukan di path: {pose['image_path']}")
            self.image_canvas.delete("all") 
            self.image_canvas.config(width=300, height=300) 
            self.tk_image_ref = None
        except Exception as e:
            messagebox.showerror("Error Gambar", f"Gagal memuat gambar: {e}")
            self.image_canvas.delete("all")
            self.image_canvas.config(width=300, height=300)
            self.tk_image_ref = None


        # Format instruksi
        self.benefits_label.configure(text=f"Manfaat:\n{pose['benefits']}")
        
        instructions_text = "Cara Melakukan:\n" + "\n".join([f"• {instr}" for i, instr in enumerate(pose["instructions"])])
        self.instructions_label.configure(text=instructions_text)
        
        # Pindah ke pose pertama setelah inisialisasi
        if self.pose_name_label.cget("text") == "Pilih pose dari daftar di kiri":
             self.display_pose_details(0)

if __name__ == "__main__":
    # Menggunakan ctk.CTk() sebagai root
    app = SelfCareApp()
    app.mainloop()