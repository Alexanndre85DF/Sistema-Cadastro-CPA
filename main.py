from gui import LoginWindow
import customtkinter as ctk
from database import criar_banco

if __name__ == "__main__":
    # Cria o banco de dados e as tabelas antes de iniciar a aplicação
    criar_banco()
    
    app = LoginWindow()
    app.mainloop()