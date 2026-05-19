from pathlib import Path
import shutil
import logging

# CAMINHO DO PROJETO
PROJETO = Path(__file__).resolve().parent
DOWNLOADS = Path.home() / "Downloads"

LOG_FILE = PROJETO / "organizador_downloads.log"

# LOG
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler()
    ]
)

# PASTA PADRÃO PARA SEM EXTENSÃO
PASTA_SEM_EXTENSAO = "Sem_extensao"

# FUNÇÕES
def garantir_nome_unico(destino: Path) -> Path:
    """Evita sobrescrever arquivos existentes."""
    if not destino.exists():
        return destino

    contador = 1
    novo_destino = destino

    while novo_destino.exists():
        novo_destino = destino.with_name(
            f"{destino.stem} ({contador}){destino.suffix}"
        )
        contador += 1

    return novo_destino


def obter_pasta_por_extensao(extensao: str) -> str:
    """
    Gera nome de pasta automaticamente baseado na extensão.
    Ex: .pdf -> PDFs, .jpg -> JPGs
    """
    if not extensao:
        return PASTA_SEM_EXTENSAO

    return f"{extensao[1:].upper()}s"


def mover_arquivo(arquivo: Path):
    try:
        extensao = arquivo.suffix.lower()

        nome_pasta = obter_pasta_por_extensao(extensao)
        pasta_destino = DOWNLOADS / nome_pasta
        pasta_destino.mkdir(exist_ok=True)

        destino_final = garantir_nome_unico(pasta_destino / arquivo.name)

        shutil.move(str(arquivo), str(destino_final))

        logging.info(f"Movido: {arquivo.name} -> {nome_pasta}/")

    except PermissionError:
        logging.error(f"Sem permissão: {arquivo.name}")

    except Exception as e:
        logging.exception(f"Erro ao mover {arquivo.name}: {e}")


def organizar_downloads():
    if not DOWNLOADS.exists():
        logging.error("Pasta Downloads não encontrada.")
        return

    logging.info("Iniciando organização...")

    for item in DOWNLOADS.iterdir():
        if item.is_file():
            mover_arquivo(item)

    logging.info("Finalizado.")

# EXECUÇÃO
if __name__ == "__main__":
    organizar_downloads()