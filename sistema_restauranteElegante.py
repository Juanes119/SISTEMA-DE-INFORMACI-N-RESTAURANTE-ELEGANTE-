# =================================================================
# SISTEMA DE INFORMACIÓN "RESTAURANTE ELEGANTE" - MVP
# Desarrollado para: Gestión de Reservas, Mesas y Facturación
# =================================================================

class RestauranteElegante:
    def __init__(self):
        # Base de datos temporal
        self.reservas = []
        self.mesas_activas = {}
        # Catálogo de productos y precios
        self.menu = {
            "Cena Gourmet": 55000,
            "Vino Premium": 120000,
            "Postre de la Casa": 15000,
            "Agua Mineral": 5000,
            "Corte de Carne Angus": 85000
        }

    def registrar_reserva(self, cliente, fecha, personas):
        """Punto 1: Digitalizar Reservas"""
        reserva = {
            "cliente": cliente, 
            "fecha": fecha, 
            "personas": personas,
            "estado": "Confirmada"
        }
        self.reservas.append(reserva)
        print(f"[RESERVA] Confirmada para: {cliente} | Fecha: {fecha} | Personas: {personas}")
        return reserva

    def abrir_mesa(self, numero_mesa):
        """Punto 2: Atención en Mesa"""
        if numero_mesa not in self.mesas_activas:
            self.mesas_activas[numero_mesa] = []
            print(f"[SISTEMA] Mesa {numero_mesa} abierta y lista para pedidos.")
        else:
            print(f"[ALERTA] La mesa {numero_mesa} ya está ocupada.")

    def agregar_al_pedido(self, numero_mesa, producto):
        """Punto 2: Atención en Mesa (Comandas)"""
        if numero_mesa in self.mesas_activas:
            if producto in self.menu:
                self.mesas_activas[numero_mesa].append(producto)
                print(f"[PEDIDO] '{producto}' agregado a Mesa {numero_mesa}.")
            else:
                print(f"[ERROR] El producto '{producto}' no existe en el menú.")
        else:
            print(f"[ERROR] La mesa {numero_mesa} no ha sido abierta.")

    def generar_factura(self, numero_mesa):
        """Punto 3: Facturación"""
        if numero_mesa in self.mesas_activas:
            items = self.mesas_activas[numero_mesa]
            if not items:
                return "La mesa no tiene consumos registrados."
            
            total = sum(self.menu[item] for item in items)
            print("\n" + "="*30)
            print(f" FACTURA - MESA {numero_mesa} ")
            print("="*30)
            for item in items:
                print(f"{item.ljust(20)} ${self.menu[item]:,}")
            print("-" * 30)
            print(f"TOTAL A PAGAR:      ${total:,}")
            print("="*30 + "\n")
            
            # Liberar mesa después de facturar
            del self.mesas_activas[numero_mesa]
        else:
            print(f"[ERROR] No hay cuenta activa para la mesa {numero_mesa}.")

# --- BLOQUE DE PRUEBAS (EVIDENCIA) ---
if __name__ == "__main__":
    app = RestauranteElegante()
    
    # 1. Prueba de Reserva
    app.registrar_reserva("Carlos Mendoza", "2026-05-15 20:00", 2)
    
    # 2. Prueba de Atención
    app.abrir_mesa(10)
    app.agregar_al_pedido(10, "Corte de Carne Angus")
    app.agregar_al_pedido(10, "Vino Premium")
    app.agregar_al_pedido(10, "Postre de la Casa")
    
    # 3. Prueba de Facturación
    app.generar_factura(10)