import flet as ft

def main(page: ft.Page):
    page.title = "Bot Luna Chat"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.SPACE_BETWEEN
    # Warna latar belakang yang lembut
    page.bgcolor = ft.colors.PINK_50 

    # --- State Management ---
    is_message_shown = ft.Ref[bool]()
    is_message_shown.current = False

    # --- Konstanta Gaya ---
    main_color = ft.colors.PINK_900
    secondary_color = ft.colors.PINK_700
    bg_header_nav = ft.colors.PINK_100

    # --- Component: Header (Bot Info) ---
    header = ft.Container(
        content=ft.Row(
            alignment=ft.MainAxisAlignment.START,
            controls=[
                ft.IconButton(ft.icons.ARROW_BACK, icon_color=main_color),
                # Avatar Bot (menggunakan placeholder Icon)
                ft.Container(
                    content=ft.Icon(ft.icons.ANDROID, color=ft.colors.GREEN_500, size=30),
                    width=40,
                    height=40,
                    border_radius=20,
                    bgcolor=ft.colors.PINK_200,
                    padding=5
                ),
                ft.Column(
                    spacing=0,
                    controls=[
                        ft.Text("Bot Luna", weight=ft.FontWeight.BOLD, color=main_color),
                        ft.Text("Online", size=12, color=secondary_color),
                    ],
                ),
            ],
        ),
        padding=10,
        bgcolor=bg_header_nav,
    )
    
    # --- Component: Welcome Message Bubble ---
    welcome_message_text = (
        "Hi! Welcome to Period Care Assistant 🌸\n"
        "I'm here to help you understand your body and support you through your menstrual cycle. "
        "To get started, choose the category that fits your needs."
    )
    
    # Flet tidak memiliki properti 'tail' speech bubble bawaan, 
    # jadi kita buat kotak pesan yang diborder
    message_bubble = ft.Container(
        content=ft.Text(welcome_message_text, color=ft.colors.BLACK, selectable=False),
        padding=15,
        margin=ft.margin.only(top=10, left=10),
        bgcolor=bg_header_nav,
        border_radius=20,
        border=ft.border.all(1.5, secondary_color),
        width=page.width * 0.85, # Lebar responsif
    )
    
    # --- Handler Tombol Start ---
    def handle_start_press(e):
        if not is_message_shown.current:
            # 1. Tampilkan pesan
            content_column.controls.clear()
            content_column.controls.append(message_bubble)
            
            # 2. Sembunyikan tombol Start
            start_container.visible = False
            
            # 3. Update state
            is_message_shown.current = True
            
            page.update()

    # --- Component: Start Button ---
    start_button = ft.OutlinedButton(
        content=ft.Text("Start", size=20, weight=ft.FontWeight.BOLD),
        on_click=handle_start_press,
        style=ft.ButtonStyle(
            color={ft.MaterialState.DEFAULT: secondary_color},
            # Border style untuk warna pink
            side={ft.MaterialState.DEFAULT: ft.BorderSide(2, secondary_color)}, 
            shape=ft.ContinuousRectangleBorder(radius=30),
        ),
        width=page.width * 0.9,
        height=50,
    )
    
    start_container = ft.Container(
        content=start_button,
        padding=ft.padding.only(bottom=20)
    )

    # --- Component: Bottom Navigation ---
    nav_bar = ft.Container(
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            controls=[
                ft.IconButton(ft.icons.HOME_OUTLINED, icon_color=main_color),
                ft.IconButton(ft.icons.CALENDAR_MONTH_OUTLINED, icon_color=main_color),
                ft.IconButton(ft.icons.FAVORITE_BORDER, icon_color=main_color),
                ft.IconButton(ft.icons.CHAT_BUBBLE_OUTLINED, icon_color=main_color),
            ]
        ),
        bgcolor=ft.colors.WHITE,
        border=ft.border.only(top=ft.BorderSide(1, bg_header_nav)),
        padding=ft.padding.symmetric(vertical=5)
    )
    
    # Kolom Konten Utama (tempat pesan muncul)
    content_column = ft.Column(
        controls=[],
        expand=True,
        horizontal_alignment=ft.CrossAxisAlignment.START
    )

    # Menambahkan komponen ke halaman
    page.add(
        header,
        content_column,
        start_container,
        nav_bar,
    )
    
    page.update()
    
# Menjalankan aplikasi
if __name__ == "__main__":
    # Menjalankan sebagai aplikasi desktop
    ft.app(target=main) 
    
    # Jika ingin dijalankan di browser (web app):
    # ft.app(target=main, view=ft.AppView.WEB_BROWSER)