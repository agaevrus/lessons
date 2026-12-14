import requests
import re
import os
import time
from datetime import datetime
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

# ==========================================
# НАСТРОЙКИ (замените на свои значения)
# ==========================================
API_URL = "https://api.itsm.mos.ru/v1"
API_TOKEN = "nDfwrNMFPwfG7zuq4YocQtr7V6Yo1ijQgUHWOcEk4MVh7aQ9Un1DKTCI5qTbnKUQ0f7EWRc1R5ue863BA6Mi2AltRZOgOgtcjFRlOkURWuPWfGl9"
ACCOUNT_ID = "mos"
INPUT_FILE = "requests.txt"  # Имя файла с номерами запросов

DEFAULT_NORM_MINUTES = 60  # Значение по умолчанию (если в API нет норматива)

REQUEST_DELAY = 1.1  # Пауза между запросами (в секундах)
MAX_RETRIES = 5      # Максимальное количество попыток при ошибке 429

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "account": ACCOUNT_ID,
    "Content-Type": "application/json"
}


def format_value(val):
    if val is None:
        return "пусто"
    if isinstance(val, dict):
        return str(val.get("name") or val.get("display_name") or val.get("id") or str(val))
    if isinstance(val, list):
        return ", ".join([format_value(v) for v in val])
    return str(val)


def format_changes(changes):
    lines = []
    for field, value in changes.items():
        if field == "custom_fields" and isinstance(value, list):
            old_val = value[0] if len(value) > 0 else None
            new_val = value[1] if len(value) > 1 else None
            if isinstance(old_val, list) and isinstance(new_val, list):
                old_dict = {item['id']: item.get('value') for item in old_val if isinstance(item, dict)}
                new_dict = {item['id']: item.get('value') for item in new_val if isinstance(item, dict)}
                changed_fields = []
                for key in set(old_dict.keys()) | set(new_dict.keys()):
                    old_v = old_dict.get(key)
                    new_v = new_dict.get(key)
                    if old_v != new_v:
                        changed_fields.append(f"  • {key}: '{format_value(old_v)}' → '{format_value(new_v)}'")
                if changed_fields:
                    lines.append(f"Поле 'custom_fields':\n" + "\n".join(changed_fields))
            else:
                lines.append(f"Поле '{field}': {format_value(old_val)} → {format_value(new_val)}")
        elif field == "custom_data" and isinstance(value, list):
            old_val = value[0] if len(value) > 0 else {}
            new_val = value[1] if len(value) > 1 else {}
            if isinstance(old_val, dict) and isinstance(new_val, dict):
                changed_fields = []
                for key in set(old_val.keys()) | set(new_val.keys()):
                    old_v = old_val.get(key)
                    new_v = new_val.get(key)
                    if old_v != new_v:
                        changed_fields.append(f"  • {key}: '{format_value(old_v)}' → '{format_value(new_v)}'")
                if changed_fields:
                    lines.append(f"Поле 'custom_data':\n" + "\n".join(changed_fields))
            else:
                lines.append(f"Поле '{field}': {format_value(old_val)} → {format_value(new_val)}")
        elif isinstance(value, list) and len(value) == 2:
            old_val = format_value(value[0])
            new_val = format_value(value[1])
            lines.append(f"Поле '{field}': '{old_val}' → '{new_val}'")
        elif isinstance(value, dict):
            lines.append(f"Поле '{field}': {format_value(value)}")
        else:
            lines.append(f"Поле '{field}': {format_value(value)}")
    return "\n".join(lines)


def format_audit_entry(entry):
    action = entry.get("action", "unknown")
    created_at = entry.get("created_at", "")
    user_name = entry.get("user", {}).get("display_name") or entry.get("created_by", {}).get("name") or "Неизвестный"
    changes = entry.get("changes", {})
    if action == "info":
        return None
    try:
        dt = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
        date_str = dt.strftime("%d.%m.%Y %H:%M:%S")
    except:
        date_str = created_at
    header = f"[{date_str}] {user_name} ({action})"
    changes_text = format_changes(changes)
    return header + "\n" + changes_text


# ==========================================
# ФОРМАТИРОВАНИЕ КОММЕНТАРИЕВ
# ==========================================
def format_notes(notes_data):
    if not notes_data or not isinstance(notes_data, list):
        return "Нет комментариев"

    lines = []
    for note in notes_data:
        created_at = note.get("created_at", "")
        author = note.get("person", {}).get("display_name") or note.get("person", {}).get("name") or "Неизвестный"
        text = note.get("text", "")

        # Очищаем текст от лишних HTML-тегов, если они есть
        text = re.sub(r'<[^>]+>', '', text)

        try:
            dt = datetime.fromisoformat(created_at.replace("Z", "+00:00"))
            date_str = dt.strftime("%d.%m.%Y %H:%M:%S")
        except:
            date_str = created_at

        lines.append(f"[{date_str}] {author}:\n{text}\n")

    return "\n" + ("—" * 40) + "\n".join(lines)


# ==========================================
# ЗАПРОСЫ К API
# ==========================================
def fetch_api(endpoint, request_id):
    url = f"{API_URL}/requests/{request_id}/{endpoint}"
    for attempt in range(MAX_RETRIES):
        try:
            response = requests.get(url, headers=headers)
            if response.status_code == 429:
                retry_after = int(response.headers.get('Retry-After', 5))
                print(f"⏳ Лимит запросов (429) для {request_id} ({endpoint}). Ждем {retry_after} сек.")
                time.sleep(retry_after)
                continue
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            if attempt == MAX_RETRIES - 1:
                print(f"❌ Ошибка {endpoint} для {request_id}: {e}")
                return None
            time.sleep(2)
    return None


def get_request_ids_from_file(filename):
    if not os.path.exists(filename):
        print(f"Файл {filename} не найден!")
        return []
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    ids = re.findall(r'\b\d{5,10}\b', content)
    return list(dict.fromkeys(ids))


# ==========================================
# ОСНОВНАЯ ЛОГИКА
# ==========================================
def main():
    request_ids = get_request_ids_from_file(INPUT_FILE)
    if not request_ids:
        print("Номера запросов не найдены. Завершение.")
        return

    print(f"Найдено {len(request_ids)} уникальных номеров запросов.")

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Аудит и Комментарии"

    headers_row = ["Номер запроса", "Журнал аудита", "Комментарии"]
    ws.append(headers_row)

    header_font = Font(bold=True)
    header_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
    for cell in ws[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")

    for i, req_id in enumerate(request_ids, start=1):
        print(f"[{i}/{len(request_ids)}] Обработка {req_id}...")

        # 1. Получаем Аудит
        audit_data = fetch_api("audit", req_id)
        if isinstance(audit_data, list):
            audit_data.sort(key=lambda x: x.get("created_at", ""))
            audit_lines = [format_audit_entry(e) for e in audit_data if format_audit_entry(e)]
            audit_text = "\n\n" + ("—" * 40) + "\n\n".join(audit_lines) if audit_lines else "Нет значимых изменений"
        else:
            audit_text = "❌ ОШИБКА API (аудит)"

        time.sleep(REQUEST_DELAY)  # Пауза перед следующим запросом

        # 2. Получаем Комментарии
        notes_data = fetch_api("notes", req_id)
        notes_text = format_notes(notes_data)

        ws.append([req_id, audit_text, notes_text])

        time.sleep(REQUEST_DELAY)

    # Настройка ширины и высоты
    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 100
    ws.column_dimensions["C"].width = 80

    for row in range(2, ws.max_row + 1):
        ws.row_dimensions[row].height = 300  # Высота строки
        for col in range(1, 4):
            ws.cell(row=row, column=col).alignment = Alignment(wrap_text=True, vertical="top")

    current_datetime = datetime.now().strftime("%d.%m.%Y_%H-%M")
    output_filename = f"Audit_Notes_{current_datetime}.xlsx"
    wb.save(output_filename)
    print(f"\n✅ Готово! Файл сохранён: {output_filename}")


if __name__ == "__main__":
    main()