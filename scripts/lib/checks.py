# scripts/lib/checks.py
# Проверки документации в staging (вместо тестовой сборки).
#   ОШИБКИ (блокируют обновление): похоже на секрет/ключ, файл не в UTF-8.
#   ПРЕДУПРЕЖДЕНИЯ (только в Telegram): битые относительные ссылки в .md,
#   нет START.md, есть изменения, но changelog.md не обновлён.
# В сообщениях показывается только имя файла и тип находки, сам секрет никогда.

import os
import posixpath
import re

SECRET_PATTERNS = {
    "токен Telegram-бота": re.compile(r"\b\d{8,11}:[A-Za-z0-9_-]{30,}"),
    "токен GitHub": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}\b"),
    "ключ Google API": re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"),
    "ключ AWS": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "ключ sk-…": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "JWT": re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    "приватный ключ": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
}
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
TEXT_EXT = (".md", ".txt", ".json", ".csv", ".yml", ".yaml")


def _read(path: str) -> str | None:
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (UnicodeDecodeError, OSError):
        return None


def run_checks(accepted: list[str], staging_dir: str) -> dict:
    errors: list[str] = []
    warnings: list[str] = []

    for name in accepted:
        if not name.lower().endswith(TEXT_EXT):
            continue
        text = _read(os.path.join(staging_dir, name))
        if text is None:
            errors.append(f"`{name}`: не читается как UTF-8")
            continue
        for label, rx in SECRET_PATTERNS.items():
            if rx.search(text):
                errors.append(f"`{name}`: похоже на секрет ({label})")

    # Ссылки проверяем во всех .md репозитория: новый файл мог сломать старые ссылки
    for root, dirs, files in os.walk(staging_dir):
        dirs[:] = [d for d in dirs if d not in (".git", ".github", "scripts")]
        for fn in files:
            if not fn.endswith(".md"):
                continue
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, staging_dir).replace(os.sep, "/")
            text = _read(full) or ""
            for target in LINK_RE.findall(text):
                if re.match(r"^(https?:|mailto:|tel:|#)", target):
                    continue
                path_part = target.split("#", 1)[0]
                if not path_part:
                    continue
                resolved = posixpath.normpath(posixpath.join(posixpath.dirname(rel), path_part))
                if not os.path.exists(os.path.join(staging_dir, resolved)):
                    warnings.append(f"битая ссылка в `{rel}`: {target}")

    if not os.path.exists(os.path.join(staging_dir, "START.md")):
        warnings.append("в репозитории нет START.md")
    content_changed = [n for n in accepted if n != "changelog.md" and not n.endswith(".gitkeep")]
    if content_changed and "changelog.md" not in accepted:
        warnings.append("файлы изменены, но changelog.md в архиве нет")

    summary = "\n".join(f"- {e}" for e in errors) if errors else "Проверки пройдены."
    return {"success": not errors, "errors": errors, "warnings": warnings[:15], "summary": summary}
