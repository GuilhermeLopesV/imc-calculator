import tkinter as tk
from tkinter import messagebox
from features import bmi_calculator


class IMCApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de IMC")
        self.root.geometry("450x520")
        self.root.resizable(False, False)
        self.root.configure(bg="#F3F4F6")

        self.criar_interface()

    def criar_interface(self):
        # Cabeçalho
        header = tk.Frame(self.root, bg="#2563EB")
        header.pack(fill="x")

        tk.Label(
            header,
            text="Calculadora de IMC",
            font=("Arial", 20, "bold"),
            bg="#2563EB",
            fg="white"
        ).pack(pady=(15, 3))

        tk.Label(
            header,
            text="Descubra seu Índice de Massa Corporal",
            font=("Arial", 10),
            bg="#2563EB",
            fg="white"
        ).pack(pady=(0, 10))

        # Área principal
        content = tk.Frame(self.root, bg="#F3F4F6", padx=30, pady=10)
        content.pack(fill="both", expand=True)

        self.nome = self.criar_campo(content, "Nome:")
        self.altura = self.criar_campo(
            content, "Altura em metros (ex.: 1.75):"
        )
        self.peso = self.criar_campo(
            content, "Peso em kg (ex.: 75.5):"
        )

        # Botão calcular
        tk.Button(
            content,
            text="Calcular IMC",
            command=self.calcular,
            font=("Arial", 11, "bold"),
            bg="#2563EB",
            fg="white",
            activebackground="#1D4ED8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            pady=8
        ).pack(fill="x", pady=(12, 6))

        # Botão limpar
        tk.Button(
            content,
            text="Limpar campos",
            command=self.limpar,
            font=("Arial", 10),
            bg="#E5E7EB",
            fg="#111827",
            relief="flat",
            cursor="hand2",
            pady=6
        ).pack(fill="x")

        # Área exclusiva para o resultado
        resultado_frame = tk.Frame(
            content,
            bg="white",
            padx=10,
            pady=10
        )
        resultado_frame.pack(fill="x", pady=(12, 0))

        self.resultado = tk.Label(
            resultado_frame,
            text="Preencha os campos para começar.",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#374151",
            wraplength=330,
            justify="center",
            height=3
        )
        self.resultado.pack(fill="x")

    def criar_campo(self, parent, texto):
        tk.Label(
            parent,
            text=texto,
            font=("Arial", 10, "bold"),
            bg="#F3F4F6",
            fg="#111827",
            anchor="w"
        ).pack(fill="x", pady=(8, 5))

        campo = tk.Entry(
            parent,
            font=("Arial", 11),
            relief="solid",
            bd=1
        )
        campo.pack(fill="x", ipady=7)

        return campo

    def calcular(self):
        nome = self.nome.get().strip()
        altura_texto = self.altura.get().strip().replace(",", ".")
        peso_texto = self.peso.get().strip().replace(",", ".")

        if not nome or not altura_texto or not peso_texto:
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos."
            )
            return

        try:
            altura = float(altura_texto)
            peso = float(peso_texto)

            if altura <= 0 or peso <= 0:
                messagebox.showwarning(
                    "Valores inválidos",
                    "Altura e peso devem ser maiores que zero."
                )
                return

            if not altura < 3 or not peso < 700:
                messagebox.showwarning(
                    "Valores inválidos",
                    "Confira os valores de altura e peso informados."
                )
                return

            imc = peso / (altura ** 2)
            classificacao = bmi_calculator(imc, nome.title())

            self.resultado.config(
                text=f"Seu IMC: {imc:.2f}\n\n{classificacao}",
                fg="#166534"
            )

        except ValueError:
            messagebox.showerror(
                "Erro",
                "Digite uma altura e um peso válidos."
            )

    def limpar(self):
        self.nome.delete(0, tk.END)
        self.altura.delete(0, tk.END)
        self.peso.delete(0, tk.END)

        self.resultado.config(
            text="Preencha os campos para começar.",
            fg="#374151"
        )

        self.nome.focus()


if __name__ == "__main__":
    root = tk.Tk()
    app = IMCApp(root)
    root.mainloop()
