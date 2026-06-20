#!/usr/bin/env python3
import datetime
from pathlib import Path

LOG_PATH = Path(__file__).parent / "logs" / "LOGS_SINTOMAS.md"


def prompt_text(label, default=None):
    prompt = f"{label}" + (f" [{default}]" if default else "") + ": "
    answer = input(prompt).strip()
    return answer or (default or "")


def prompt_int(label, min_value, max_value, default=None):
    while True:
        prompt = f"{label} ({min_value}-{max_value})"
        if default is not None:
            prompt += f" [{default}]"
        prompt += ": "
        answer = input(prompt).strip()
        if not answer:
            if default is not None:
                return default
            print("Por favor ingresa un valor.")
            continue
        if not answer.isdigit():
            print("Debe ser un número entero.")
            continue
        value = int(answer)
        if value < min_value or value > max_value:
            print(f"El valor debe estar entre {min_value} y {max_value}.")
            continue
        return value


def today_date():
    return datetime.date.today().strftime("%d/%m/%Y")


def load_log_file():
    if not LOG_PATH.exists():
        raise FileNotFoundError(f"No se encontró el archivo de logs en {LOG_PATH}")
    return LOG_PATH.read_text(encoding="utf-8")


def append_entry(entry_text):
    with LOG_PATH.open("a", encoding="utf-8") as f:
        f.write("\n" + entry_text + "\n")


def build_entry(data):
    lines = [f"### {data['fecha']}", ""]
    lines.append("#### Métricas Principales")
    lines.append(f"- **Nivel de obstrucción/congestión nasal:** {data['congestion']}")
    lines.append(f"- **Calidad de entrada de aire al despertar:** {data['aire_despertar']}")
    lines.append(f"- **Capacidad funcional de brazos:** {data['flexiones']} flexiones")
    lines.append(f"- **Resistencia de marcha/carrera continua:** {data['cuadras']} cuadras")
    lines.append(f"- **Calidad de recuperación post-esfuerzo:** {data['recuperacion']}")
    lines.append("")
    lines.append("#### Estado Energético / Logs del Entramado Sutil")
    lines.append(f"- **Percepción del 4to Chakra (Corazón):** {data['chakra_4']}")
    lines.append(f"- **Percepción del 5to Chakra (Garganta):** {data['chakra_5']}")
    lines.append(f"- **Estado general del entramado energético:** {data['entrama']}")
    lines.append("")
    lines.append("#### Progreso subjetivo y filosofía")
    lines.append(f"- **Significado del día:** {data['significado']}")
    lines.append(f"- **Estado emocional y mental:** {data['emocion']}" )
    lines.append(f"- **Sensación de coherencia:** {data['coherencia']}")
    lines.append("")
    lines.append("#### Intervenciones Realizadas")
    lines.append(f"- **Terapia/API probada:** {data['terapia']}")
    lines.append(f"- **Tipo:** {data['tipo_terapia']}")
    lines.append(f"- **Duración:** {data['duracion']}")
    lines.append(f"- **Observaciones durante sesión:** {data['observaciones']}")
    lines.append("")
    lines.append("#### Efectos Post-Intervención")
    lines.append(f"- **Cambios inmediatos:** {data['cambios_inmediatos']}")
    lines.append(f"- **Cambios a las 24h:** {data['cambios_24h']}")
    lines.append(f"- **Efectos secundarios:** {data['efectos_secundarios']}")
    lines.append("")
    lines.append("#### Notas Adicionales")
    lines.append(f"- {data['notas']}")
    lines.append("---")
    return "\n".join(lines)


def generate_recommendations(data):
    recs = []
    if data['congestion'] >= 4:
        recs.append("Considera priorizar una limpieza nasal suave, hidratación y reposo respiratorio.")
    elif data['congestion'] == 3:
        recs.append("Observa la congestión y evita irritantes. Mantén la hidratación.")
    else:
        recs.append("La obstrucción está baja; continúa con la rutina de mantenimiento.")

    if data['flexiones'] <= 5:
        recs.append("Mantén la carga moderada en brazos y evita forzar las flexiones.")
    else:
        recs.append("La fuerza de tren superior se mantiene bien; considera un leve incremento gradual.")

    if data['cuadras'] <= 2:
        recs.append("Prefiere caminatas suaves con pausas antes de aumentar resistencia.")
    else:
        recs.append("Buen registro de resistencia; conserva la progresión cuidadosa.")

    if data['emocion'] <= -1:
        recs.append("¿Qué necesitas hoy para sentir más tranquilidad y coherencia?")
    elif data['emocion'] >= 1:
        recs.append("Aprovecha la claridad emocional para ajustar el plan con calma.")

    if data['coherencia'].strip() == "":
        recs.append("Registra si hay un punto de desconexión entre cuerpo, intención y práctica.")
    return recs


def main():
    print("=== Registro Diario de Salud - Prototipo CLI ===")

    try:
        load_log_file()
    except FileNotFoundError as exc:
        print(exc)
        return

    fecha = prompt_text("Fecha", today_date())

    data = {
        'fecha': fecha,
        'congestion': prompt_int("Nivel de obstrucción/congestión nasal", 1, 5, 3),
        'aire_despertar': prompt_text("Calidad de entrada de aire al despertar", "Aire fluido"),
        'flexiones': prompt_int("Capacidad funcional de brazos (flexiones)", 0, 20, 6),
        'cuadras': prompt_int("Resistencia de marcha/carrera continua (cuadras)", 0, 10, 2),
        'recuperacion': prompt_text("Calidad de recuperación post-esfuerzo", "Recuperación moderada"),
        'chakra_4': prompt_text("Percepción del 4to Chakra (Corazón)", "Libre / sensible"),
        'chakra_5': prompt_text("Percepción del 5to Chakra (Garganta)", "Flujo parcial"),
        'entrama': prompt_text("Estado general del entramado energético", "Flujo con bloqueos leves"),
        'significado': prompt_text("Significado del día", ""),
        'emocion': prompt_int("Estado emocional y mental", -2, 2, 0),
        'coherencia': prompt_text("Sensación de coherencia", ""),
        'terapia': prompt_text("Terapia/API probada", "No aplicó"),
        'tipo_terapia': prompt_text("Tipo de terapia", "No aplicó"),
        'duracion': prompt_text("Duración", ""),
        'observaciones': prompt_text("Observaciones durante sesión", ""),
        'cambios_inmediatos': prompt_text("Cambios inmediatos", ""),
        'cambios_24h': prompt_text("Cambios a las 24h", ""),
        'efectos_secundarios': prompt_text("Efectos secundarios", "Ninguno"),
        'notas': prompt_text("Notas adicionales", ""),
    }

    entry_text = build_entry(data)
    append_entry(entry_text)

    print("\nEntrada guardada en src/logs/LOGS_SINTOMAS.md")
    print("\nSugerencias y preguntas:")
    for idx, rec in enumerate(generate_recommendations(data), 1):
        print(f"{idx}. {rec}")

    print("\nGracias. Revisa el archivo de logs para confirmar la entrada.")


if __name__ == "__main__":
    main()
