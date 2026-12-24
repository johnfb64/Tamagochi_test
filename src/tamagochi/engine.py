from dataclasses import dataclass
import random

from tamagochi.models import Mascota


@dataclass
class ResultadoTurno:
    evento: str | None
    alerta_vida: str | None


def avanzar_turno(mascota: Mascota, rng: random.Random) -> ResultadoTurno:
    mascota.hambre = mascota._clamp(mascota.hambre + 5)
    mascota.energia = mascota._clamp(mascota.energia - 5)
    mascota.felicidad = mascota._clamp(mascota.felicidad - 5)

    evento: str | None = None
    if rng.random() < 0.25:
        if rng.choice([True, False]):
            mascota.felicidad = mascota._clamp(mascota.felicidad + 10)
            evento = f"{mascota.nombre} encontró un juguete viejo (+10 felicidad)."
        else:
            mascota.hambre = mascota._clamp(mascota.hambre - 10)
            evento = f"{mascota.nombre} rebuscó una migaja (-10 hambre)."

    alerta = mascota.actualizar_vida()
    return ResultadoTurno(evento=evento, alerta_vida=alerta)
