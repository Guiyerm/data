"""Git: ramas, integración y checklist. Implementación propia de una práctica de BigDataStack."""

from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from urllib.parse import urlparse


def git(ruta, *argumentos, verificar=True):
    return run(["git", *argumentos], cwd=ruta, text=True,
               capture_output=True, check=verificar)


def preparar(ruta):
    ruta.mkdir()
    git(ruta, "init", "-q", "-b", "main")
    git(ruta, "config", "user.name", "Práctica Git")
    git(ruta, "config", "user.email", "practica@example.invalid")
    git(ruta, "config", "commit.gpgsign", "false")
    git(ruta, "config", "core.autocrlf", "false")
    guardar(ruta, "README.md", "# Datos\n", "chore: iniciar práctica")


def guardar(ruta, nombre, contenido, mensaje):
    (ruta / nombre).write_text(contenido, encoding="utf-8")
    git(ruta, "add", "--", nombre)
    git(ruta, "commit", "-qm", mensaje)


def secuencia(raiz):
    ruta = raiz / "pipeline-clientes"
    preparar(ruta)
    remoto = raiz / "remoto.git"
    git(raiz, "init", "-q", "--bare", "-b", "main", str(remoto))
    git(ruta, "remote", "add", "origin", str(remoto))
    git(ruta, "push", "-u", "origin", "main")
    ramas = [("feature/segmentacion", "segmentacion.py"), ("feature/exportar", "exportar.py")]
    for rama, fichero in ramas:
        git(ruta, "switch", "-qc", rama, "main")
        guardar(ruta, fichero, f'# {rama}\n', f"feat: agregar {fichero}")
        git(ruta, "push", "-u", "origin", rama)
        git(ruta, "switch", "-q", "main")
        git(ruta, "merge", "--ff-only", rama)
        git(ruta, "push", "origin", "main")
    for rama, _ in ramas:
        git(ruta, "branch", "-d", rama)
        git(ruta, "push", "origin", "--delete", rama)
    assert git(ruta, "rev-list", "--count", "main").stdout.strip() == "3"
    assert git(ruta, "for-each-ref", "--format=%(refname:short)", "refs/heads").stdout.split() == ["main"]
    assert git(ruta, "ls-remote", "--heads", "origin").stdout.split()[-1] == "refs/heads/main"


def paralelo(raiz):
    ruta = raiz / "freshdata-sim"
    preparar(ruta)
    for rama, fichero in [("feature/filtros", "filtros.py"), ("fix/encoding", "encoding.py")]:
        git(ruta, "switch", "-qc", rama, "main")
        guardar(ruta, fichero, f'# {rama}\n', f"feat: agregar {fichero}")
    git(ruta, "switch", "-q", "main")
    git(ruta, "merge", "--ff-only", "feature/filtros")
    git(ruta, "merge", "-m", "Integrar corrección de codificación", "fix/encoding")
    git(ruta, "branch", "-d", "feature/filtros", "fix/encoding")
    assert git(ruta, "rev-list", "--count", "main").stdout.strip() == "4"
    assert git(ruta, "rev-list", "--count", "--merges", "main").stdout.strip() == "1"
    assert git(ruta, "for-each-ref", "--format=%(refname:short)", "refs/heads").stdout.split() == ["main"]
    return git(ruta, "log", "--graph", "--format=%s").stdout.strip()


def checklist(url):
    repo = urlparse(url).path.rstrip("/").rsplit("/", 1)[-1].removesuffix(".git")
    if not repo:
        raise ValueError("Falta el nombre del repositorio")
    return [
        f"Clonar el repositorio: git clone {url}",
        f"Entrar a la carpeta: cd {repo}",
        "Leer README y preparar el entorno del proyecto",
        "Actualizar main y crear una rama para el cambio",
        "Ejecutar las pruebas y revisar el diff antes de guardar",
        "Subir la rama y pedir revisión en un pull request",
    ]


def demostrar_practica():
    with TemporaryDirectory() as carpeta:
        raiz = Path(carpeta)
        secuencia(raiz)
        historial = paralelo(raiz)
        assert "Integrar corrección" in historial and "encoding.py" in historial
        print(historial)

    pasos = checklist("https://example.invalid/equipo/pipeline-datos.git")
    assert len(pasos) == 6 and pasos[1] == "Entrar a la carpeta: cd pipeline-datos"
    for numero, paso in enumerate(pasos, 1):
        print(f"{numero}. {paso}")


if __name__ == "__main__":
    demostrar_practica()
