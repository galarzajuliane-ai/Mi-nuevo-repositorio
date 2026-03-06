#!/usr/bin/env python3
"""Calculadora base de materiales de construcción a partir de cómputos métricos."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class Item:
    nombre: str
    unidad: str


# Consumos aproximados por m² (valores orientativos).
MUROS: Dict[str, Dict[Item, float]] = {
    "ladrillo_hueco_12": {
        Item("Ladrillos huecos 12 cm", "un"): 16.0,
        Item("Mortero de asiento", "m3"): 0.020,
        Item("Cemento", "kg"): 4.0,
        Item("Cal hidratada", "kg"): 3.5,
        Item("Arena mediana", "m3"): 0.018,
    },
    "ladrillo_hueco_18": {
        Item("Ladrillos huecos 18 cm", "un"): 16.0,
        Item("Mortero de asiento", "m3"): 0.028,
        Item("Cemento", "kg"): 5.5,
        Item("Cal hidratada", "kg"): 4.5,
        Item("Arena mediana", "m3"): 0.025,
    },
    "bloque_hormigon_19": {
        Item("Bloques de hormigón 19 cm", "un"): 12.5,
        Item("Mortero de asiento", "m3"): 0.015,
        Item("Cemento", "kg"): 5.0,
        Item("Arena mediana", "m3"): 0.014,
    },
}

OTRAS_PARTIDAS: Dict[str, Dict[Item, float]] = {
    "revoque_cal": {
        Item("Mortero de revoque", "m3"): 0.025,
        Item("Cemento", "kg"): 3.5,
        Item("Cal hidratada", "kg"): 7.0,
        Item("Arena fina", "m3"): 0.022,
    },
    "azotado_hidrofugo": {
        Item("Mortero hidrófugo", "m3"): 0.008,
        Item("Cemento", "kg"): 4.0,
        Item("Arena fina", "m3"): 0.007,
        Item("Aditivo hidrófugo", "kg"): 0.25,
    },
    "contrapiso": {
        Item("Hormigón de cascote", "m3"): 0.10,
        Item("Cemento", "kg"): 12.0,
        Item("Arena gruesa", "m3"): 0.045,
        Item("Cascote/Piedra", "m3"): 0.070,
    },
    "carpeta": {
        Item("Mortero de carpeta", "m3"): 0.020,
        Item("Cemento", "kg"): 8.0,
        Item("Arena fina", "m3"): 0.018,
    },
}


def pedir_numero(texto: str) -> float:
    while True:
        bruto = input(texto).strip().replace(",", ".")
        if bruto == "":
            return 0.0
        try:
            valor = float(bruto)
            if valor < 0:
                raise ValueError
            return valor
        except ValueError:
            print("  ⚠️ Ingresá un número válido mayor o igual a 0.")


def acumular_materiales(acumulado: Dict[Item, float], consumo: Dict[Item, float], area: float) -> None:
    if area == 0:
        return
    for item, consumo_m2 in consumo.items():
        acumulado[item] = acumulado.get(item, 0.0) + consumo_m2 * area


def imprimir_resultado(materiales: Dict[Item, float]) -> None:
    print("\n=== RESUMEN ESTIMADO DE MATERIALES ===")
    if not materiales:
        print("No se cargaron partidas.")
        return

    ordenado = sorted(materiales.items(), key=lambda x: (x[0].nombre, x[0].unidad))
    for item, total in ordenado:
        print(f"- {item.nombre:<30} {total:>10.2f} {item.unidad}")

    print("\nNota: son consumos orientativos. Verificá siempre con dirección técnica.")


def main() -> None:
    print("Calculadora de materiales (estimación por m²)\n")
    print("Cargá superficie en m². Si no aplica, presioná Enter.\n")

    materiales: Dict[Item, float] = {}

    print("--- MUROS ---")
    for clave, consumo in MUROS.items():
        nombre = clave.replace("_", " ")
        area = pedir_numero(f"m² de {nombre}: ")
        acumular_materiales(materiales, consumo, area)

    print("\n--- OTRAS PARTIDAS ---")
    etiquetas = {
        "revoque_cal": "revoque a la cal",
        "azotado_hidrofugo": "azotado hidrófugo",
        "contrapiso": "contrapiso",
        "carpeta": "carpeta",
    }
    for clave, consumo in OTRAS_PARTIDAS.items():
        area = pedir_numero(f"m² de {etiquetas[clave]}: ")
        acumular_materiales(materiales, consumo, area)

    imprimir_resultado(materiales)


if __name__ == "__main__":
    main()
