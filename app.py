import flet as ft

def main(page: ft.Page):
    page.padding=0
    layout = ft.Container(
        image_src='https://images3.alphacoders.com/133/1332803.png',
        image_fit = ft.ImageFit.COVER,
        expand=True,
        content=ft.Container(
            padding=ft.padding.symmetric(vertical=50, horizontal=80),
            border_radius=ft.border_radius.all(20),
            bgcolor=ft.colors.with_opacity(0.1, ft.colors.WHITE),
            border=ft.Border(
                top = ft.BorderSide(width=2, color= ft.colors.WHITE30),
                right = ft.BorderSide(width=2, color= ft.colors.WHITE30),
            ),
            blur = ft.Blur(sigma_x=8, sigma_y=8),
            content=ft.Text(
                value='Efeito Vidro',
                size=30,
                color=ft.colors.WHITE,
            ),
            alignment=ft.alignment.center,
        ),
    )

    page.add(layout)

if __name__ == '__main__':
    ft.app(target=main,)