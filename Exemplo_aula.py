import tkinter as tk

def mostrar_texto():
    texto = entrada.get()
    label_resultado.config(text=f"Você digitou: {texto}")

janela = tk.Tk()
janela.title("Exemplo Tkinter")
janela.geometry("300x200")

label = tk.Label(janela, text="Digite algo:")
label.pack(pady=5)

entrada = tk.Entry(janela, width=30)
entrada.pack(pady=5)

botao = tk.Button(janela, text="Mostrar", command=mostrar_texto)
botao.pack(pady=10)

label_resultado = tk.Label(janela, text="")
label_resultado.pack(pady=5)

janela.mainloop()
