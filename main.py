import os

import customtkinter as ctk
from PIL import Image


class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.configuracao_da_janela_inicial()
        self.tela_de_login()

    def configuracao_da_janela_inicial(self):
        """Configura a janela principal da aplicação."""
        self.geometry("700x400")
        self.title("Sistema de Login")
        self.resizable(False, False)
        ctk.set_appearance_mode("Dark")

    def tela_de_login(self):
        """Monta a tela inicial de login."""
        caminho_imagem = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "login-img.png"
        )
        imagem = Image.open(caminho_imagem)
        self.img = ctk.CTkImage(
            light_image=imagem,
            dark_image=imagem,
            size=(280, 280),
        )
        self.lb_img = ctk.CTkLabel(self, text=None, image=self.img)
        self.lb_img.grid(row=1, column=0, padx=10)

        self.lb_titulo = ctk.CTkLabel(
            self,
            text=(
                "Faça seu login ou cadastre-se\n"
                "na plataforma para acessar\n"
                "nossos serviços"
            ),
            font=("Century Gothic", 14, "bold"),
        )
        self.lb_titulo.grid(row=0, column=0, pady=10, padx=10)

        self.frame_login = ctk.CTkFrame(self, width=350, height=350)
        self.frame_login.place(x=350, y=10)

        self.lb_title = ctk.CTkLabel(
            self.frame_login,
            text="Faça o seu login",
            font=("Century Gothic", 22, "bold"),
        )
        self.lb_title.grid(row=0, column=0, padx=10, pady=10)

        self.username_login_entry = ctk.CTkEntry(
            self.frame_login,
            width=300,
            placeholder_text="Seu nome de usuário...",
            font=("Century Gothic", 16, "bold"),
            corner_radius=15,
        )
        self.username_login_entry.grid(row=1, column=0, pady=10, padx=10)

        self.senha_login_entry = ctk.CTkEntry(
            self.frame_login,
            width=300,
            placeholder_text="Sua senha...",
            font=("Century Gothic", 16, "bold"),
            corner_radius=15,
            show="*",
        )
        self.senha_login_entry.grid(row=2, column=0, pady=10, padx=10)

        self.ver_senha = ctk.CTkCheckBox(
            self.frame_login,
            text="Clique para ver a senha",
            font=("Century Gothic", 16, "bold"),
            corner_radius=20,
            command=self.alternar_visibilidade_senha,
        )
        self.ver_senha.grid(row=3, column=0, pady=10, padx=10)

        self.btn_login = ctk.CTkButton(
            self.frame_login,
            width=300,
            text="Fazer Login",
            font=("Century Gothic", 16, "bold"),
            corner_radius=15,
            command=self.fazer_login,
        )
        self.btn_login.grid(row=4, column=0, pady=10, padx=10)

        self.lb_status = ctk.CTkLabel(
            self.frame_login,
            text="",
            font=("Century Gothic", 11),
            text_color="#f2c94c",
        )
        self.lb_status.grid(row=5, column=0, pady=(0, 5), padx=10)

        self.sap = ctk.CTkLabel(
            self.frame_login,
            text="Se não tem conta, clique abaixo para se cadastrar.",
            font=("Century Gothic", 10),
        )
        self.sap.grid(row=6, column=0, pady=5, padx=10)

        self.btn_cadastro = ctk.CTkButton(
            self.frame_login,
            width=300,
            fg_color="green",
            text="Fazer Cadastro",
            font=("Century Gothic", 16, "bold"),
            corner_radius=15,
            command=self.tela_de_cadastro,
        )
        self.btn_cadastro.grid(row=7, column=0, pady=10, padx=10)

    def alternar_visibilidade_senha(self):
        """Mostra ou oculta a senha conforme o checkbox."""
        if self.ver_senha.get():
            self.senha_login_entry.configure(show="")
        else:
            self.senha_login_entry.configure(show="*")

    def fazer_login(self):
        """Informa que a autenticação ainda está em desenvolvimento."""
        self.lb_status.configure(text="Autenticação ainda em desenvolvimento.")

    def tela_de_cadastro(self):
        """Troca o formulário de login pelo de cadastro."""
        self.frame_login.place_forget()

        self.frame_cadastro = ctk.CTkFrame(self, width=350, height=350)
        self.frame_cadastro.place(x=350, y=10)

        lb_title = ctk.CTkLabel(
            self.frame_cadastro,
            text="Crie sua conta",
            font=("Century Gothic", 22, "bold"),
        )
        lb_title.grid(row=0, column=0, padx=10, pady=10)

        self.username_cadastro_entry = ctk.CTkEntry(
            self.frame_cadastro,
            width=300,
            placeholder_text="Seu nome de usuário...",
            font=("Century Gothic", 16, "bold"),
            corner_radius=15,
        )
        self.username_cadastro_entry.grid(row=1, column=0, pady=10, padx=10)

        self.senha_cadastro_entry = ctk.CTkEntry(
            self.frame_cadastro,
            width=300,
            placeholder_text="Sua senha...",
            font=("Century Gothic", 16, "bold"),
            corner_radius=15,
            show="*",
        )
        self.senha_cadastro_entry.grid(row=2, column=0, pady=10, padx=10)

        self.lb_status_cadastro = ctk.CTkLabel(
            self.frame_cadastro,
            text="Cadastro ainda em desenvolvimento.",
            font=("Century Gothic", 11),
            text_color="#f2c94c",
        )
        self.lb_status_cadastro.grid(row=3, column=0, pady=10, padx=10)

        btn_voltar = ctk.CTkButton(
            self.frame_cadastro,
            width=300,
            text="Voltar para o Login",
            font=("Century Gothic", 16, "bold"),
            corner_radius=15,
            command=self.voltar_para_login,
        )
        btn_voltar.grid(row=4, column=0, pady=10, padx=10)

    def voltar_para_login(self):
        """Volta do formulário de cadastro para o de login."""
        self.frame_cadastro.place_forget()
        self.frame_login.place(x=350, y=10)


if __name__ == "__main__":
    app = App()
    app.mainloop()
