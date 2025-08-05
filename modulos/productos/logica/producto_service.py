from fastapi import APIRouter, Request, HTTPException
from modulos.productos.acceso_datos.get_factory import obtener_fabrica
from modulos.productos.acceso_datos.producto_dto import ProductoDTO
from modulos.productos.notificaciones.observador import (
    PromocionNotificador,
    CategoriaEspecialNotificador
)
from modulos.productos.notificaciones.sujeto import ProductoSubject

dao = obtener_fabrica().crear_dao()
router = APIRouter()

sujeto = ProductoSubject()
sujeto.agregar_observador(PromocionNotificador())
sujeto.agregar_observador(CategoriaEspecialNotificador())

@router.post("/")
async def crear_producto(req: Request):
    data = await req.json()
    producto = ProductoDTO(
        nombre=data["nombre"],
        descripcion=data["descripcion"],
        precio=float(data["precio"]),
        categoria=data["categoria"]
    )
    dao.guardar(producto)
    sujeto.notificar(producto)
    return {"mensaje": "Producto almacenado correctamente."}

@router.get("/")
def obtener_productos():
    productos = dao.obtener_todos()
    return [p.__dict__ for p in productos]

@router.get("/{id}")
def obtener_producto(id: int):
    producto = dao.obtener_por_id(id)
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return producto.__dict__

@router.put("/{id}")
async def actualizar_producto(id: int, req: Request):
    data = await req.json()
    producto_actualizado = ProductoDTO(
        id=id,
        nombre=data["nombre"],
        descripcion=data["descripcion"],
        precio=float(data["precio"]),
        categoria=data["categoria"]
    )
    dao.actualizar(producto_actualizado)
    sujeto.notificar(producto_actualizado)
    return {"mensaje": "Producto actualizado correctamente."}

@router.delete("/{id}")
def eliminar_producto(id: int):
    dao.eliminar(id)
    return {"mensaje": "Producto eliminado correctamente."}
