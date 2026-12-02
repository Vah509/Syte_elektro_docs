# scripts/lib/safe_zip.py
# Чтение и безопасная распаковка ZIP для репозитория документации.
# Принимаются только текстовые файлы нужных форматов и небольшого размера:
# репозиторий должен оставаться лёгким, а секреты и бинарники сюда не попадают.
# Не применяются: .git/, .github/ (токен GITHUB_TOKEN не может менять workflow),
# scripts/ и служебные папки автоматики, .env, пути с `..`.

import os
import posixpath
import shutil
import zipfile

BLOCKED_PREFIXES = (".git/", ".github/", "scripts/", "ai-updates/", "cleanup-requests/", "__MACOSX/")
ALLOWED_EXT = {".md", ".txt", ".json", ".csv", ".yml", ".yaml"}
MAX_FILE_BYTES = 500 * 1024  # 500 КБ на файл


def _reject_reason(name: str, size: int) -> str | None:
    if name.startswith("/") or (len(name) > 1 and name[1] == ":"):
        return "абсолютный путь"
    norm = posixpath.normpath(name)
    if norm == ".." or norm.startswith("../") or "/../" in f"/{norm}/":
        return "выход за пределы репозитория"
    for p in BLOCKED_PREFIXES:
        if norm.startswith(p):
            return f"защищённая папка {p}"
    base = posixpath.basename(norm)
    if base == ".DS_Store":
        return "мусор macOS"
    if base == ".env" or base.startswith(".env."):
        return "файл с секретами (.env)"
    if base == ".gitkeep":
        return None
    if posixpath.splitext(base)[1].lower() not in ALLOWED_EXT:
        return "недопустимый формат (разрешены .md .txt .json .csv .yml)"
    if size > MAX_FILE_BYTES:
        return f"файл больше {MAX_FILE_BYTES // 1024} КБ"
    return None


def inspect_archive(zip_path: str) -> tuple[list[str], list[str]]:
    """(принятые пути, отклонённые строки «путь: причина»)."""
    try:
        with zipfile.ZipFile(zip_path) as zf:
            entries = [(i.filename.replace("\\", "/"), i.file_size) for i in zf.infolist() if not i.is_dir()]
    except Exception as err:  # noqa: BLE001
        raise RuntimeError(f"Не удалось прочитать архив: {err}") from err

    accepted, rejected = [], []
    for name, size in entries:
        reason = _reject_reason(name, size)
        if reason:
            rejected.append(f"{name}: {reason}")
        else:
            accepted.append(posixpath.normpath(name))
    return accepted, rejected


def extract_accepted(zip_path: str, dest: str, accepted: list[str]) -> None:
    ok = set(accepted)
    with zipfile.ZipFile(zip_path) as zf:
        for info in zf.infolist():
            name = info.filename.replace("\\", "/")
            if info.is_dir() or posixpath.normpath(name) not in ok:
                continue
            target = os.path.join(dest, posixpath.normpath(name))
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with zf.open(info) as src, open(target, "wb") as dst:
                shutil.copyfileobj(src, dst)
