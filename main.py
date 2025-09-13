from __future__ import annotations
from typing import List
from models import Cliente, Solicitud, TipoAtencion
from servicios import construir_pila_urgentes_extraccion, construir_cola_agenda, parse_fecha


def input_no_vacio(msg: str) -> str:
    s = input(msg).strip()
    while not s:
        print("No puede estar vacío.")
        s = input(msg).strip()
    return s


def leer_solicitudes() -> List[Solicitud]:
    print("=== Carga de solicitudes ===")
    while True:
        try:
            n = int(input("¿Cuántas solicitudes ingresará? ").strip())
            if n < 0:
                raise ValueError
            break
        except Exception:
            print("Ingrese un entero válido (>=0).")
    solicitudes: List[Solicitud] = []
    for i in range(n):
        print(f"--- Solicitud #{i + 1} ---")
        cedula = input_no_vacio("Cédula: ")
        nombre = input_no_vacio("Nombre: ")
        print("Tipo atención: 1) Limpieza  2) Calzas  3) Extracción  4) Diagnóstico")
        tmap = {"1": TipoAtencion.LIMPIEZA, "2": TipoAtencion.CALZAS, "3": TipoAtencion.EXTRACCION,
                "4": TipoAtencion.DIAGNOSTICO}
        t = None
        while t is None:
            t = tmap.get(input("Opción: ").strip())
            if t is None: print("Opción inválida.")
        pr = None
        while pr not in ("Normal", "Urgente"):
            pr = input("Prioridad (Normal/Urgente): ").strip().title()
            if pr not in ("Normal", "Urgente"):
                print("Debe ser Normal o Urgente.")
        while True:
            try:
                fecha = parse_fecha(input("Fecha (YYYY-MM-DD HH:MM): "))
                break
            except Exception as e:
                print(e)
        solicitudes.append(Solicitud(Cliente(cedula, nombre), t, pr, fecha))
    return solicitudes


def imprimir_tabla(solicitudes: List[Solicitud]) -> None:
    if not solicitudes:
        print("(sin registros)");
        return
    header = f"{'Cédula':<12} | {'Nombre':<18} | {'Atención':<11} | {'Prioridad':<8} | {'Fecha':<16}"
    print(header);
    print("-" * len(header))
    for s in solicitudes:
        ced, nom, ate, pri, fec = s.to_row()
        print(f"{ced:<12} | {nom:<18} | {ate:<11} | {pri:<8} | {fec:<16}")


def main():
    solicitudes = leer_solicitudes()
    while True:
        print("\n=== MENÚ ===")
        print("1) Ver PILA urgentes de extracción (tope = fecha más cercana)")
        print("2) Informe PILA (tope -> base)")
        print("3) Ver COLA agenda (orden por fecha)")
        print("4) Atender siguiente de la COLA")
        print("5) Cargar más solicitudes")
        print("0) Salir")
        op = input("Opción: ").strip()
        if op == "1":
            from pila import Pila
            pila = construir_pila_urgentes_extraccion(solicitudes)
            imprimir_tabla(list(pila))
        elif op == "2":
            pila = construir_pila_urgentes_extraccion(solicitudes)
            print("== Informe PILA ==");
            imprimir_tabla(list(pila))
        elif op == "3":
            cola = construir_cola_agenda(solicitudes)
            imprimir_tabla(list(cola))
        elif op == "4":
            cola = construir_cola_agenda(solicitudes)
            if len(cola) == 0:
                print("Cola vacía.")
            else:
                s = cola.dequeue()
                print("Atendiendo:");
                imprimir_tabla([s])
        elif op == "5":
            solicitudes += leer_solicitudes()
        elif op == "0":
            print("¡Hasta luego!");
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
