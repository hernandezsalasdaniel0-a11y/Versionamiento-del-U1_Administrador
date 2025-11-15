import tkinter as tk

inventario = [
    ["Cámara rodada 26", 45, "$120"],
    ["Cadena reforzada", 22, "$180"],
    ["Freno V-Brake", 30, "$150"],
    ["Llanta MTB 29", 12, "$420"]
]

ventas = [
    ["Cámara rodada 26", 3, "$360"],
    ["Freno V-Brake", 1, "$150"],
    ["Cadena reforzada", 2, "$360"]
]

proveedores = [
    ["CicloPartes MX", "contacto@ciclomx.com", "550-103-2221"],
    ["BikeWorld Refacciones", "ventas@bikeworld.com", "554-887-3342"],
    ["RefaSport", "proveedores@refasport.com", "222-101-9921"]
]

reportes = [
    ["Ventas totales del mes", "$12,430"],
    ["Refacción más vendida", "Cámara rodada 26"],
    ["Stock más bajo", "Llanta MTB 29"],
    ["Proveedores activos", "3"]
]

def limpiar_centro():
    for widget in frame_central.winfo_children():
        widget.destroy()


def crear_subframe():
    """Crea un frame interno donde SÍ se puede usar grid() sin mezclar con pack()."""
    sub = tk.Frame(frame_central, bg="white")
    sub.pack(expand=True)
    return sub

def mostrar_menu_admin():
    limpiar_centro()
    tk.Label(frame_central, text="--- Panel del Administrador ---",
             font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    tk.Button(frame_central, text="📦 Inventario de Refacciones", font=("Arial", 12),
              width=30, bg="#e8e8e8", command=mostrar_inventario).pack(pady=10)

    tk.Button(frame_central, text="🛒 Ventas", font=("Arial", 12),
              width=30, bg="#e8e8e8", command=mostrar_ventas).pack(pady=10)

    tk.Button(frame_central, text="🚚 Proveedores", font=("Arial", 12),
              width=30, bg="#e8e8e8", command=mostrar_proveedores).pack(pady=10)

    tk.Button(frame_central, text="📊 Reportes", font=("Arial", 12),
              width=30, bg="#e8e8e8", command=mostrar_reportes).pack(pady=10)

def mostrar_inventario():
    limpiar_centro()
    tk.Label(frame_central, text="📦 Inventario de Refacciones",
             font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    tabla = crear_subframe()

    tk.Label(tabla, text="Producto", font=("Arial", 12, "bold"),
             bg="white").grid(row=0, column=0, padx=10)
    tk.Label(tabla, text="Cantidad", font=("Arial", 12, "bold"),
             bg="white").grid(row=0, column=1, padx=10)
    tk.Label(tabla, text="Precio", font=("Arial", 12, "bold"),
             bg="white").grid(row=0, column=2, padx=10)

    fila = 1
    for p, c, precio in inventario:
        tk.Label(tabla, text=p, bg="white").grid(row=fila, column=0)
        tk.Label(tabla, text=c, bg="white").grid(row=fila, column=1)
        tk.Label(tabla, text=precio, bg="white").grid(row=fila, column=2)
        fila += 1

    tk.Button(frame_central, text="Volver", bg="#e0e0e0",
              command=mostrar_menu_admin).pack(pady=20)


def mostrar_ventas():
    limpiar_centro()
    tk.Label(frame_central, text="🛒 Ventas",
             font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    tabla = crear_subframe()

    tk.Label(tabla, text="Producto", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=0)
    tk.Label(tabla, text="Cantidad", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=1)
    tk.Label(tabla, text="Total", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=2)

    fila = 1
    for prod, cant, total in ventas:
        tk.Label(tabla, text=prod, bg="white").grid(row=fila, column=0)
        tk.Label(tabla, text=cant, bg="white").grid(row=fila, column=1)
        tk.Label(tabla, text=total, bg="white").grid(row=fila, column=2)
        fila += 1

    tk.Button(frame_central, text="Volver", bg="#e0e0e0",
              command=mostrar_menu_admin).pack(pady=20)


def mostrar_proveedores():
    limpiar_centro()
    tk.Label(frame_central, text="🚚 Proveedores",
             font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    tabla = crear_subframe()

    tk.Label(tabla, text="Nombre", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=0)
    tk.Label(tabla, text="Correo", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=1)
    tk.Label(tabla, text="Teléfono", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=2)

    fila = 1
    for nom, correo, tel in proveedores:
        tk.Label(tabla, text=nom, bg="white").grid(row=fila, column=0)
        tk.Label(tabla, text=correo, bg="white").grid(row=fila, column=1)
        tk.Label(tabla, text=tel, bg="white").grid(row=fila, column=2)
        fila += 1

    tk.Button(frame_central, text="Volver", bg="#e0e0e0",
              command=mostrar_menu_admin).pack(pady=20)


def mostrar_reportes():
    limpiar_centro()
    tk.Label(frame_central, text="📊 Reportes",
             font=("Arial", 14, "bold"), bg="white").pack(pady=10)

    tabla = crear_subframe()

    tk.Label(tabla, text="Reporte", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=0)
    tk.Label(tabla, text="Resultado", font=("Arial", 12, "bold"), bg="white").grid(row=0, column=1)

    fila = 1
    for titulo, valor in reportes:
        tk.Label(tabla, text=titulo, bg="white").grid(row=fila, column=0)
        tk.Label(tabla, text=valor, bg="white").grid(row=fila, column=1)
        fila += 1

    tk.Button(frame_central, text="Volver", bg="#e0e0e0",
              command=mostrar_menu_admin).pack(pady=20)

ventana = tk.Tk()
ventana.title("SalasRefaction")
ventana.geometry("750x450")
ventana.configure(bg="white")

frame_superior = tk.Frame(ventana, bg="#f2f2f2", height=60)
frame_superior.pack(fill="x", side="top")

tk.Label(frame_superior, text="SR", font=("Arial Black", 18), bg="gray", fg="white",
         width=3, height=1).place(x=10, y=7)

tk.Label(frame_superior, text="SalasRefaction", font=("Segoe UI Black", 20, "bold"),
         bg="#f2f2f2", fg="#1a1a1a").place(x=70, y=4)

tk.Label(frame_superior, text="Sonrisas por nuestra calidad y seguridad",
         font=("Segoe UI", 11, "italic"), bg="#f2f2f2", fg="#444").place(x=75, y=38)

tk.Frame(ventana, bg="black", height=2).pack(fill="x")

frame_central = tk.Frame(ventana, bg="white")
frame_central.pack(fill="both", expand=True)

tk.Frame(ventana, bg="black", height=2).pack(fill="x", side="bottom")
frame_inferior = tk.Frame(ventana, bg="white", height=40)
frame_inferior.pack(fill="x", side="bottom")

tk.Label(frame_inferior, text="© 2025 SalasRefaction", font=("Arial", 10),
         bg="white").place(x=20, y=10)

tk.Button(frame_inferior, text="f", bg="#1877f2", fg="white",
          width=2, relief="flat").place(x=640, y=5)
tk.Button(frame_inferior, text="◎", bg="#E1306C", fg="white",
          width=2, relief="flat").place(x=680, y=5)
tk.Button(frame_inferior, text="☏", bg="#25D366", fg="white",
          width=2, relief="flat").place(x=720, y=5)

mostrar_menu_admin()
ventana.mainloop()
