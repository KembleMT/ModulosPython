from dataclasses import dataclass
from pydantic import BaseModel


# DATACLASS: Order
@dataclass
class Order:
    id: int
    precio_unitario: float
    cantidad: int

    @property
    def total(self) -> float:
        return self.precio_unitario * self.cantidad

    def __lt__(self, other: "Order") -> bool:
        return self.total < other.total


# MODELOS PYDANTIC
class OrderIn(BaseModel):
    id: int
    precio_unitario: float
    cantidad: int


class OrderOut(BaseModel):
    id: int
    total: float


# CONVERSIÓN
def convertir_a_order(order_in: OrderIn) -> Order:
    return Order(
        id=order_in.id,
        precio_unitario=order_in.precio_unitario,
        cantidad=order_in.cantidad,
    )


# MAIN
def main():
    # Entrada (simula request)
    datos = {"id": 1, "precio_unitario": 100.0, "cantidad": 3}

    order_in = OrderIn(**datos)
    order = convertir_a_order(order_in)

    print("Total de la orden:", order.total)

    # Comparación
    order2 = Order(2, 50.0, 2)
    print("Order 1 es menor que Order 2:", order < order2)

    # Salida (simula response)
    order_out = OrderOut(id=order.id, total=order.total)
    print(order_out)


if __name__ == "__main__":
    main()
