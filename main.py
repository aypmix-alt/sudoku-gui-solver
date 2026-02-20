import tkinter as tk
from tkinter import messagebox

# Tablero inicial
tablero_inicial = [
    [7, 8, 0, 4, 0, 0, 1, 2, 0],
    [6, 0, 0, 0, 7, 5, 0, 0, 9],
    [0, 0, 0, 6, 0, 1, 0, 7, 8],
    [0, 0, 7, 0, 4, 0, 2, 6, 0],
    [0, 0, 1, 0, 5, 0, 9, 3, 0],
    [9, 0, 4, 0, 6, 0, 0, 0, 5],
    [0, 7, 0, 3, 0, 0, 0, 1, 2],
    [1, 2, 0, 0, 0, 7, 4, 0, 0],
    [0, 4, 9, 2, 0, 6, 0, 0, 7]
]

class SudokuApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver - Backtracking")
        self.entries = []

        self.frame = tk.Frame(root)
        self.frame.pack()

        for fila in range(9):
            fila_entries = []
            for col in range(9):
                entry = tk.Entry(
                    self.frame,
                    width=3,
                    font=("Arial", 18),
                    justify="center",
                    bd=2
                )
                entry.grid(row=fila, column=col, padx=1, pady=1)

                if tablero_inicial[fila][col] != 0:
                    entry.insert(0, str(tablero_inicial[fila][col]))
                    entry.config(state="disabled")

                fila_entries.append(entry)
            self.entries.append(fila_entries)

        botones = tk.Frame(root)
        botones.pack(pady=10)

        tk.Button(botones, text="Resolver", command=self.resolver).pack(side="left", padx=5)
        tk.Button(botones, text="Limpiar", command=self.limpiar).pack(side="left", padx=5)

    def obtener_tablero(self):
        tablero = []
        for fila in range(9):
            fila_datos = []
            for col in range(9):
                valor = self.entries[fila][col].get()
                if valor == "":
                    fila_datos.append(0)
                else:
                    fila_datos.append(int(valor))
            tablero.append(fila_datos)
        return tablero

    def actualizar_tablero(self, tablero):
        for fila in range(9):
            for col in range(9):
                self.entries[fila][col].config(state="normal")
                self.entries[fila][col].delete(0, tk.END)
                if tablero[fila][col] != 0:
                    self.entries[fila][col].insert(0, str(tablero[fila][col]))

    def es_valido(self, tablero, num, pos):
        for i in range(9):
            if tablero[pos[0]][i] == num and pos[1] != i:
                return False

        for i in range(9):
            if tablero[i][pos[1]] == num and pos[0] != i:
                return False

        caja_x = pos[1] // 3
        caja_y = pos[0] // 3

        for i in range(caja_y * 3, caja_y * 3 + 3):
            for j in range(caja_x * 3, caja_x * 3 + 3):
                if tablero[i][j] == num and (i, j) != pos:
                    return False

        return True

    def encontrar_vacio(self, tablero):
        for i in range(9):
            for j in range(9):
                if tablero[i][j] == 0:
                    return (i, j)
        return None

    def resolver_backtracking(self, tablero):
        vacio = self.encontrar_vacio(tablero)
        if not vacio:
            return True

        fila, col = vacio

        for num in range(1, 10):
            if self.es_valido(tablero, num, (fila, col)):
                tablero[fila][col] = num

                if self.resolver_backtracking(tablero):
                    return True

                tablero[fila][col] = 0

        return False

    def resolver(self):
        tablero = self.obtener_tablero()
        if self.resolver_backtracking(tablero):
            self.actualizar_tablero(tablero)
        else:
            messagebox.showerror("Error", "No se encontró solución")

    def limpiar(self):
        for fila in range(9):
            for col in range(9):
                self.entries[fila][col].config(state="normal")
                self.entries[fila][col].delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuApp(root)
    root.mainloop()