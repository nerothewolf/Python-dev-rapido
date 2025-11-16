import tkinter as tk
from tkinter import ttk, messagebox
import database

# Funções de logica (CONTROLADOR)
# Funções da Aba Alunos

def carregar_alunos():
    """Limpa o Treeview de alunos e recarrega com dados do banco."""
    for i in tree_alunos.get_children():
        tree_alunos.delete(i)
    alunos = database.listar_alunos()
    for aluno in alunos:
        tree_alunos.insert("", "end", values=(
            aluno['MATRICULA'], 
            aluno['NOME'], 
            aluno['DT_NASCIMENTO']
        ))
    
    carregar_combobox_alunos()

def salvar_aluno():
    matricula = entry_matricula.get()
    nome = entry_nome_aluno.get()
    nascimento = entry_nascimento.get()

    if not matricula or not nome:
        messagebox.showerror("Erro", "Matrícula e Nome são obrigatórios.")
        return

    try:
        # Define se é Adição ou atualização
        if aluno_id_selecionado.get():
            database.atualizar_aluno(matricula, nome, nascimento)
            messagebox.showinfo("Sucesso", "Aluno atualizado com sucesso!")
        else:
            database.adicionar_aluno(matricula, nome, nascimento)
            messagebox.showinfo("Sucesso", "Aluno adicionado com sucesso!")
        
        limpar_form_aluno()
        carregar_alunos()
    except Exception as e:
        messagebox.showerror("Erro", f"Já existe um aluno com esta matrícula.\nDetalhe: {e}")

def limpar_form_aluno():
    """Limpa os campos do formulário de alunos."""
    aluno_id_selecionado.set("")
    entry_matricula.config(state='normal')
    entry_matricula.delete(0, tk.END)
    entry_nome_aluno.delete(0, tk.END)
    entry_nascimento.delete(0, tk.END)

def selecionar_aluno(event):

    try:
        selected_item = tree_alunos.selection()[0]
        valores = tree_alunos.item(selected_item, 'values')
        
        matricula = valores[0]
        nome = valores[1]
        nascimento = valores[2]
        limpar_form_aluno()
        aluno_id_selecionado.set(matricula)
        
        entry_matricula.insert(0, matricula)
        entry_matricula.config(state='readonly')
        entry_nome_aluno.insert(0, nome)
        entry_nascimento.insert(0, nascimento)
        
    except IndexError:
        pass

def deletar_aluno_da_lista():
    """Deleta o aluno selecionado no Treeview."""
    try:
        selected_item = tree_alunos.selection()[0]
        valores = tree_alunos.item(selected_item, 'values')
        matricula = valores[0]
        nome = valores[1]

        if messagebox.askyesno("Confirmar", f"Tem certeza que quer excluir o aluno {nome}?"):
            database.deletar_aluno(matricula)
            messagebox.showinfo("Sucesso", "Aluno excluído com sucesso.")
            carregar_alunos()
            limpar_form_aluno()
    except IndexError:
        messagebox.showerror("Erro", "Por favor, selecione um aluno na lista para excluir.")
    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível excluir o aluno.\nDetalhe: {e}")

# --- Funções da Aba Disciplinas

def carregar_disciplinas():
    """Limpa o Treeview de disciplinas e recarrega com dados do banco."""
    for i in tree_disciplinas.get_children():
        tree_disciplinas.delete(i)
    
    disciplinas = database.listar_disciplinas()
    for d in disciplinas:
        tree_disciplinas.insert("", "end", values=(
            d['ID'], d['NOME'], d['TURNO'], d['SALA'], d['PROFESSOR']
        ))
    
    carregar_combobox_disciplinas()

def salvar_disciplina():
    """Pega os dados do formulário e salva ou atualiza no banco."""
    nome = entry_nome_disciplina.get()
    turno = entry_turno.get()
    sala = entry_sala.get()
    professor = entry_professor.get()

    if not nome:
        messagebox.showerror("Erro", "Nome da disciplina é obrigatório.")
        return

    try:
        if disciplina_id_selecionada.get():
            id_disciplina = disciplina_id_selecionada.get()
            database.atualizar_disciplina(id_disciplina, nome, turno, sala, professor)
            messagebox.showinfo("Sucesso", "Disciplina atualizada com sucesso!")
        else:
            database.adicionar_disciplina(nome, turno, sala, professor)
            messagebox.showinfo("Sucesso", "Disciplina adicionada com sucesso!")
        
        limpar_formulario_disc()
        carregar_disciplinas()
    except Exception as e:
        messagebox.showerror("Erro", f"Já existe uma disciplina com este nome.\nDetalhe: {e}")

def limpar_formulario_disc():
    disciplina_id_selecionada.set("")
    entry_nome_disciplina.delete(0, tk.END)
    entry_turno.delete(0, tk.END)
    entry_sala.delete(0, tk.END)
    entry_professor.delete(0, tk.END)

def selecionar_disciplina(event):
    """Chamado quando uma disciplina é clicada. Preenche o formulário."""
    try:
        selected_item = tree_disciplinas.selection()[0]
        valores = tree_disciplinas.item(selected_item, 'values')
        
        id_disciplina = valores[0]
        nome = valores[1]
        turno = valores[2]
        sala = valores[3]
        professor = valores[4]

        limpar_formulario_disc()
        disciplina_id_selecionada.set(id_disciplina)
        
        entry_nome_disciplina.insert(0, nome)
        entry_turno.insert(0, turno)
        entry_sala.insert(0, sala)
        entry_professor.insert(0, professor)
        
    except IndexError:
        pass

def deletar_disciplina_da_lista():
    try:
        selected_item = tree_disciplinas.selection()[0]
        valores = tree_disciplinas.item(selected_item, 'values')
        id_disciplina = valores[0]
        nome = valores[1]

        if messagebox.askyesno("Confirmar", f"Tem certeza que quer excluir a disciplina {nome}?"):
            database.deletar_disciplina(id_disciplina)
            messagebox.showinfo("Sucesso", "Disciplina excluída com sucesso.")
            carregar_disciplinas()
            limpar_formulario_disc()
    except IndexError:
        messagebox.showerror("Erro", "Por favor, selecione uma disciplina na lista para excluir.")
    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível excluir. Verifique se há notas lançadas para ela.\nDetalhe: {e}")

# --- Funções da Aba Notas ---

def carregar_combobox_alunos():
    """Carrega o ComboBox de alunos com dados do DB."""
    alunos = database.listar_alunos()
    #dicionário "Nome do Aluno" -> "Matrícula"
    global map_alunos
    map_alunos = {aluno['NOME']: aluno['MATRICULA'] for aluno in alunos}
    combo_aluno_nota['values'] = list(map_alunos.keys())

def carregar_combobox_disciplinas():
    disciplinas = database.listar_disciplinas()
    #dicionário "Nome da Disciplina" -> "ID"
    global map_disciplinas
    map_disciplinas = {d['NOME']: d['ID'] for d in disciplinas}
    combo_disciplina_nota['values'] = list(map_disciplinas.keys())

def carregar_notas():
    for i in tree_notas.get_children():
        tree_notas.delete(i)
    
    notas = database.listar_notas_geral()
    for nota in notas:
        tree_notas.insert("", "end", values=(
            nota['nome_aluno'], 
            nota['nome_disciplina'], 
            nota['VALOR'],
            nota['MATRICULA'],
            nota['DISCIPLINA_ID']
        ))

def lancar_nova_nota():
    """Lança ou atualiza uma nota no banco de dados."""
    try:
        nome_aluno = combo_aluno_nota.get()
        nome_disciplina = combo_disciplina_nota.get()
        valor = entry_valor_nota.get()

        if not nome_aluno or not nome_disciplina or not valor:
            messagebox.showerror("Erro", "Todos os campos são obrigatórios.")
            return
        
        # Pega os IDs/Matrícula a partir dos nomes selecionados
        matricula = map_alunos[nome_aluno]
        id_disciplina = map_disciplinas[nome_disciplina]

        # Lança a nota (INSERT ou REPLACE)
        database.lancar_nota(matricula, id_disciplina, float(valor))
        
        messagebox.showinfo("Sucesso", "Nota lançada com sucesso!")
        entry_valor_nota.delete(0, tk.END)
        combo_aluno_nota.set("")
        combo_disciplina_nota.set("")
        
        carregar_notas()
        
    except ValueError:
        messagebox.showerror("Erro", "O valor da nota deve ser um número (ex: 7.5).")
    except KeyError:
        messagebox.showerror("Erro", "Aluno ou Disciplina inválido.")
    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível lançar a nota.\nDetalhe: {e}")

def deletar_nota_da_lista():
    """Deleta a nota selecionada no Treeview."""
    try:
        selected_item = tree_notas.selection()[0]
        valores = tree_notas.item(selected_item, 'values')
        
        nome_aluno = valores[0]
        nome_disciplina = valores[1]
        matricula = valores[3]
        id_disciplina = valores[4]

        if messagebox.askyesno("Confirmar", f"Tem certeza que quer excluir a nota de {nome_aluno} em {nome_disciplina}?"):
            database.deletar_nota(matricula, id_disciplina)
            messagebox.showinfo("Sucesso", "Nota excluída com sucesso.")
            carregar_notas()
    except IndexError:
        messagebox.showerror("Erro", "Por favor, selecione uma nota na lista para excluir.")
    except Exception as e:
        messagebox.showerror("Erro", f"Não foi possível excluir a nota.\nDetalhe: {e}")


# INICIALIZAÇÃO DO BANCO DE DADOS
database.criar_tabelas()

# INTERFACE GRÁFICA (VIEW)

#Janela Principal
window = tk.Tk()
window.title("Sistema de Gerenciamento Escolar")
window.geometry("900x600")
window.minsize(800, 500)

# Variáveis de controle (SALVAR OU EDITAR)
aluno_id_selecionado = tk.StringVar()
disciplina_id_selecionada = tk.StringVar()

map_alunos = {}
map_disciplinas = {}

#Abas (Notebook)
tabControl = ttk.Notebook(window)
style = ttk.Style()
style.configure("TNotebook.Tab", padding=[10, 5])

tab_alunos = ttk.Frame(tabControl, padding=10)
tab_disciplinas = ttk.Frame(tabControl, padding=10)
tab_notas = ttk.Frame(tabControl, padding=10)

tabControl.add(tab_alunos, text='Aluno')
tabControl.add(tab_disciplinas, text='Disciplina')
tabControl.add(tab_notas, text='Nota')

tabControl.pack(expand=1, fill="both")


# ABA "ALUNO"
frame_form_aluno = ttk.LabelFrame(tab_alunos, text="Formulário do Aluno", padding=15)
frame_form_aluno.pack(fill="x", padx=10, pady=10)

ttk.Label(frame_form_aluno, text="Matrícula:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_matricula = ttk.Entry(frame_form_aluno, width=30)
entry_matricula.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(frame_form_aluno, text="Nome:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_nome_aluno = ttk.Entry(frame_form_aluno, width=50)
entry_nome_aluno.grid(row=1, column=1, padx=5, pady=5, columnspan=2)

ttk.Label(frame_form_aluno, text="Dt. Nascimento:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
entry_nascimento = ttk.Entry(frame_form_aluno, width=20)
entry_nascimento.grid(row=0, column=3, padx=5, pady=5)

frame_botoes_aluno = ttk.Frame(frame_form_aluno)
frame_botoes_aluno.grid(row=2, column=0, columnspan=4, pady=10)

btn_salvar_aluno = ttk.Button(frame_botoes_aluno, text="Salvar", command=salvar_aluno)
btn_salvar_aluno.pack(side="left", padx=5)

btn_limpar_aluno = ttk.Button(frame_botoes_aluno, text="Limpar", command=limpar_form_aluno)
btn_limpar_aluno.pack(side="left", padx=5)


frame_lista_alunos = ttk.LabelFrame(tab_alunos, text="Alunos Cadastrados", padding=15)
frame_lista_alunos.pack(fill="both", expand=True, padx=10, pady=10)

cols_alunos = ('Matrícula', 'Nome', 'Nascimento')
tree_alunos = ttk.Treeview(frame_lista_alunos, columns=cols_alunos, show='headings')

for col in cols_alunos:
    tree_alunos.heading(col, text=col)
tree_alunos.column("Matrícula", width=100)
tree_alunos.column("Nome", width=300)
tree_alunos.column("Nascimento", width=100)

scrollbar_alunos = ttk.Scrollbar(frame_lista_alunos, orient="vertical", command=tree_alunos.yview)
tree_alunos.configure(yscrollcommand=scrollbar_alunos.set)
scrollbar_alunos.pack(side="right", fill="y")
tree_alunos.pack(fill="both", expand=True)

tree_alunos.bind("<<TreeviewSelect>>", selecionar_aluno)

btn_deletar_aluno = ttk.Button(frame_lista_alunos, text="Excluir Aluno Selecionado", command=deletar_aluno_da_lista)
btn_deletar_aluno.pack(pady=10)


# ABA "DISCIPLINA"

frame_form_disciplina = ttk.LabelFrame(tab_disciplinas, text="Formulário da Disciplina", padding=15)
frame_form_disciplina.pack(fill="x", padx=10, pady=10)

ttk.Label(frame_form_disciplina, text="Nome:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_nome_disciplina = ttk.Entry(frame_form_disciplina, width=40)
entry_nome_disciplina.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(frame_form_disciplina, text="Turno:").grid(row=0, column=2, padx=5, pady=5, sticky="w")
entry_turno = ttk.Entry(frame_form_disciplina, width=20)
entry_turno.grid(row=0, column=3, padx=5, pady=5)

ttk.Label(frame_form_disciplina, text="Sala:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_sala = ttk.Entry(frame_form_disciplina, width=20)
entry_sala.grid(row=1, column=1, padx=5, pady=5)

ttk.Label(frame_form_disciplina, text="Professor:").grid(row=1, column=2, padx=5, pady=5, sticky="w")
entry_professor = ttk.Entry(frame_form_disciplina, width=40)
entry_professor.grid(row=1, column=3, padx=5, pady=5)

#Frame dos Botões (Formulário)
frame_botoes_disciplina = ttk.Frame(frame_form_disciplina)
frame_botoes_disciplina.grid(row=2, column=0, columnspan=4, pady=10)

btn_salvar_disciplina = ttk.Button(frame_botoes_disciplina, text="Salvar", command=salvar_disciplina)
btn_salvar_disciplina.pack(side="left", padx=5)

btn_limpar_disciplina = ttk.Button(frame_botoes_disciplina, text="Limpar", command=limpar_formulario_disc)
btn_limpar_disciplina.pack(side="left", padx=5)

#Frame da Lista (Baixo)
frame_lista_disciplinas = ttk.LabelFrame(tab_disciplinas, text="Disciplinas Cadastradas", padding=15)
frame_lista_disciplinas.pack(fill="both", expand=True, padx=10, pady=10)

cols_disciplinas = ('ID', 'Nome', 'Turno', 'Sala', 'Professor')
tree_disciplinas = ttk.Treeview(frame_lista_disciplinas, columns=cols_disciplinas, show='headings')

for col in cols_disciplinas:
    tree_disciplinas.heading(col, text=col)
tree_disciplinas.column("ID", width=50)
tree_disciplinas.column("Nome", width=200)
tree_disciplinas.column("Professor", width=200)
tree_disciplinas.column("Turno", width=100)
tree_disciplinas.column("Sala", width=80)

scrollbar_disciplinas = ttk.Scrollbar(frame_lista_disciplinas, orient="vertical", command=tree_disciplinas.yview)
tree_disciplinas.configure(yscrollcommand=scrollbar_disciplinas.set)
scrollbar_disciplinas.pack(side="right", fill="y")
tree_disciplinas.pack(fill="both", expand=True)

tree_disciplinas.bind("<<TreeviewSelect>>", selecionar_disciplina)

btn_deletar_disciplina = ttk.Button(frame_lista_disciplinas, text="Excluir Disciplina Selecionada", command=deletar_disciplina_da_lista)
btn_deletar_disciplina.pack(pady=10)

# ABA "NOTA"
#Frame do Formulário (Cima)
frame_form_nota = ttk.LabelFrame(tab_notas, text="Lançamento de Notas", padding=15)
frame_form_nota.pack(fill="x", padx=10, pady=10)

ttk.Label(frame_form_nota, text="Aluno:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
combo_aluno_nota = ttk.Combobox(frame_form_nota, width=40, state="readonly")
combo_aluno_nota.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(frame_form_nota, text="Disciplina:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
combo_disciplina_nota = ttk.Combobox(frame_form_nota, width=40, state="readonly")
combo_disciplina_nota.grid(row=1, column=1, padx=5, pady=5)

ttk.Label(frame_form_nota, text="Nota (Valor):").grid(row=0, column=2, padx=5, pady=5, sticky="w")
entry_valor_nota = ttk.Entry(frame_form_nota, width=10)
entry_valor_nota.grid(row=0, column=3, padx=5, pady=5)

btn_lancar_nota = ttk.Button(frame_form_nota, text="Lançar Nota", command=lancar_nova_nota)
btn_lancar_nota.grid(row=1, column=3, padx=5, pady=5, sticky="e")

frame_lista_notas = ttk.LabelFrame(tab_notas, text="Notas Lançadas", padding=15)
frame_lista_notas.pack(fill="both", expand=True, padx=10, pady=10)

cols_notas = ('Aluno', 'Disciplina', 'Nota')
cols_notas_hidden = ('Aluno', 'Disciplina', 'Nota', 'Matricula', 'ID_Disciplina')

tree_notas = ttk.Treeview(frame_lista_notas, columns=cols_notas_hidden, displaycolumns=cols_notas, show='headings')

tree_notas.heading('Aluno', text='Aluno')
tree_notas.heading('Disciplina', text='Disciplina')
tree_notas.heading('Nota', text='Nota')

tree_notas.column("Aluno", width=300)
tree_notas.column("Disciplina", width=300)
tree_notas.column("Nota", width=80, anchor="center")

scrollbar_notas = ttk.Scrollbar(frame_lista_notas, orient="vertical", command=tree_notas.yview)
tree_notas.configure(yscrollcommand=scrollbar_notas.set)
scrollbar_notas.pack(side="right", fill="y")
tree_notas.pack(fill="both", expand=True)

btn_deletar_nota = ttk.Button(frame_lista_notas, text="Excluir Nota Selecionada", command=deletar_nota_da_lista)
btn_deletar_nota.pack(pady=10)


limpar_form_aluno()
limpar_formulario_disc()

carregar_alunos()
carregar_disciplinas()
carregar_notas()

window.mainloop()