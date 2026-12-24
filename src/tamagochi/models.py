from dataclasses import dataclass, field


@dataclass
class Mascota:
    nombre: str
    hambre: int = 50
    energia: int = 80
    felicidad: int = 70
    esta_viva: bool = True
    turnos_criticos: int = field(default=0, repr=False)

    @staticmethod
    def _clamp(valor: int) -> int:
        return max(0, min(100, valor))

    def alimentar(self) -> None:
        self.hambre = self._clamp(self.hambre - 20)

    def dormir(self) -> None:
        self.energia = self._clamp(self.energia + 20)

    def jugar(self) -> None:
        self.felicidad = self._clamp(self.felicidad + 20)
        self.energia = self._clamp(self.energia - 20)
        self.hambre = self._clamp(self.hambre - 20)

    def en_estado_critico(self) -> bool:
        return self.hambre >= 100 or self.energia <= 0

    def actualizar_vida(self) -> str | None:
        if not self.esta_viva:
            return None

        if self.en_estado_critico():
            self.turnos_criticos += 1
            if self.turnos_criticos > 1:
                self.esta_viva = False
                return f"{self.nombre} no resistió un segundo turno en estado crítico."
            return f"¡Alerta! {self.nombre} está en estado crítico: tienes 1 turno para salvarlo."

        self.turnos_criticos = 0
        return None
