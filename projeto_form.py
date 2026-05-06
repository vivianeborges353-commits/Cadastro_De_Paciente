from tkinter import *
from tkinter import ttk
from tkinter import messagebox

janela= Tk()
janela.title("Cadastro de Pacientes")
janela.geometry("700x400")

abas = ttk.Notebook(janela)
abas.pack(fill="both", expand=True)

aba1 = Frame(abas)
abas.add(aba1, text="Cadastro")

aba2 = Frame(abas)
abas.add(aba2, text="Pacientes Cadastrados")

def cadastrar():
   Nome_completo= entry_Nome.get()
   cpf=entry_cpf.get()
   Data_de_Nascimento=entry_datadenascimento.get()
   Telefone=entry_telefone.get()
   Email=entry_email.get()
   Convenio_Sus=entry_conveniosus.get()
   Contato_de_emergencia=entry_contato.get()

   if Nome_completo =="" or cpf =="" or Data_de_Nascimento == "" or Telefone == ""or Email==""or Convenio_Sus==""or Contato_de_emergencia=="":
    messagebox.showwarning("erro","preencha todosos campos!")
   else:
       tabela.insert("",END, values=(Nome_completo, Telefone, Email, Contato_de_emergencia,Convenio_Sus,cpf,Data_de_Nascimento))
       entry_Nome.delete(0,END)
       entry_telefone.delete(0,END)
       entry_email.delete(0,END)
       entry_contato.delete(0,END)
       entry_cpf.delete(0,END)
       entry_conveniosus.delete(0,END)
       entry_datadenascimento.delete(0,END)
       

       messagebox.showinfo("Suceso","Cliente Cadastrado")

### aba cadastro
Label(aba1, text="Nome").pack(pady=5)
entry_Nome = Entry(aba1, width=40)
entry_Nome.pack()

Label(aba1, text="CPF").pack(pady=5)
entry_cpf = Entry(aba1, width=40)
entry_cpf.pack()



Label(aba1, text="Telefone").pack(pady=5)
entry_telefone = Entry(aba1, width=40)
entry_telefone.pack()

Label(aba1, text="Email").pack(pady=5)
entry_email = Entry(aba1, width=40)
entry_email.pack()

Label(aba1, text="contato de emergencia").pack(pady=5)
entry_contato = Entry(aba1, width=40)
entry_contato.pack()

Label(aba1, text="convevio sus").pack(pady=5)
entry_conveniosus = Entry(aba1, width=40)
entry_conveniosus.pack()

Label(aba1, text="data de nascimento").pack(pady=5)
entry_datadenascimento = Entry(aba1, width=40)
entry_datadenascimento.pack()

Button(
    aba1,
    text="Cadastrar",
    bg="green",
    fg="white",
    width=20,
    command=cadastrar
).pack(pady=20)

####aba tabela
colunas = ("Nome ","cpf","Telefone","data de nascimento","Email","convenio sus","Contato de emergencia")

tabela=ttk.Treeview(
    aba2,
    columns=colunas,
    show="headings"

)
for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=150)

tabela.pack(fill="both", expand=True, pady=20)

janela.mainloop()

