import flet as ft
import flet_video as fv

def main(page: ft.Page):
    page.title = "padres de la informatica"
    page.bgcolor = ft.Colors.BLACK87
    
    videos = [
        
        {
        "titulo": "Charles Babbage",
        "descripcion": "Conocido como el padre de la computadora...",
        "video": "https://drive.google.com/uc?export=download&id=11quy5gjxoZLasWd2SvL-PSynA4JWY209"
        },
        {
        "titulo": "Ada Lovelace",
        "descripcion": "Ada Lovelace fue reconocida como la primera programadora.",
        "video": "https://drive.google.com/uc?export=download&id=1evn_myd6_yyNuXtXHt5r6eqJ4H2QjgU6"
        },
        {
        "titulo": "Blaise Pascal",
        "descripcion": "Blaise Pascal fue matemático, físico y filósofo francés...",
        "video": "https://drive.google.com/uc?export=download&id=1_fHCHd_vKIYKlZvf0XVChWRyD1i-HoRG"
        },
        {
        "titulo": "Bill Gates",
        "descripcion": "Bill Gates es un empresario y programador estadounidense...",
        "video": "https://github.com/SNFGK3022/videos-vivientes/raw/refs/heads/main/Historia_de_Bill_Gates_Microsoft_y_la_Fundacion_Bill_y_Melinda_Gates__10-26%2019_20.mp4"
        },
        {
        "titulo": "Alan Turing",
        "descripcion": "Alan Turing fue un matemático y criptógrafo británico...",
        "video": "https://github.com/SNFGK3022/videos-vivientes/raw/refs/heads/main/Alan_Turing_Padre_De_La_Informatica_Moderna_Y_Descifrador_Del_Codigo_Enigma__10-26%2018_56.mp4"
        },
        {
        "titulo": "Tim Berners-Lee",
        "descripcion": "Tim Berners-Lee es un ingeniero y programador británico...",
        "video": "https://github.com/SNFGK3022/videos-vivientes/raw/refs/heads/main/Historia_del_Primer_Servidor_Web_y_Navegador_en_el_CERN__10-26%2019_53.mp4"
        }
    ]
    


    indice_actual = [0]
    contenedor = ft.Container(width=700, height=600)

    boton_anterior = ft.ElevatedButton("⬅ Anterior", width=150)
    boton_siguiente = ft.ElevatedButton("Siguiente ➡", width=150)

    def mostrar_video():
        vid = videos[indice_actual[0]]
        contenedor.content = ft.Column(
            [
                fv.Video(
                    expand=True,
                    playlist=[fv.VideoMedia(vid["video"])],
                    width=600,
                    height=350,
                    autoplay=True,
                    show_controls=True,
                ),
                ft.Text(vid["titulo"], size=28, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                ft.Text(vid["descripcion"], size=16, italic=True, text_align=ft.TextAlign.CENTER, color=ft.Colors.WHITE70),
                ft.Row([boton_anterior, boton_siguiente],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=40)
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15
        )
        page.update()
    
    def anterior_click(e):
        indice_actual[0] = (indice_actual[0] - 1 % len(videos))
        mostrar_video()

    def siguiente_click(e):
        indice_actual[0] = (indice_actual[0] + 1 % len(videos))
        mostrar_video()

    boton_anterior.on_click = anterior_click
    boton_siguiente.on_click = siguiente_click

    page.add(ft.Container(expand=True, alignment=ft.alignment.center, content=contenedor))
    mostrar_video()

ft.app(target=main)