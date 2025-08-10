import customtkinter as ctk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime
from database import reordenar_ids, alterar_senha

# Lista de municípios da Regional de Gurupi
MUNICIPIOS = [
    "Aliança do Tocantins",
    "Alvorada",
    "Araguaçu",
    "Cariri do Tocantins",
    "Crixás do Tocantins",
    "Dueré",
    "Figueirópolis",
    "Formoso do Araguaia",
    "Gurupi",
    "Jaú do Tocantins",
    "Palmeirópolis",
    "Peixe",
    "Sandolândia",
    "São Salvador do Tocantins",
    "São Valério da Natividade",
    "Sucupira",
    "Talismã"
]

# Lista de áreas
AREAS = [
    "Linguagens e suas Tecnologias",
    "Linguagens e suas Tecnologias/Ciências Humanas e Sociais Aplicadas"
]

class LoginWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuração da janela de login
        self.title("Login - Sistema de Gerenciamento SRE Gurupi")
        self.geometry("400x300")
        
        # Frame principal
        frame = ctk.CTkFrame(self)
        frame.pack(padx=20, pady=20, fill="both", expand=True)
        
        # Título
        ctk.CTkLabel(frame, text="Login do Sistema", font=("Arial", 20)).pack(pady=20)
        
        # Campos de login
        ctk.CTkLabel(frame, text="CPF:").pack(pady=5)
        self.login_entry = ctk.CTkEntry(frame, width=200)
        self.login_entry.pack(pady=5)
        
        ctk.CTkLabel(frame, text="Senha:").pack(pady=5)
        self.senha_entry = ctk.CTkEntry(frame, width=200, show="*")
        self.senha_entry.pack(pady=5)
        
        # Botões
        self.btn_login = ctk.CTkButton(frame, text="Entrar", command=self.fazer_login)
        self.btn_login.pack(pady=10)
        
        self.btn_alterar_senha = ctk.CTkButton(frame, text="Alterar Senha", 
                                              command=self.mostrar_alterar_senha,
                                              fg_color="gray")
        self.btn_alterar_senha.pack(pady=5)
    
    def fazer_login(self):
        cpf = self.login_entry.get()
        senha = self.senha_entry.get()
        
        conn = sqlite3.connect('clientes.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE login = ? AND senha = ?", (cpf, senha))
        
        if cursor.fetchone():
            self.destroy()
            app = SistemaGerenciamento()
            app.mainloop()
        else:
            messagebox.showerror("Erro", "CPF ou senha incorretos!")
        
        conn.close()
    
    def mostrar_alterar_senha(self):
        # Janela de alteração de senha
        janela_senha = ctk.CTkToplevel(self)
        janela_senha.title("Alterar Senha")
        janela_senha.geometry("300x250")
        
        frame = ctk.CTkFrame(janela_senha)
        frame.pack(padx=20, pady=20, fill="both", expand=True)
        
        # Campos
        ctk.CTkLabel(frame, text="CPF:").pack(pady=5)
        cpf_entry = ctk.CTkEntry(frame, width=200)
        cpf_entry.pack(pady=5)
        
        ctk.CTkLabel(frame, text="Senha Atual:").pack(pady=5)
        senha_atual_entry = ctk.CTkEntry(frame, width=200, show="*")
        senha_atual_entry.pack(pady=5)
        
        ctk.CTkLabel(frame, text="Nova Senha:").pack(pady=5)
        nova_senha_entry = ctk.CTkEntry(frame, width=200, show="*")
        nova_senha_entry.pack(pady=5)
        
        def confirmar_alteracao():
            cpf = cpf_entry.get()
            senha_atual = senha_atual_entry.get()
            nova_senha = nova_senha_entry.get()
            
            if alterar_senha(cpf, senha_atual, nova_senha):
                messagebox.showinfo("Sucesso", "Senha alterada com sucesso!")
                janela_senha.destroy()
            else:
                messagebox.showerror("Erro", "CPF ou senha atual incorretos!")
        
        # Botão de confirmar
        ctk.CTkButton(frame, text="Confirmar", command=confirmar_alteracao).pack(pady=20)

class SistemaGerenciamento(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuração da janela
        self.title("Sistema de Gerenciamento de Linguagens SRE Gurupi")
        self.geometry("1200x700")  # Aumentei um pouco o tamanho da janela
        
        # Criar abas
        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(padx=20, pady=20, fill="both", expand=True)
        
        # Aba de Cadastro
        self.tab_cadastro = self.tabview.add("Cadastro")
        self.tab_consulta = self.tabview.add("Consulta")
        self.tab_horarios = self.tabview.add("Horários")
        
        # Frame de cadastro
        self.frame_cadastro = ctk.CTkFrame(self.tab_cadastro)
        self.frame_cadastro.pack(padx=20, pady=20, fill="both", expand=True)
        
        # Campos de cadastro
        ctk.CTkLabel(self.frame_cadastro, text="Nome Completo:").pack(pady=5)
        self.nome_entry = ctk.CTkEntry(self.frame_cadastro, width=300)
        self.nome_entry.pack(pady=5)
        
        ctk.CTkLabel(self.frame_cadastro, text="Área:").pack(pady=5)
        self.area_combo = ctk.CTkComboBox(self.frame_cadastro, 
                                        values=AREAS,
                                        width=300)
        self.area_combo.pack(pady=5)
        self.area_combo.set("Linguagens e suas Tecnologias")  # Valor padrão
        
        ctk.CTkLabel(self.frame_cadastro, text="Telefone:").pack(pady=5)
        self.telefone_entry = ctk.CTkEntry(self.frame_cadastro, width=300)
        self.telefone_entry.pack(pady=5)
        
        ctk.CTkLabel(self.frame_cadastro, text="Município:").pack(pady=5)
        self.municipio_combo = ctk.CTkComboBox(self.frame_cadastro, 
                                              values=MUNICIPIOS,
                                              width=300)
        self.municipio_combo.pack(pady=5)
        self.municipio_combo.set("Gurupi")  # Valor padrão
        
        ctk.CTkLabel(self.frame_cadastro, text="Escola:").pack(pady=5)
        self.escola_entry = ctk.CTkEntry(self.frame_cadastro, width=300)
        self.escola_entry.pack(pady=5)
        
        # Botão de cadastro
        self.btn_cadastrar = ctk.CTkButton(self.frame_cadastro, text="Cadastrar", command=self.cadastrar_profissional)
        self.btn_cadastrar.pack(pady=20)
        
        # Frame de horários
        self.frame_horarios = ctk.CTkFrame(self.tab_horarios)
        self.frame_horarios.pack(padx=20, pady=20, fill="both", expand=True)
        
        # Campos de horários
        ctk.CTkLabel(self.frame_horarios, text="Profissional:").pack(pady=5)
        self.profissional_combo = ctk.CTkComboBox(self.frame_horarios, width=300)
        self.profissional_combo.pack(pady=5)
        
        ctk.CTkLabel(self.frame_horarios, text="Dia da Semana:").pack(pady=5)
        self.dia_semana_combo = ctk.CTkComboBox(self.frame_horarios, 
                                              values=["Segunda", "Terça", "Quarta", "Quinta", "Sexta"],
                                              width=300)
        self.dia_semana_combo.pack(pady=5)
        
        ctk.CTkLabel(self.frame_horarios, text="Horário:").pack(pady=5)
        self.horario_entry = ctk.CTkEntry(self.frame_horarios, width=300)
        self.horario_entry.pack(pady=5)
        
        # Botão de cadastro de horário
        self.btn_cadastrar_horario = ctk.CTkButton(self.frame_horarios, 
                                                 text="Cadastrar Horário",
                                                 command=self.cadastrar_horario)
        self.btn_cadastrar_horario.pack(pady=20)
        
        # Frame de consulta
        self.frame_consulta = ctk.CTkFrame(self.tab_consulta)
        self.frame_consulta.pack(padx=20, pady=20, fill="both", expand=True)
        
        # Frame de pesquisa
        self.frame_pesquisa = ctk.CTkFrame(self.frame_consulta)
        self.frame_pesquisa.pack(fill="x", padx=10, pady=10)
        
        ctk.CTkLabel(self.frame_pesquisa, text="Pesquisar:").pack(side="left", padx=5)
        self.pesquisa_entry = ctk.CTkEntry(self.frame_pesquisa, width=200)
        self.pesquisa_entry.pack(side="left", padx=5)
        self.pesquisa_entry.bind('<KeyRelease>', self.pesquisar)
        
        # Frame para a tabela
        self.frame_tabela = ttk.Frame(self.frame_consulta)
        self.frame_tabela.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Criar Treeview
        colunas = ('id', 'nome', 'funcao', 'telefone', 'municipio', 'escola', 'horarios')
        self.tabela = ttk.Treeview(self.frame_tabela, columns=colunas, show='headings', selectmode='browse')
        
        # Configurar as colunas
        self.tabela.heading('id', text='ID')
        self.tabela.heading('nome', text='Nome Completo')
        self.tabela.heading('funcao', text='Função')
        self.tabela.heading('telefone', text='Telefone')
        self.tabela.heading('municipio', text='Município')
        self.tabela.heading('escola', text='Escola')
        self.tabela.heading('horarios', text='Horários')
        
        # Configurar larguras das colunas
        self.tabela.column('id', width=50)
        self.tabela.column('nome', width=200)
        self.tabela.column('funcao', width=150)
        self.tabela.column('telefone', width=100)
        self.tabela.column('municipio', width=150)
        self.tabela.column('escola', width=200)
        self.tabela.column('horarios', width=200)
        
        # Adicionar scrollbars
        scrollbar_y = ttk.Scrollbar(self.frame_tabela, orient='vertical', command=self.tabela.yview)
        scrollbar_x = ttk.Scrollbar(self.frame_tabela, orient='horizontal', command=self.tabela.xview)
        self.tabela.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
        
        # Posicionar a tabela e scrollbars
        scrollbar_y.pack(side='right', fill='y')
        scrollbar_x.pack(side='bottom', fill='x')
        self.tabela.pack(fill='both', expand=True)
        
        # Frame de botões
        self.frame_botoes = ctk.CTkFrame(self.frame_consulta)
        self.frame_botoes.pack(fill="x", padx=10, pady=10)
        
        # Botão de atualizar lista
        self.btn_atualizar = ctk.CTkButton(self.frame_botoes, 
                                         text="Atualizar Lista",
                                         command=self.atualizar_lista)
        self.btn_atualizar.pack(side="left", padx=5)
        
        # Botão de excluir
        self.btn_excluir = ctk.CTkButton(self.frame_botoes,
                                       text="Excluir Selecionado",
                                       command=self.excluir_profissional,
                                       fg_color="red",
                                       hover_color="darkred")
        self.btn_excluir.pack(side="left", padx=5)
        
        # Atualizar lista inicial
        self.atualizar_lista()
        self.atualizar_combo_profissionais()
    
    def cadastrar_profissional(self):
        nome = self.nome_entry.get()
        area = self.area_combo.get()
        telefone = self.telefone_entry.get()
        municipio = self.municipio_combo.get()
        escola = self.escola_entry.get()
        
        if not all([nome, area, municipio, escola]):
            messagebox.showerror("Erro", "Preencha todos os campos obrigatórios!")
            return
        
        try:
            conn = sqlite3.connect('clientes.db')
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO profissionais (nome_completo, funcao, telefone, municipio, escola)
                VALUES (?, ?, ?, ?, ?)
            ''', (nome, area, telefone, municipio, escola))
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Sucesso", "Profissional cadastrado com sucesso!")
            self.limpar_campos()
            self.atualizar_lista()
            self.atualizar_combo_profissionais()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao cadastrar: {str(e)}")
    
    def cadastrar_horario(self):
        profissional = self.profissional_combo.get()
        dia_semana = self.dia_semana_combo.get()
        horario = self.horario_entry.get()
        
        if not all([profissional, dia_semana, horario]):
            messagebox.showerror("Erro", "Preencha todos os campos!")
            return
        
        try:
            conn = sqlite3.connect('clientes.db')
            cursor = conn.cursor()
            
            # Buscar ID do profissional
            cursor.execute("SELECT id FROM profissionais WHERE nome_completo = ?", (profissional,))
            profissional_id = cursor.fetchone()[0]
            
            cursor.execute('''
                INSERT INTO horarios_planejamento (profissional_id, dia_semana, hora)
                VALUES (?, ?, ?)
            ''', (profissional_id, dia_semana, horario))
            
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Sucesso", "Horário cadastrado com sucesso!")
            self.horario_entry.delete(0, 'end')
            self.atualizar_lista()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao cadastrar horário: {str(e)}")
    
    def pesquisar(self, event=None):
        termo = self.pesquisa_entry.get().lower()
        for item in self.tabela.get_children():
            valores = self.tabela.item(item)['values']
            encontrado = False
            for valor in valores:
                if valor and termo in str(valor).lower():
                    encontrado = True
                    break
            if encontrado:
                self.tabela.reattach(item, '', 'end')
            else:
                self.tabela.detach(item)
    
    def atualizar_lista(self):
        try:
            # Limpar tabela
            for item in self.tabela.get_children():
                self.tabela.delete(item)
            
            conn = sqlite3.connect('clientes.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT p.id, p.nome_completo, p.funcao, p.telefone, p.municipio, p.escola,
                       GROUP_CONCAT(h.dia_semana || ' ' || h.hora, ', ')
                FROM profissionais p
                LEFT JOIN horarios_planejamento h ON p.id = h.profissional_id
                GROUP BY p.id
                ORDER BY p.nome_completo
            ''')
            
            profissionais = cursor.fetchall()
            conn.close()
            
            for prof in profissionais:
                # Substituir None por string vazia para horários
                valores = list(prof)
                if valores[6] is None:
                    valores[6] = ""
                self.tabela.insert('', 'end', values=valores)
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao atualizar lista: {str(e)}")
    
    def excluir_profissional(self):
        try:
            item_selecionado = self.tabela.selection()
            if not item_selecionado:
                messagebox.showerror("Erro", "Selecione um registro para excluir")
                return
            
            valores = self.tabela.item(item_selecionado)['values']
            id_profissional = valores[0]
            
            if messagebox.askyesno("Confirmar", "Tem certeza que deseja excluir este registro?"):
                conn = sqlite3.connect('clientes.db')
                cursor = conn.cursor()
                
                try:
                    cursor.execute("BEGIN TRANSACTION")
                    
                    # Primeiro excluir os horários relacionados
                    cursor.execute("DELETE FROM horarios_planejamento WHERE profissional_id = ?", (id_profissional,))
                    
                    # Depois excluir o profissional
                    cursor.execute("DELETE FROM profissionais WHERE id = ?", (id_profissional,))
                    
                    cursor.execute("COMMIT")
                    
                    # Reordenar IDs
                    reordenar_ids()
                    
                    messagebox.showinfo("Sucesso", "Registro excluído com sucesso!")
                    self.atualizar_lista()
                    self.atualizar_combo_profissionais()
                    
                except Exception as e:
                    cursor.execute("ROLLBACK")
                    raise e
                
                finally:
                    conn.close()
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao excluir: {str(e)}")
    
    def atualizar_combo_profissionais(self):
        try:
            conn = sqlite3.connect('clientes.db')
            cursor = conn.cursor()
            cursor.execute("SELECT nome_completo FROM profissionais ORDER BY nome_completo")
            profissionais = [row[0] for row in cursor.fetchall()]
            conn.close()
            
            self.profissional_combo.configure(values=profissionais)
            if profissionais:
                self.profissional_combo.set(profissionais[0])
                
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao atualizar lista de profissionais: {str(e)}")
    
    def limpar_campos(self):
        self.nome_entry.delete(0, 'end')
        self.area_combo.set("Linguagens e suas Tecnologias")
        self.telefone_entry.delete(0, 'end')
        self.municipio_combo.set("Gurupi")
        self.escola_entry.delete(0, 'end')

if __name__ == "__main__":
    root = ctk.CTk()
    app = LoginWindow()
    root.mainloop()