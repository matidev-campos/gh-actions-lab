import os
import random
from pathlib import Path

LINEUPS = {
    "chill": [
        "Mate tranquilo + lectura de documentación o libro",
        "Paseo por el parque y estiramientos",
        "Escuchar un álbum entero de principio a fin",
    ],
    "intense": [
        "Sesión de código enfocada + refactor de un módulo viejo",
        "Entrenamiento físico fuerte + armar un buen asadito",
        "Armar un laboratorio técnico y romper cosas a propósito",
    ],
}

TRIVIA = [
    (
        "¿Qué archivo de entorno usás dentro de un step para exportar variables a pasos siguientes en el mismo job?",
        "`$GITHUB_ENV` (escribiendo `CLAVE=valor`).",
    ),
    (
        "¿Qué archivo usás para agregar Markdown directamente a la pestaña Summary del workflow run?",
        "`$GITHUB_STEP_SUMMARY`.",
    ),
    (
        "¿Qué contexto de expresión te permite leer los parámetros enviados en un `workflow_dispatch`?",
        "`${{ inputs.<nombre_del_input> }}`.",
    ),
]


def main() -> None:
    mode = os.getenv("MODE", "chill").strip().lower()
    target_env = os.getenv("TARGET_ENV", "dev").strip()
    iterations_raw = os.getenv("ITERATIONS", "1").strip()

    try:
        iterations = max(1, int(iterations_raw))
    except ValueError:
        iterations = 1

    if mode == "fail-test":
        raise RuntimeError(
            f"Fallo controlado activado en MODE='fail-test' (target_env={target_env}). "
            "Ideal para probar logs, exit code != 0 y condicionales como failure()."
        )

    pool = LINEUPS.get(mode, LINEUPS["chill"])
    picks = random.sample(pool, k=min(iterations, len(pool)))
    question, answer = random.choice(TRIVIA)

    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    report_path = output_dir / "report.md"

    lines = [
        f"# Weekend Lineup (`mode={mode}`, `env={target_env}`)",
        "",
        "## Planes propuestos",
    ]
    for item in picks:
        lines.append(f"- {item}")

    lines.extend([
        "",
        "## Dev Trivia de GitHub Actions",
        f"**Pregunta:** {question}",
        "",
        "<details>",
        "<summary>Ver respuesta</summary>",
        "",
        answer,
        "",
        "</details>",
    ])

    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Reporte generado en {report_path}")


if __name__ == "__main__":
    main()
