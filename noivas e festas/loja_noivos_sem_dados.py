import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from PIL import Image, ImageTk
import os

# --- Configuração do Banco de Dados --- #

def criar_banco_dados():
    """
    Cria o banco de dados SQLite 'loja_noivos.db' e as tabelas necessárias
    para o sistema (clientes, vestidos e ternos).
    Cada tabela possui uma estrutura definida para armazenar as informações
    pertinentes a cada tipo de item.
    """
    # Conecta ao banco de dados
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()

    # Tabela de Clientes
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT,
            telefone TEXT
        )
    ''')

    # Tabela de Vestidos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vestidos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            tamanho TEXT,
            cor TEXT,
            preco REAL,
            imagem_path TEXT
        )
    ''')

    # Tabela de Ternos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ternos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            tamanho TEXT,
            cor TEXT,
            preco REAL,
            imagem_path TEXT
        )
    ''')

    # Confirma as alterações e fecha a conexão
    conn.commit()
    conn.close()

# --- Funções CRUD para Clientes --- #

def inserir_cliente(nome, email, telefone):
    """
    Insere um novo registro de cliente na tabela 'clientes'.

    Args:
        nome (str): Nome completo do cliente.
        email (str): Endereço de e-mail do cliente.
        telefone (str): Número de telefone do cliente.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Executa o comando SQL para inserção, usando placeholders (?) para segurança
    cursor.execute("INSERT INTO clientes (nome, email, telefone) VALUES (?, ?, ?)", (nome, email, telefone))
    conn.commit()
    conn.close()

def selecionar_clientes():
    """
    Recupera todos os registros da tabela 'clientes'.

    Returns:
        list: Uma lista de tuplas, onde cada tupla representa um cliente.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Seleciona todos os campos de todos os clientes
    cursor.execute("SELECT * FROM clientes")
    clientes = cursor.fetchall()
    conn.close()
    return clientes

def atualizar_cliente(id, nome, email, telefone):
    """
    Atualiza as informações de um cliente existente com base no seu ID.

    Args:
        id (int): ID do cliente a ser atualizado.
        nome (str): Novo nome do cliente.
        email (str): Novo e-mail do cliente.
        telefone (str): Novo telefone do cliente.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Executa o comando SQL para atualização, filtrando pelo ID
    cursor.execute("UPDATE clientes SET nome=?, email=?, telefone=? WHERE id=?", (nome, email, telefone, id))
    conn.commit()
    conn.close()

def deletar_cliente(id):
    """
    Remove um registro de cliente da tabela 'clientes' com base no seu ID.

    Args:
        id (int): ID do cliente a ser deletado.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Executa o comando SQL para exclusão, filtrando pelo ID
    cursor.execute("DELETE FROM clientes WHERE id=?", (id,))
    conn.commit()
    conn.close()

# --- Funções CRUD para Vestidos --- #

def inserir_vestido(nome, tamanho, cor, preco, imagem_path):
    """
    Insere um novo registro de vestido na tabela 'vestidos'.

    Args:
        nome (str): Nome/modelo do vestido (obrigatório).
        tamanho (str): Tamanho do vestido.
        cor (str): Cor predominante do vestido.
        preco (float): Preço de venda ou aluguel do vestido (obrigatório).
        imagem_path (str): Caminho local para o arquivo de imagem do vestido.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Executa o comando SQL para inserção
    cursor.execute("INSERT INTO vestidos (nome, tamanho, cor, preco, imagem_path) VALUES (?, ?, ?, ?, ?)", (nome, tamanho, cor, preco, imagem_path))
    conn.commit()
    conn.close()

def selecionar_vestidos():
    """
    Recupera todos os registros da tabela 'vestidos'.

    Returns:
        list: Uma lista de tuplas, onde cada tupla representa um vestido.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Seleciona todos os campos de todos os vestidos
    cursor.execute("SELECT * FROM vestidos")
    vestidos = cursor.fetchall()
    conn.close()
    return vestidos

def atualizar_vestido(id, nome, tamanho, cor, preco, imagem_path):
    """
    Atualiza as informações de um vestido existente com base no seu ID.

    Args:
        id (int): ID do vestido a ser atualizado.
        nome (str): Novo nome/modelo do vestido.
        tamanho (str): Novo tamanho.
        cor (str): Nova cor.
        preco (float): Novo preço.
        imagem_path (str): Novo caminho para a imagem.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Executa o comando SQL para atualização, filtrando pelo ID
    cursor.execute("UPDATE vestidos SET nome=?, tamanho=?, cor=?, preco=?, imagem_path=? WHERE id=?", (nome, tamanho, cor, preco, imagem_path, id))
    conn.commit()
    conn.close()

def deletar_vestido(id):
    """
    Remove um registro de vestido da tabela 'vestidos' com base no seu ID.

    Args:
        id (int): ID do vestido a ser deletado.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Executa o comando SQL para exclusão, filtrando pelo ID
    cursor.execute("DELETE FROM vestidos WHERE id=?", (id,))
    conn.commit()
    conn.close()

   # Funções CRUD para Ternos 

def inserir_terno(nome, tamanho, cor, preco, imagem_path):
    """
    Insere um novo registro de terno na tabela 'ternos'.

    Args:
        nome (str): Nome/modelo do terno (obrigatório).
        tamanho (str): Tamanho do terno.
        cor (str): Cor predominante do terno.
        preco (float): Preço de venda ou aluguel do terno (obrigatório).
        imagem_path (str): Caminho local para o arquivo de imagem do terno.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Executa o comando SQL para inserção
    cursor.execute("INSERT INTO ternos (nome, tamanho, cor, preco, imagem_path) VALUES (?, ?, ?, ?, ?)", (nome, tamanho, cor, preco, imagem_path))
    conn.commit()
    conn.close()

def selecionar_ternos():
    """
    Recupera todos os registros da tabela 'ternos'.

    Returns:
        list: Uma lista de tuplas, onde cada tupla representa um terno.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Seleciona todos os campos de todos os ternos
    cursor.execute("SELECT * FROM ternos")
    ternos = cursor.fetchall()
    conn.close()
    return ternos

def atualizar_terno(id, nome, tamanho, cor, preco, imagem_path):
    """
    Atualiza as informações de um terno existente com base no seu ID.

    Args:
        id (int): ID do terno a ser atualizado.
        nome (str): Novo nome/modelo do terno.
        tamanho (str): Novo tamanho.
        cor (str): Nova cor.
        preco (float): Novo preço.
        imagem_path (str): Novo caminho para a imagem.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Executa o comando SQL para atualização, filtrando pelo ID
    cursor.execute("UPDATE ternos SET nome=?, tamanho=?, cor=?, preco=?, imagem_path=? WHERE id=?", (nome, tamanho, cor, preco, imagem_path, id))
    conn.commit()
    conn.close()

def deletar_terno(id):
    """
    Remove um registro de terno da tabela 'ternos' com base no seu ID.

    Args:
        id (int): ID do terno a ser deletado.
    """
    conn = sqlite3.connect('loja_noivos.db')
    cursor = conn.cursor()
    # Executa o comando SQL para exclusão, filtrando pelo ID
    cursor.execute("DELETE FROM ternos WHERE id=?", (id,))
    conn.commit()
    conn.close()

#  Interface Gráfica (Tkinter) 

class LojaNoivosApp:
    """
    Classe principal da aplicação Tkinter, responsável por construir a interface
    gráfica e gerenciar a interação do usuário com o sistema de gerenciamento.
    """
    def __init__(self, root):
        """
        Inicializa a aplicação, configura a janela principal e as abas.

        Args:
            root (tk.Tk): A janela raiz do Tkinter.
        """
        self.root = root
        self.root.title("Sistema de Gerenciamento Loja Noivos")

        # Cria o banco de dados e tabelas se não existirem
        criar_banco_dados()

        # Notebook (abas) para organizar as seções de Clientes, Vestidos e Ternos
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(pady=10, expand=True, fill="both")

        # Criação das abas (frames)
        self.tab_clientes = ttk.Frame(self.notebook)
        self.tab_vestidos = ttk.Frame(self.notebook)
        self.tab_ternos = ttk.Frame(self.notebook)

        # Adiciona as abas ao Notebook
        self.notebook.add(self.tab_clientes, text="Clientes")
        self.notebook.add(self.tab_vestidos, text="Vestidos")
        self.notebook.add(self.tab_ternos, text="Ternos")

        # Inicializa o conteúdo de cada aba
        self._setup_clientes_tab()
        self._setup_vestidos_tab()
        self._setup_ternos_tab()

    def _setup_clientes_tab(self):
        """
        Configura e constrói todos os widgets da aba de gerenciamento de Clientes.
        Inclui campos de entrada, botões de ação (CRUD) e a Treeview para exibição.
        """
        # Frame para os controles de entrada
        input_frame = ttk.LabelFrame(self.tab_clientes, text="Gerenciar Clientes")
        input_frame.pack(padx=10, pady=10, fill="x")

        # Labels e Entradas para Nome, Email e Telefone
        ttk.Label(input_frame, text="Nome:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.cliente_nome_entry = ttk.Entry(input_frame, width=40)
        self.cliente_nome_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Email:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.cliente_email_entry = ttk.Entry(input_frame, width=40)
        self.cliente_email_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Telefone:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.cliente_telefone_entry = ttk.Entry(input_frame, width=40)
        self.cliente_telefone_entry.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

        # Botões de Ação
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=10)

        # Botões chamam os métodos de ação da classe
        ttk.Button(button_frame, text="Adicionar Cliente", command=self._adicionar_cliente).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Atualizar Cliente", command=self._atualizar_cliente).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Deletar Cliente", command=self._deletar_cliente).pack(side="left", padx=5)

        # Treeview para exibir a lista de clientes
        self.clientes_tree = ttk.Treeview(self.tab_clientes, columns=("ID", "Nome", "Email", "Telefone"), show="headings")
        self.clientes_tree.heading("ID", text="ID")
        self.clientes_tree.heading("Nome", text="Nome")
        self.clientes_tree.heading("Email", text="Email")
        self.clientes_tree.heading("Telefone", text="Telefone")
        self.clientes_tree.column("ID", width=50, anchor="center")
        self.clientes_tree.column("Nome", width=150)
        self.clientes_tree.column("Email", width=200)
        self.clientes_tree.column("Telefone", width=100)
        self.clientes_tree.pack(padx=10, pady=10, expand=True, fill="both")
        # Associa o evento de seleção na Treeview ao método de carregamento
        self.clientes_tree.bind("<<TreeviewSelect>>", self._carregar_cliente_selecionado)

        # Carrega os dados iniciais
        self.carregar_clientes()

    def _adicionar_cliente(self):
        """
        Coleta os dados dos campos de entrada e insere um novo cliente no banco de dados.
        Exibe mensagens de sucesso ou erro e recarrega a lista de clientes.
        """
        nome = self.cliente_nome_entry.get()
        email = self.cliente_email_entry.get()
        telefone = self.cliente_telefone_entry.get()
        if nome:
            # Chama a função de banco de dados para inserção
            inserir_cliente(nome, email, telefone)
            messagebox.showinfo("Sucesso", "Cliente adicionado com sucesso!")
            self.limpar_campos_cliente()
            self.carregar_clientes()
        else:
            messagebox.showerror("Erro", "O nome do cliente não pode ser vazio.")

    def _atualizar_cliente(self):
        """
        Coleta o ID do cliente selecionado na Treeview e os novos dados dos campos de entrada,
        e atualiza o registro no banco de dados.
        Exige que um item esteja selecionado e que o campo 'Nome' não esteja vazio.
        """
        selected_item = self.clientes_tree.focus()
        if selected_item:
            # ID do cliente selecionado (primeiro valor da tupla)
            cliente_id = self.clientes_tree.item(selected_item)['values'][0]
            nome = self.cliente_nome_entry.get()
            email = self.cliente_email_entry.get()
            telefone = self.cliente_telefone_entry.get()
            if nome:
                # Chama a função de banco de dados para atualização
                atualizar_cliente(cliente_id, nome, email, telefone)
                messagebox.showinfo("Sucesso", "Cliente atualizado com sucesso!")
                self.limpar_campos_cliente()
                self.carregar_clientes()
            else:
                messagebox.showerror("Erro", "O nome do cliente não pode ser vazio.")
        else:
            messagebox.showerror("Erro", "Selecione um cliente para atualizar.")

    def _deletar_cliente(self):
        """
        Coleta o ID do cliente selecionado na Treeview e o remove do banco de dados
        após uma confirmação do usuário.
        """
        selected_item = self.clientes_tree.focus()
        if selected_item:
            # Obtém o ID do cliente selecionado
            cliente_id = self.clientes_tree.item(selected_item)['values'][0]
            # Pede confirmação antes de deletar
            if messagebox.askyesno("Confirmar Exclusão", "Tem certeza que deseja deletar este cliente?"):
                # Chama a função de banco de dados para exclusão
                deletar_cliente(cliente_id)
                messagebox.showinfo("Sucesso", "Cliente deletado com sucesso!")
                self.limpar_campos_cliente()
                self.carregar_clientes()
        else:
            messagebox.showerror("Erro", "Selecione um cliente para deletar.")

    def _carregar_cliente_selecionado(self, event):
        """
        Manipulador de eventos para quando um item é selecionado na Treeview de clientes.
        Preenche os campos de entrada com os dados do cliente selecionado.

        Args:
            event: O evento de seleção do Treeview (ignorado, mas necessário pela assinatura).
        """
        selected_item = self.clientes_tree.focus()
        if selected_item:
            # Obtém os valores da linha selecionada
            values = self.clientes_tree.item(selected_item)['values']
            # Limpa e insere os valores nos campos de entrada
            self.cliente_nome_entry.delete(0, tk.END)
            self.cliente_nome_entry.insert(0, values[1]) # Nome
            self.cliente_email_entry.delete(0, tk.END)
            self.cliente_email_entry.insert(0, values[2]) # Email
            self.cliente_telefone_entry.delete(0, tk.END)
            self.cliente_telefone_entry.insert(0, values[3]) # Telefone

    def limpar_campos_cliente(self):
        """
        Limpa o conteúdo de todos os campos de entrada (Entry widgets) da aba de clientes.
        """
        self.cliente_nome_entry.delete(0, tk.END)
        self.cliente_email_entry.delete(0, tk.END)
        self.cliente_telefone_entry.delete(0, tk.END)

    def carregar_clientes(self):
        """
        Limpa a Treeview de clientes e a preenche com os dados mais recentes
        recuperados do banco de dados.
        """
        # Remove todos os itens atuais da Treeview
        for item in self.clientes_tree.get_children():
            self.clientes_tree.delete(item)
        # Insere os novos dados
        for cliente in selecionar_clientes():
            self.clientes_tree.insert('', tk.END, values=cliente)

    def _setup_vestidos_tab(self):
        """
        Configura e constrói todos os widgets da aba de gerenciamento de Vestidos.
        Inclui campos de entrada, botões de ação (CRUD), a Treeview e um label para imagem.
        """
        # Frame para os controles de entrada
        input_frame = ttk.LabelFrame(self.tab_vestidos, text="Gerenciar Vestidos")
        input_frame.pack(padx=10, pady=10, fill="x")

        # Labels e Entradas para Nome, Tamanho, Cor, Preço e Caminho da Imagem
        ttk.Label(input_frame, text="Nome:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.vestido_nome_entry = ttk.Entry(input_frame, width=40)
        self.vestido_nome_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Tamanho:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.vestido_tamanho_entry = ttk.Entry(input_frame, width=40)
        self.vestido_tamanho_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Cor:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.vestido_cor_entry = ttk.Entry(input_frame, width=40)
        self.vestido_cor_entry.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Preço:").grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.vestido_preco_entry = ttk.Entry(input_frame, width=40)
        self.vestido_preco_entry.grid(row=3, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Caminho Imagem:").grid(row=4, column=0, padx=5, pady=5, sticky="w")
        self.vestido_imagem_path_entry = ttk.Entry(input_frame, width=40)
        self.vestido_imagem_path_entry.grid(row=4, column=1, padx=5, pady=5, sticky="ew")

        # Botões de Ação
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=10)

        # Botões chamam os métodos de ação da classe
        ttk.Button(button_frame, text="Adicionar Vestido", command=self._adicionar_vestido).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Atualizar Vestido", command=self._atualizar_vestido).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Deletar Vestido", command=self._deletar_vestido).pack(side="left", padx=5)

        # Treeview para exibir a lista de vestidos
        self.vestidos_tree = ttk.Treeview(self.tab_vestidos, columns=("ID", "Nome", "Tamanho", "Cor", "Preço", "Imagem"), show="headings")
        self.vestidos_tree.heading("ID", text="ID")
        self.vestidos_tree.heading("Nome", text="Nome")
        self.vestidos_tree.heading("Tamanho", text="Tamanho")
        self.vestidos_tree.heading("Cor", text="Cor")
        self.vestidos_tree.heading("Preço", text="Preço")
        self.vestidos_tree.heading("Imagem", text="Imagem")
        self.vestidos_tree.column("ID", width=50, anchor="center")
        self.vestidos_tree.column("Nome", width=150)
        self.vestidos_tree.column("Tamanho", width=80)
        self.vestidos_tree.column("Cor", width=80)
        self.vestidos_tree.column("Preço", width=80)
        self.vestidos_tree.column("Imagem", width=150)
        self.vestidos_tree.pack(padx=10, pady=10, expand=True, fill="both")
        # Associa o evento de seleção na Treeview ao método de carregamento
        self.vestidos_tree.bind("<<TreeviewSelect>>", self._carregar_vestido_selecionado)

        # Label para exibir a imagem do vestido selecionado
        self.vestido_image_label = ttk.Label(self.tab_vestidos)
        self.vestido_image_label.pack(pady=10)

        # Carrega os dados iniciais
        self.carregar_vestidos()

    def _adicionar_vestido(self):
        """
        Coleta os dados dos campos de entrada e insere um novo vestido no banco de dados.
        Valida se 'Nome' e 'Preço' foram fornecidos e se 'Preço' é um número válido.
        """
        nome = self.vestido_nome_entry.get()
        tamanho = self.vestido_tamanho_entry.get()
        cor = self.vestido_cor_entry.get()
        preco = self.vestido_preco_entry.get()
        imagem_path = self.vestido_imagem_path_entry.get()
        if nome and preco:
            try:
                # Tenta converter o preço para float
                preco = float(preco)
                # Chama a função de banco de dados para inserção
                inserir_vestido(nome, tamanho, cor, preco, imagem_path)
                messagebox.showinfo("Sucesso", "Vestido adicionado com sucesso!")
                self.limpar_campos_vestido()
                self.carregar_vestidos()
            except ValueError:
                messagebox.showerror("Erro", "O preço deve ser um número válido.")
        else:
            messagebox.showerror("Erro", "Nome e Preço do vestido não podem ser vazios.")

    def _atualizar_vestido(self):
        """
        Coleta o ID do vestido selecionado e os novos dados, e atualiza o registro no banco de dados.
        Realiza as mesmas validações de dados que a função de adição.
        """
        selected_item = self.vestidos_tree.focus()
        if selected_item:
            # ID do vestido selecionado
            vestido_id = self.vestidos_tree.item(selected_item)['values'][0]
            nome = self.vestido_nome_entry.get()
            tamanho = self.vestido_tamanho_entry.get()
            cor = self.vestido_cor_entry.get()
            preco = self.vestido_preco_entry.get()
            imagem_path = self.vestido_imagem_path_entry.get()
            if nome and preco:
                try:
                    # Tenta converter o preço para float
                    preco = float(preco)
                    # Chama a função de banco de dados para atualização
                    atualizar_vestido(vestido_id, nome, tamanho, cor, preco, imagem_path)
                    messagebox.showinfo("Sucesso", "Vestido atualizado com sucesso!")
                    self.limpar_campos_vestido()
                    self.carregar_vestidos()
                except ValueError:
                    messagebox.showerror("Erro", "O preço deve ser um número válido.")
            else:
                messagebox.showerror("Erro", "Nome e Preço do vestido não podem ser vazios.")
        else:
            messagebox.showerror("Erro", "Selecione um vestido para atualizar.")

    def _deletar_vestido(self):
        """
        Coleta o ID do vestido selecionado na Treeview e o remove do banco de dados
        após uma confirmação do usuário.
        """
        selected_item = self.vestidos_tree.focus()
        if selected_item:
            # ID do vestido selecionado
            vestido_id = self.vestidos_tree.item(selected_item)['values'][0]
            # Pede confirmação antes de deletar
            if messagebox.askyesno("Confirmar Exclusão", "Tem certeza que deseja deletar este vestido?"):
                # Chama a função de banco de dados para exclusão
                deletar_vestido(vestido_id)
                messagebox.showinfo("Sucesso", "Vestido deletado com sucesso!")
                self.limpar_campos_vestido()
                self.carregar_vestidos()
        else:
            messagebox.showerror("Erro", "Selecione um vestido para deletar.")

    def _carregar_vestido_selecionado(self, event):
        """
        Manipulador de eventos para quando um item é selecionado na Treeview de vestidos.
        Preenche os campos de entrada e exibe a imagem associada ao vestido.

        Args:
            event: O evento de seleção do Treeview.
        """
        selected_item = self.vestidos_tree.focus()
        if selected_item:
            # Obtém os valores da linha selecionada
            values = self.vestidos_tree.item(selected_item)['values']
            # Limpa e insere os valores nos campos de entrada
            self.vestido_nome_entry.delete(0, tk.END)
            self.vestido_nome_entry.insert(0, values[1]) # Nome
            self.vestido_tamanho_entry.delete(0, tk.END)
            self.vestido_tamanho_entry.insert(0, values[2]) # Tamanho
            self.vestido_cor_entry.delete(0, tk.END)
            self.vestido_cor_entry.insert(0, values[3]) # Cor
            self.vestido_preco_entry.delete(0, tk.END)
            self.vestido_preco_entry.insert(0, values[4]) # Preço
            self.vestido_imagem_path_entry.delete(0, tk.END)
            self.vestido_imagem_path_entry.insert(0, values[5]) # Caminho Imagem
            # Exibe a imagem usando o caminho salvo
            self._exibir_imagem(values[5], self.vestido_image_label)

    def limpar_campos_vestido(self):
        """
        Limpa o conteúdo de todos os campos de entrada e remove a imagem exibida
        na aba de vestidos.
        """
        self.vestido_nome_entry.delete(0, tk.END)
        self.vestido_tamanho_entry.delete(0, tk.END)
        self.vestido_cor_entry.delete(0, tk.END)
        self.vestido_preco_entry.delete(0, tk.END)
        self.vestido_imagem_path_entry.delete(0, tk.END)
        # Limpa a imagem exibida
        self.vestido_image_label.config(image='')
        self.vestido_image_label.image = None

    def carregar_vestidos(self):
        """
        Limpa a Treeview de vestidos e a preenche com os dados mais recentes
        recuperados do banco de dados.
        """
        # Remove todos os itens atuais da Treeview
        for item in self.vestidos_tree.get_children():
            self.vestidos_tree.delete(item)
        # Insere os novos dados
        for vestido in selecionar_vestidos():
            self.vestidos_tree.insert('', tk.END, values=vestido)

    def _setup_ternos_tab(self):
        """
        Configura e constrói todos os widgets da aba de gerenciamento de Ternos.
        A estrutura é idêntica à aba de Vestidos.
        """
        # Frame para os controles de entrada
        input_frame = ttk.LabelFrame(self.tab_ternos, text="Gerenciar Ternos")
        input_frame.pack(padx=10, pady=10, fill="x")

        # Labels e Entradas para Nome, Tamanho, Cor, Preço e Caminho da Imagem
        ttk.Label(input_frame, text="Nome:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.terno_nome_entry = ttk.Entry(input_frame, width=40)
        self.terno_nome_entry.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Tamanho:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.terno_tamanho_entry = ttk.Entry(input_frame, width=40)
        self.terno_tamanho_entry.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Cor:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.terno_cor_entry = ttk.Entry(input_frame, width=40)
        self.terno_cor_entry.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Preço:").grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.terno_preco_entry = ttk.Entry(input_frame, width=40)
        self.terno_preco_entry.grid(row=3, column=1, padx=5, pady=5, sticky="ew")

        ttk.Label(input_frame, text="Caminho Imagem:").grid(row=4, column=0, padx=5, pady=5, sticky="w")
        self.terno_imagem_path_entry = ttk.Entry(input_frame, width=40)
        self.terno_imagem_path_entry.grid(row=4, column=1, padx=5, pady=5, sticky="ew")

        # Botões de Ação
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=5, column=0, columnspan=2, pady=10)

        # Botões chamam os métodos de ação da classe
        ttk.Button(button_frame, text="Adicionar Terno", command=self._adicionar_terno).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Atualizar Terno", command=self._atualizar_terno).pack(side="left", padx=5)
        ttk.Button(button_frame, text="Deletar Terno", command=self._deletar_terno).pack(side="left", padx=5)

        # Treeview para exibir a lista de ternos
        self.ternos_tree = ttk.Treeview(self.tab_ternos, columns=("ID", "Nome", "Tamanho", "Cor", "Preço", "Imagem"), show="headings")
        self.ternos_tree.heading("ID", text="ID")
        self.ternos_tree.heading("Nome", text="Nome")
        self.ternos_tree.heading("Tamanho", text="Tamanho")
        self.ternos_tree.heading("Cor", text="Cor")
        self.ternos_tree.heading("Preço", text="Preço")
        self.ternos_tree.heading("Imagem", text="Imagem")
        self.ternos_tree.column("ID", width=50, anchor="center")
        self.ternos_tree.column("Nome", width=150)
        self.ternos_tree.column("Tamanho", width=80)
        self.ternos_tree.column("Cor", width=80)
        self.ternos_tree.column("Preço", width=80)
        self.ternos_tree.column("Imagem", width=150)
        self.ternos_tree.pack(padx=10, pady=10, expand=True, fill="both")
        # Associa o evento de seleção na Treeview ao método de carregamento
        self.ternos_tree.bind("<<TreeviewSelect>>", self._carregar_terno_selecionado)

        # Label para exibir a imagem do terno selecionado
        self.terno_image_label = ttk.Label(self.tab_ternos)
        self.terno_image_label.pack(pady=10)

        # Carrega os dados iniciais
        self.carregar_ternos()

    def _adicionar_terno(self):
        """
        Coleta os dados dos campos de entrada e insere um novo terno no banco de dados.
        Valida se 'Nome' e 'Preço' foram fornecidos e se 'Preço' é um número válido.
        """
        nome = self.terno_nome_entry.get()
        tamanho = self.terno_tamanho_entry.get()
        cor = self.terno_cor_entry.get()
        preco = self.terno_preco_entry.get()
        imagem_path = self.terno_imagem_path_entry.get()
        if nome and preco:
            try:
                # Tenta converter o preço para float
                preco = float(preco)
                # Chama a função de banco de dados para inserção
                inserir_terno(nome, tamanho, cor, preco, imagem_path)
                messagebox.showinfo("Sucesso", "Terno adicionado com sucesso!")
                self.limpar_campos_terno()
                self.carregar_ternos()
            except ValueError:
                messagebox.showerror("Erro", "O preço deve ser um número válido.")
        else:
            messagebox.showerror("Erro", "Nome e Preço do terno não podem ser vazios.")

    def _atualizar_terno(self):
        """
        Coleta o ID do terno selecionado e os novos dados, e atualiza o registro no banco de dados.
        Realiza as mesmas validações de dados que a função de adição.
        """
        selected_item = self.ternos_tree.focus()
        if selected_item:
            # ID do terno selecionado
            terno_id = self.ternos_tree.item(selected_item)['values'][0]
            nome = self.terno_nome_entry.get()
            tamanho = self.terno_tamanho_entry.get()
            cor = self.terno_cor_entry.get()
            preco = self.terno_preco_entry.get()
            imagem_path = self.terno_imagem_path_entry.get()
            if nome and preco:
                try:
                    # Tenta converter o preço para float
                    preco = float(preco)
                    # Chama a função de banco de dados para atualização
                    atualizar_terno(terno_id, nome, tamanho, cor, preco, imagem_path)
                    messagebox.showinfo("Sucesso", "Terno atualizado com sucesso!")
                    self.limpar_campos_terno()
                    self.carregar_ternos()
                except ValueError:
                    messagebox.showerror("Erro", "O preço deve ser um número válido.")
            else:
                messagebox.showerror("Erro", "Nome e Preço do terno não podem ser vazios.")
        else:
            messagebox.showerror("Erro", "Selecione um terno para atualizar.")

    def _deletar_terno(self):
        """
        Coleta o ID do terno selecionado na Treeview e o remove do banco de dados
        após uma confirmação do usuário.
        """
        selected_item = self.ternos_tree.focus()
        if selected_item:
            # ID do terno selecionado
            terno_id = self.ternos_tree.item(selected_item)['values'][0]
            # Pede confirmação antes de deletar
            if messagebox.askyesno("Confirmar Exclusão", "Tem certeza que deseja deletar este terno?"):
                # função de banco de dados para exclusão
                deletar_terno(terno_id)
                messagebox.showinfo("Sucesso", "Terno deletado com sucesso!")
                self.limpar_campos_terno()
                self.carregar_ternos()
        else:
            messagebox.showerror("Erro", "Selecione um terno para deletar.")

    def _carregar_terno_selecionado(self, event):
        """
        Manipulador de eventos para quando um item é selecionado na Treeview de ternos.
        Preenche os campos de entrada e exibe a imagem associada ao terno.

        Args:
            event: O evento de seleção do Treeview.
        """
        selected_item = self.ternos_tree.focus()
        if selected_item:
            # valores da linha selecionada
            values = self.ternos_tree.item(selected_item)['values']
            # Limpa e insere os valores nos campos de entrada
            self.terno_nome_entry.delete(0, tk.END)
            self.terno_nome_entry.insert(0, values[1]) # Nome
            self.terno_tamanho_entry.delete(0, tk.END)
            self.terno_tamanho_entry.insert(0, values[2]) # Tamanho
            self.terno_cor_entry.delete(0, tk.END)
            self.terno_cor_entry.insert(0, values[3]) # Cor
            self.terno_preco_entry.delete(0, tk.END)
            self.terno_preco_entry.insert(0, values[4]) # Preço
            self.terno_imagem_path_entry.delete(0, tk.END)
            self.terno_imagem_path_entry.insert(0, values[5]) # Caminho Imagem
            # Exibe a imagem usando o caminho salvo
            self._exibir_imagem(values[5], self.terno_image_label)

    def limpar_campos_terno(self):
        """
        Limpa o conteúdo de todos os campos de entrada e remove a imagem exibida
        na aba de ternos.
        """
        self.terno_nome_entry.delete(0, tk.END)
        self.terno_tamanho_entry.delete(0, tk.END)
        self.terno_cor_entry.delete(0, tk.END)
        self.terno_preco_entry.delete(0, tk.END)
        self.terno_imagem_path_entry.delete(0, tk.END)
        # Limpa a imagem exibida
        self.terno_image_label.config(image='')
        self.terno_image_label.image = None

    def carregar_ternos(self):
        """
        Limpa a Treeview de ternos e a preenche com os dados mais recentes
        recuperados do banco de dados.
        """
        # Remove todos os itens atuais da Treeview
        for item in self.ternos_tree.get_children():
            self.ternos_tree.delete(item)
        # Insere os novos dados
        for terno in selecionar_ternos():
            self.ternos_tree.insert('', tk.END, values=terno)

    def _exibir_imagem(self, path, label):
        """
        Carrega uma imagem a partir de um caminho de arquivo, redimensiona e a exibe
        em um widget Label do Tkinter.

        Args:
            path (str): Caminho completo para o arquivo de imagem.
            label (ttk.Label): O widget Label onde a imagem será exibida.
        """
        if os.path.exists(path):
            try:
                # Abre a imagem usando PIL (Pillow)
                img = Image.open(path)
                # Redimensiona a imagem para um tamanho fixo (150x150)
                img = img.resize((150, 150), Image.Resampling.LANCZOS)
                # Converte para o formato PhotoImage do Tkinter
                img_tk = ImageTk.PhotoImage(img)
                # Atualiza o Label com a nova imagem
                label.config(image=img_tk)
                # Mantém uma referência para evitar que a imagem seja coletada pelo garbage collector
                label.image = img_tk
            except Exception as e:
                # Trata erros ao carregar a imagem (ex: formato inválido)
                messagebox.showerror("Erro ao carregar imagem", f"Não foi possível carregar a imagem: {e}")
                label.config(image='')
                label.image = None
        else:
            # Se o caminho não existir, limpa o Label e exibe um aviso
            label.config(image='')
            label.image = None
            messagebox.showwarning("Imagem não encontrada", f"O arquivo de imagem não foi encontrado no caminho: {path}")

# --- Início da Aplicação --- #
if __name__ == "__main__":
    """
    Bloco principal de execução. Cria a janela raiz do Tkinter e inicia a aplicação.
    """
    root = tk.Tk()
    app = LojaNoivosApp(root)
    root.mainloop()
