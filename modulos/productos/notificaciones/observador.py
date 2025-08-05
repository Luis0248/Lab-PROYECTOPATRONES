import logging
from abc import ABC, abstractmethod

# Configurar logging para guardar notificaciones en archivo
logging.basicConfig(
    filename="modulos/productos/logs/notificaciones.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Observador(ABC):
    @abstractmethod
    def actualizar(self, producto):
        pass

class PromocionNotificador(Observador):
    def actualizar(self, producto):
        mensaje = f"[Promoción] Producto '{producto.nombre}' con precio especial: ${producto.precio:.2f}"
        print(mensaje)
        logging.info(mensaje)

class CategoriaEspecialNotificador(Observador):
    def actualizar(self, producto):
        mensaje = f"[Categoría Especial] Nuevo producto en categoría '{producto.categoria}': {producto.nombre}"
        print(mensaje)
        logging.info(mensaje)
