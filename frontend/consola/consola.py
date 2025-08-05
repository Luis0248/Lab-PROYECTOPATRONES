import requests
import json

# === Configuración comentarios ===
with open("modulos/comentarios/configuracion/config.json") as f:
    config = json.load(f)

API_COMENTARIOS = config["api_base"]
ENDPOINTS = config["endpoints"]
API_PRODUCTOS = "http://localhost:8000/productos/"

# === Comentarios ===
def menu_comentarios():
    print("\n===== Menú Comentarios =====")
    print("1. Ingresar nuevo comentario")
    print("2. Listar comentarios")
    print("3. Obtener comentario por ID")
    print("4. Actualizar comentario")
    print("5. Eliminar comentario")
    print("6. Volver")

def ingresar_comentario():
    texto = input("Texto: ")
    email = input("Email: ")
    calificacion = input("Calificación (1-5): ")
    r = requests.post(f"{API_COMENTARIOS}{ENDPOINTS['create']}", json={
        "texto": texto,
        "usuario_email": email,
        "calificacion": int(calificacion)
    })
    print(r.json())

def listar_comentarios():
    r = requests.get(f"{API_COMENTARIOS}{ENDPOINTS['read_all']}")
    for c in r.json():
        print(c)

def obtener_comentario():
    id = input("ID del comentario: ")
    url = ENDPOINTS["read_one"].replace("{id}", id)
    r = requests.get(f"{API_COMENTARIOS}{url}")
    print(r.json() if r.status_code == 200 else "Comentario no encontrado.")

def actualizar_comentario():
    id = input("ID a actualizar: ")
    texto = input("Nuevo texto: ")
    email = input("Nuevo email: ")
    calificacion = input("Nueva calificación: ")
    url = ENDPOINTS["update"].replace("{id}", id)
    r = requests.put(f"{API_COMENTARIOS}{url}", json={
        "texto": texto,
        "usuario_email": email,
        "calificacion": int(calificacion)
    })
    print(r.json())

def eliminar_comentario():
    id = input("ID a eliminar: ")
    url = ENDPOINTS["delete"].replace("{id}", id)
    r = requests.delete(f"{API_COMENTARIOS}{url}")
    print(r.json())

# === Productos ===
def menu_productos():
    print("\n===== Menú Productos =====")
    print("1. Crear producto")
    print("2. Listar productos")
    print("3. Buscar por ID")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Volver")

def crear_producto():
    nombre = input("Nombre: ")
    descripcion = input("Descripción: ")
    precio = float(input("Precio: "))
    categoria = input("Categoría: ")
    r = requests.post(API_PRODUCTOS, json={
        "nombre": nombre,
        "descripcion": descripcion,
        "precio": precio,
        "categoria": categoria
    })
    print(r.json())

def listar_productos():
    r = requests.get(API_PRODUCTOS)
    for p in r.json():
        print(p)

def buscar_producto():
    id = input("ID del producto: ")
    r = requests.get(API_PRODUCTOS + id)
    print(r.json() if r.status_code == 200 else "Producto no encontrado.")

def actualizar_producto():
    id = input("ID a actualizar: ")
    nombre = input("Nuevo nombre: ")
    descripcion = input("Nueva descripción: ")
    precio = float(input("Nuevo precio: "))
    categoria = input("Nueva categoría: ")
    r = requests.put(API_PRODUCTOS + id, json={
        "nombre": nombre,
        "descripcion": descripcion,
        "precio": precio,
        "categoria": categoria
    })
    print(r.json())

def eliminar_producto():
    id = input("ID a eliminar: ")
    r = requests.delete(API_PRODUCTOS + id)
    print(r.json())

# === Menú Principal ===
def menu_principal():
    print("\n====== MENÚ PRINCIPAL ======")
    print("1. Gestionar Comentarios")
    print("2. Gestionar Productos")
    print("3. Salir")

if __name__ == "__main__":
    while True:
        menu_principal()
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            while True:
                menu_comentarios()
                op = input("Opción: ")
                if op == "1": ingresar_comentario()
                elif op == "2": listar_comentarios()
                elif op == "3": obtener_comentario()
                elif op == "4": actualizar_comentario()
                elif op == "5": eliminar_comentario()
                elif op == "6": break
                else: print("Opción inválida.")
        
        elif opcion == "2":
            while True:
                menu_productos()
                op = input("Opción: ")
                if op == "1": crear_producto()
                elif op == "2": listar_productos()
                elif op == "3": buscar_producto()
                elif op == "4": actualizar_producto()
                elif op == "5": eliminar_producto()
                elif op == "6": break
                else: print("Opción inválida.")

        elif opcion == "3":
            break
        else:
            print("Opción inválida.")
