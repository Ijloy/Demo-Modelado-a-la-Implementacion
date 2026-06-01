import csv
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

clientes = []


def cargar_csv():
    global clientes

    ruta = filedialog.askopenfilename(
        title="Seleccionar CSV",
        filetypes=[("Archivos CSV", "*.csv")]
    )

    if not ruta:
        return

    clientes.clear()

    tabla.delete(*tabla.get_children())

    try:
        with open(ruta, newline='', encoding='utf-8') as archivo:
            lector = csv.DictReader(archivo)

            for fila in lector:
                try:
                    cliente = {
                        "id": int(fila["id"]),
                        "nombre": fila["nombre"],
                        "email": fila["email"],
                        "ciudad": fila["ciudad"],
                        "edad": int(fila["edad"])
                    }

                    clientes.append(cliente)

                except:
                    pass

        mostrar_clientes(clientes)

        lbl_total.config(
            text=f"Clientes cargados: {len(clientes)}"
        )

        messagebox.showinfo(
            "Éxito",
            "Archivo cargado correctamente"
        )

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


def mostrar_clientes(lista):

    tabla.delete(*tabla.get_children())

    for c in lista:
        tabla.insert(
            "",
            tk.END,
            values=(
                c["id"],
                c["nombre"],
                c["email"],
                c["ciudad"],
                c["edad"]
            )
        )


def buscar_id():

    try:
        id_buscar = int(txt_id.get())

        resultado = [
            c for c in clientes
            if c["id"] == id_buscar
        ]

        mostrar_clientes(resultado)

    except:
        messagebox.showwarning(
            "Aviso",
            "Ingrese un ID válido"
        )


def filtrar_ciudad():

    ciudad = txt_ciudad.get().strip()

    resultado = [
        c for c in clientes
        if c["ciudad"].lower() == ciudad.lower()
    ]

    mostrar_clientes(resultado)


def mostrar_todos():
    mostrar_clientes(clientes)


def ordenar_edad():

    ordenados = sorted(
        clientes,
        key=lambda x: x["edad"]
    )

    mostrar_clientes(ordenados)


# Ventana principal

root = tk.Tk()
root.title("Sistema de Gestión de Clientes")
root.geometry("900x600")

# Título

titulo = tk.Label(
    root,
    text="Sistema de Gestión de Clientes",
    font=("Arial", 16, "bold")
)

titulo.pack(pady=10)

# Botón cargar

btn_cargar = tk.Button(
    root,
    text="Cargar CSV",
    command=cargar_csv
)

btn_cargar.pack(pady=5)

# Estadísticas

lbl_total = tk.Label(
    root,
    text="Clientes cargados: 0"
)

lbl_total.pack(pady=5)

# Buscar ID

frame_id = tk.Frame(root)
frame_id.pack(pady=5)

tk.Label(
    frame_id,
    text="Buscar ID:"
).pack(side=tk.LEFT)

txt_id = tk.Entry(frame_id)
txt_id.pack(side=tk.LEFT, padx=5)

tk.Button(
    frame_id,
    text="Buscar",
    command=buscar_id
).pack(side=tk.LEFT)

# Ciudad

frame_ciudad = tk.Frame(root)
frame_ciudad.pack(pady=5)

tk.Label(
    frame_ciudad,
    text="Ciudad:"
).pack(side=tk.LEFT)

txt_ciudad = tk.Entry(frame_ciudad)
txt_ciudad.pack(side=tk.LEFT, padx=5)

tk.Button(
    frame_ciudad,
    text="Filtrar",
    command=filtrar_ciudad
).pack(side=tk.LEFT)

# Botones extras

frame_botones = tk.Frame(root)
frame_botones.pack(pady=10)

tk.Button(
    frame_botones,
    text="Mostrar Todos",
    command=mostrar_todos
).pack(side=tk.LEFT, padx=5)

tk.Button(
    frame_botones,
    text="Ordenar Edad",
    command=ordenar_edad
).pack(side=tk.LEFT, padx=5)

# Tabla

columnas = (
    "ID",
    "Nombre",
    "Email",
    "Ciudad",
    "Edad"
)

tabla = ttk.Treeview(
    root,
    columns=columnas,
    show="headings"
)

for col in columnas:
    tabla.heading(col, text=col)

tabla.pack(
    fill=tk.BOTH,
    expand=True,
    padx=10,
    pady=10
)

root.mainloop()