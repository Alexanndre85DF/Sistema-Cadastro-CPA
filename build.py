import PyInstaller.__main__
import os
import shutil

def build_executable():
    # Configuração do PyInstaller
    PyInstaller.__main__.run([
        'main.py',
        '--name=SistemaCadastro',
        '--onefile',
        '--windowed',
        '--add-data=clientes.db;.',
        '--icon=icon.ico'  # Você pode adicionar um ícone depois
    ])

    # Cria diretório de instalação
    install_dir = 'SistemaCadastro'
    if not os.path.exists(install_dir):
        os.makedirs(install_dir)

    # Move o executável para o diretório de instalação
    if os.path.exists('dist/SistemaCadastro.exe'):
        shutil.move('dist/SistemaCadastro.exe', install_dir)
        print(f"Executável criado com sucesso em: {os.path.abspath(install_dir)}")
    else:
        print("Erro ao criar o executável")

if __name__ == '__main__':
    build_executable() 