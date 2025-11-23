from tkinter import *

class TelaLogin:
    def __init__(self, master=None):
        self.container1 = Frame(master)
        self.container1["pady"] = 20
        self.container1["bg"] = "white"
        self.container1.pack()
        
        self.container2 = Frame(master=None)
        self.container2["pady"] = 10
        self.container2["bg"] = "white"
        self.container2.pack()
        
        self.container3 = Frame(master=None)
        self.container3["pady"] = 10
        self.container3["bg"] = "white"
        self.container3.pack()
        
        self.container4 = Frame(master=None)
        self.container4["pady"] = 10
        self.container4["bg"] = "white"
        self.container4.pack()
        
        self.titulo = Label(self.container1, text="Login")
        self.titulo["font"] = ("Arial", "10", "bold")
        self.titulo["bg"] = "white"
        self.titulo.pack()
        
        self.usuarioLabel = Label(self.container2, text="Usuário:", bg="white")
        self.usuarioLabel.pack(side=LEFT)
        
        self.usuarioEntry = Entry(self.container1, text="Login")
        self.usuarioEntry.focus()
        self.usuarioEntry.pack(side=LEFT)

        self.senhaLabel = Label(self.container3, text="Senha:", bg="white")
        self.senhaLabel.pack(side=LEFT)

        self.senhaEntry = Entry(self.container3, show="*", font=("Arial", "10"))
        self.senhaEntry.pack(side=LEFT)
        
        self.acessoButton = Button(self.container4)
        self.acessoButton["text"] = "Acessar"
        self.acessoButton["font"] = ("Calibri", "8")
        self.acessoButton["width"] = 12
        self.acessoButton.pack(side=LEFT)
        
        self.sairButton = Button(self.container4)
        self.sairButton["text"] = "Sair"
        self.sairButton["font"] = ("Calibri", "8")
        self.sairButton["width"] = 12
        self.sairButton.pack()

        self.mensagem = Label(self.container4, text="",)
        self.mensagem["bg"] = "light green"
        self.mensagem.pack()
        
def verificaLogin(self):
    usuario = self.usuarioEntry.get()
    senha = self.senhaEntry.get()
    
    if usuario == "rapha" and senha == "raphael":
        self.mensagem["text"] = "Login bem-sucedido!"
    else:
        self.mensagem["text"] = "Usuário ou senha incorretos."
        
tela = Tk()
tela.title("Tela de Login")
tela.geometry("300x200")
tela.configure(bg="white")
Principal = (tela)
TelaLogin(tela)
tela.mainloop()