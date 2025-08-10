import PyInstaller.__main__
import os
import sys

def criar_executavel():
    # Nome do executável
    nome_exe = "Sistema_Linguagens_SRE_Gurupi"
    
    # Configuração do PyInstaller
    PyInstaller.__main__.run([
        'main.py',
        '--name=' + nome_exe,
        '--onefile',
        '--noconsole',
        '--add-data=clientes.db;.',
        '--hidden-import=customtkinter',
        '--hidden-import=tkinter',
        '--hidden-import=sqlite3'
    ])
    
    print("\nExecutável criado com sucesso!")
    print(f"O executável está na pasta 'dist' com o nome {nome_exe}.exe")
    print("Você pode copiar ele para sua área de trabalho.")

if __name__ == '__main__':
    criar_executavel() 