from dataclasses import dataclass


@dataclass
class Mascota:
  nombre: str
  hambre: int = 50  # 0 = lleno, 100 = muriendo de hambre
  energia: int = 80  # 0 = agotado, 100 = lleno de energía
  felicidad: int = 70  # 0 = triste, 100 = feliz
  esta_viva: bool = True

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
    self.hambre = self._clamp(self.hambre + 20)
