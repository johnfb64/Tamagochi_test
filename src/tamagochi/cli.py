from tamagochi.models import Mascota


def mostrar_estado(mascota: Mascota) -> None:
  print(
      f"\n[{mascota.nombre}] "
      f"Hambre: {mascota.hambre} | "
      f"Energía: {mascota.energia} | "
      f"Felicidad: {mascota.felicidad}"
  )


def ejecutar_cli() -> None:
  nombre = input("Nombre de tu mascota: ").strip() or "Kuro"
  mascota = Mascota(nombre=nombre)

  while mascota.esta_viva:
    mostrar_estado(mascota)
    print("\n1. Alimentar  2. Dormir  3. Jugar  0. Salir")
    opcion = input("Elige una opción: ").strip()

    match opcion:
      case "1":
        mascota.alimentar()
      case "2":
        mascota.dormir()
      case "3":
        mascota.jugar()
      case "0":
        print("¡Hasta luego!")
        break
      case _:
        print("Opción no válida.")


if __name__ == "__main__":
  ejecutar_cli()
