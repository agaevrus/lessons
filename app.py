import os
import re
import time
import threading
from datetime import datetime

import requests
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill
from openpyxl.utils import get_column_letter

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext


# ==========================================
# КОНСТАНТЫ
# ==========================================
API_URL = "https://api.itsm.mos.ru/v1"
ACCOUNT_ID = "mos"
DEFAULT_NORM_MINUTES = 60
REQUEST_DELAY = 1.1
MAX_RETRIES = 5


# ==========================================
# ОБЩИЕ ФУНКЦИИ API
# ==========================================
def build_headers(token, account):
    return {
        "Authorization": f"Bearer {token}",
        "account": account,
        "Content-Type": "application/json"
    }


def check_token(token, account, log):
    url = f"{API_URL}/requests/1/affected_slas"
    try:
        r = requests.get(url, headers=build_headers(token, account), timeout=15)
        if r.status_code in (401, 403):
            log(f"❌ Токен отклонён (HTTP {r.status_code})")
            return False
        if r.status_code == 429:
            log("⚠️ API вернул 429 (лимит), но токен, скорее всего, валиден")
            return True
        log(f"✅ Токен принят (HTTP {r.status_code})")
        return True
    except requests.exceptions.RequestException as e:
        log(f"❌ Ошибка сети при проверке токена: {e}")
        return False


def fetch_json(endpoint, request_id, headers, log):
    """Универсальный GET: /requests/{id}/{endpoint}. Если request_id=None — /{endpoint}."""
    if request_id is None:
        url = f"{API_URL}/{endpoint}"
    else:
        url = f"{API_URL}/requests/{request_id}/{endpoint}"
    for attempt in range(MAX_RETRIES):
        try:
            r = requests.get(url, headers=headers, timeout=30)
            if r.status_code == 429:
                retry_after = int(r.headers.get('Retry-After', 5))
                log(f"⏳ 429 для {endpoint}. Ждём {retry_after} сек "
                    f"(попытка {attempt + 1}/{MAX_RETRIES})")
                time.sleep(retry_after)
                continue
            r.raise_for_status()
            data = r.json()
            if isinstance(data, dict) and endpoint == "affected_slas":
                data = [data]
            return data
        except requests.exceptions.RequestException as e:
            if attempt == MAX_RETRIES - 1:
                log(f"❌ Ошибка {endpoint}: {e}")
                return None
            time.sleep(2)
    return None


def parse_request_ids(text):
    return list(dict.fromkeys(re.findall(r'\b\d{5,10}\b', text)))


def get_nested(data, path, default=""):
    cur = data
    for key in path.split("."):
        if isinstance(cur, dict):
            cur = cur.get(key)
        else:
            return default
    return cur if cur is not None else default


# ==========================================
# 1. SLA РЕАКЦИЯ
# ==========================================
def analyze_reaction(request_id, headers, log):
    data = fetch_json("affected_slas", request_id, headers, log)
    if data is None:
        return

    log(f"\n{'=' * 70}")
    log(f"АНАЛИЗ ВРЕМЕНИ РЕАКЦИИ (SLA) ДЛЯ ЗАПРОСА #{request_id}")
    log(f"{'=' * 70}")

    if not data:
        log("⚠️ Нет затронутых SLA")
        return

    not_affected = [s for s in data if s.get('accountability') == 'sla_not_affected']

    if not_affected:
        log(f"\n⚠️ Найдены SLA 'sla_not_affected' ({len(not_affected)} шт.)")
        s = max(not_affected, key=lambda x: x.get('actual_response_duration') or 0)
        actual = s.get('actual_response_duration') or 0
        name = s.get('sla', {}).get('name', 'Неизвестное SLA')

        norm = s.get('maximum_response_duration')
        if norm is None:
            d = s.get('maximum_response_duration_in_days')
            if d is not None:
                norm = d * 24 * 60
        if norm is None:
            norm = DEFAULT_NORM_MINUTES
            log("⚠️ Норматив не найден в API — используется 60 мин.")

        tgt_str = s.get('response_target_at')
        act_str = s.get('actual_response_at')
        tgt = datetime.fromisoformat(tgt_str) if tgt_str and tgt_str != 'no_target' else None
        act = datetime.fromisoformat(act_str) if act_str else None
        overdue = bool(tgt and act and act > tgt)

        log(f"   SLA с наибольшей длительностью реакции: {name}")
        log(f"   Фактическая длительность реакции: {actual} мин.")
        log(f"   Норматив обработки (из SLA): {norm} мин.")

        if actual > norm or overdue:
            log("\n🏁 ИТОГ: ❌ ПРОСРОЧЕН (по SLA not affected)")
            if actual > norm:
                log(f"   🔍 Причина: Превышение норматива ({actual} > {norm} мин.)")
            if overdue:
                log(f"   🔍 Причина: Опоздание относительно цели ({act} > {tgt})")
            log(f"{'=' * 70}")
            return
        log("   ✅ Не превышает норматив — переходим к стандартному пути")

    worst = 0
    worst_text = "✅ ВЫПОЛНЕНО"
    active = 0

    for sla in data:
        if sla.get('accountability') == 'sla_not_affected':
            continue
        active += 1
        name = sla.get('sla', {}).get('name', 'Неизвестное SLA')
        tgt_str = sla.get('response_target_at')
        act_str = sla.get('actual_response_at')
        tgt = datetime.fromisoformat(tgt_str) if tgt_str and tgt_str != 'no_target' else None
        act = datetime.fromisoformat(act_str) if act_str else None
        now = datetime.now(tgt.tzinfo) if tgt else datetime.now()

        log(f"\n🔹 SLA: {name} ({sla.get('accountability')})")
        log(f"   Цель: {tgt} | Факт: {act}")

        st = 0
        if tgt and act:
            if act > tgt:
                log(f"   ❌ РЕАКЦИЯ ИСТЕКЛА (+{(act - tgt).total_seconds() / 60:.1f} мин)")
                st = 2
            else:
                log("   ✅ РЕАКЦИЯ СОБЛЮДЕНА")
        elif tgt and not act:
            if now > tgt:
                log("   ❌ РЕАКЦИЯ ИСТЕКЛА (нет факта)")
                st = 1
            else:
                log("   ⏳ РЕАКЦИЯ ещё не наступила")
        else:
            log("   ⚠️ Время реакции не задано")

        if st > worst:
            worst = st
            worst_text = ("❌ ПРОСРОЧЕНО (нет факта)" if st == 1
                          else "❌ НАРУШЕНО (факт позже цели)")

    log(f"\n{'=' * 70}")
    if active == 0:
        if not_affected:
            log("🏁 Итог: ✅ ВЫПОЛНЕНО (все SLA not_affected)")
        else:
            log("🏁 Итог: ⚠️ НЕТ ЗАТРОНУТЫХ SLA")
    else:
        log(f"🏁 Итог (Worst-case): {worst_text}")
    log(f"{'=' * 70}")


# ==========================================
# 2. SLA РЕШЕНИЕ
# ==========================================
def analyze_solution(request_id, headers, log):
    data = fetch_json("affected_slas", request_id, headers, log)
    if data is None:
        return

    log(f"\n{'=' * 70}")
    log(f"АНАЛИЗ SLA (РЕШЕНИЕ) ДЛЯ ЗАПРОСА #{request_id}")
    log(f"{'=' * 70}")

    if not data:
        log("⚠️ Нет затронутых SLA")
        return

    not_affected = [s for s in data if s.get('accountability') == 'sla_not_affected']

    if not_affected:
        log(f"\n⚠️ Найдены SLA 'sla_not_affected' ({len(not_affected)} шт.)")
        s = max(not_affected, key=lambda x: x.get('actual_resolution_duration') or 0)
        actual = s.get('actual_resolution_duration') or 0
        name = s.get('sla', {}).get('name', 'Неизвестное SLA')

        norm = s.get('maximum_resolution_duration')
        if norm is None:
            d = s.get('maximum_resolution_duration_in_days')
            if d is not None:
                norm = d * 24 * 60
        if norm is None:
            norm = DEFAULT_NORM_MINUTES
            log("⚠️ Норматив не найден в API — используется 60 мин.")

        log(f"   SLA: {name}")
        log(f"   Факт. длительность решения: {actual} мин.")
        log(f"   Норматив: {norm} мин.")

        if actual > norm:
            log("\n🏁 ИТОГ: ❌ ПРОСРОЧЕН (по SLA not affected)")
            log(f"   {actual} > {norm} мин.")
            log(f"{'=' * 70}")
            return
        log("   ✅ Не превышает норматив — переходим к стандартному пути")

    worst = 0
    worst_text = "✅ ВЫПОЛНЕНО"
    active = 0

    for sla in data:
        if sla.get('accountability') == 'sla_not_affected':
            continue
        active += 1
        name = sla.get('sla', {}).get('name', 'Неизвестное SLA')
        created_str = sla.get('created_at')
        created = datetime.fromisoformat(created_str) if created_str else None

        r_tgt_str = sla.get('resolution_target_at')
        r_act_str = sla.get('actual_resolution_at')
        r_tgt = datetime.fromisoformat(r_tgt_str) if r_tgt_str and r_tgt_str != 'no_target' else None
        r_act = datetime.fromisoformat(r_act_str) if r_act_str else None
        now = datetime.now(r_tgt.tzinfo) if r_tgt else datetime.now()

        log(f"\n🔹 SLA: {name} ({sla.get('accountability')})")
        log(f"   Создана: {created}")
        log(f"   Решение цель: {r_tgt} | Факт: {r_act}")

        st = 0
        if r_tgt and r_act:
            if r_act > r_tgt:
                log(f"   ❌ РЕШЕНИЕ ИСТЕКЛО (+{(r_act - r_tgt).total_seconds() / 3600:.1f} ч)")
                st = 2
            else:
                log("   ✅ РЕШЕНИЕ СОБЛЮДЕНО")
        elif r_tgt and not r_act:
            if now > r_tgt:
                log("   ❌ РЕШЕНИЕ ИСТЕКЛО (нет факта)")
                st = 1
            else:
                log("   ⏳ Решение ещё не наступило")
        else:
            log("   ⚠️ Время решения не задано")

        if st > worst:
            worst = st
            worst_text = ("❌ ПРОСРОЧЕНО (нет факта)" if st == 1
                          else "❌ НАРУШЕНО (факт позже цели)")

    log(f"\n{'=' * 70}")
    if active == 0:
        if not_affected:
            log("🏁 Итог: ✅ ВЫПОЛНЕНО (все SLA not_affected)")
        else:
            log("🏁 Итог: ⚠️ НЕТ ЗАТРОНУТЫХ SLA")
    else:
        log(f"🏁 Итог (Worst-case): {worst_text}")
    log(f"{'=' * 70}")


# ==========================================
# 3. ПАКЕТНЫЙ WORST-CASE
# ==========================================
def analyze_worstcase_for_request(request_id, headers, log):
    res_status = "⚠️ НЕТ ЗАТРОНУТЫХ SLA"
    resp_status = "⚠️ НЕТ ЗАТРОНУТЫХ SLA"

    data = fetch_json("affected_slas", request_id, headers, log)
    if data is None:
        return "ОШИБКА API", "ОШИБКА API"
    if not data:
        return res_status, resp_status

    try:
        not_affected = [s for s in data if s.get('accountability') == 'sla_not_affected']
        if not_affected:
            s = max(not_affected, key=lambda x: x.get('actual_resolution_duration') or 0)
            act = s.get('actual_resolution_duration') or 0
            norm = s.get('maximum_resolution_duration')
            if norm is None:
                d = s.get('maximum_resolution_duration_in_days')
                norm = d * 24 * 60 if d is not None else DEFAULT_NORM_MINUTES
            t = s.get('resolution_target_at')
            a = s.get('actual_resolution_at')
            tgt = datetime.fromisoformat(t) if t and t != 'no_target' else None
            act_dt = datetime.fromisoformat(a) if a else None
            if act > norm or (tgt and act_dt and act_dt > tgt):
                res_status = "❌ ПРОСРОЧЕН (по SLA not affected)"

            s = max(not_affected, key=lambda x: x.get('actual_response_duration') or 0)
            act = s.get('actual_response_duration') or 0
            norm = s.get('maximum_response_duration')
            if norm is None:
                d = s.get('maximum_response_duration_in_days')
                norm = d * 24 * 60 if d is not None else DEFAULT_NORM_MINUTES
            t = s.get('response_target_at')
            a = s.get('actual_response_at')
            tgt = datetime.fromisoformat(t) if t and t != 'no_target' else None
            act_dt = datetime.fromisoformat(a) if a else None
            if act > norm or (tgt and act_dt and act_dt > tgt):
                resp_status = "❌ ПРОСРОЧЕН (по SLA not affected)"

            if res_status.startswith("❌") or resp_status.startswith("❌"):
                if not res_status.startswith("❌"):
                    res_status = "✅ ВЫПОЛНЕН"
                if not resp_status.startswith("❌"):
                    resp_status = "✅ ВЫПОЛНЕН"
                return res_status, resp_status

        res_worst = resp_worst = 0
        active_res = active_resp = 0
        has_active = False
        max_norm_resp = max_actual_resp = None

        for sla in data:
            if sla.get('accountability') == 'sla_not_affected':
                continue
            has_active = True

            r_tgt = sla.get('resolution_target_at')
            r_act = sla.get('actual_resolution_at')
            if r_tgt and r_tgt != 'no_target':
                active_res += 1
                tgt_dt = datetime.fromisoformat(r_tgt)
                act_dt = datetime.fromisoformat(r_act) if r_act else None
                now = datetime.now(tgt_dt.tzinfo)
                if act_dt:
                    if act_dt > tgt_dt:
                        res_worst = max(res_worst, 2)
                elif now > tgt_dt:
                    res_worst = max(res_worst, 1)

            p_tgt = sla.get('response_target_at')
            p_act = sla.get('actual_response_at')
            if p_tgt and p_tgt != 'no_target':
                active_resp += 1
                tgt_dt = datetime.fromisoformat(p_tgt)
                act_dt = datetime.fromisoformat(p_act) if p_act else None
                now = datetime.now(tgt_dt.tzinfo)
                if act_dt:
                    if act_dt > tgt_dt:
                        resp_worst = max(resp_worst, 2)
                elif now > tgt_dt:
                    resp_worst = max(resp_worst, 1)
            else:
                nr = sla.get('maximum_response_duration')
                if nr is None:
                    d = sla.get('maximum_response_duration_in_days')
                    if d is not None:
                        nr = d * 24 * 60
                if nr is not None:
                    max_norm_resp = nr if max_norm_resp is None else max(max_norm_resp, nr)
                ar = sla.get('actual_response_duration')
                if ar is not None:
                    max_actual_resp = ar if max_actual_resp is None else max(max_actual_resp, ar)

        if active_res > 0:
            res_status = {2: "❌ НАРУШЕН", 1: "❌ ПРОСРОЧЕН", 0: "✅ ВЫПОЛНЕН"}[res_worst]
        elif has_active:
            res_status = "⚠️ НЕ ТРЕБУЕТСЯ (цель не задана)"
        else:
            res_status = "⚠️ НЕТ ЗАТРОНУТЫХ SLA"

        if active_resp > 0:
            resp_status = {2: "❌ НАРУШЕН", 1: "❌ ПРОСРОЧЕН", 0: "✅ ВЫПОЛНЕН"}[resp_worst]
        elif has_active:
            if max_norm_resp is not None and max_actual_resp is not None:
                resp_status = ("❌ ПРОСРОЧЕН (по нормативу)"
                               if max_actual_resp > max_norm_resp
                               else "✅ ВЫПОЛНЕН (по нормативу)")
            else:
                resp_status = "⚠️ НЕ ТРЕБУЕТСЯ (цель не задана)"
        else:
            resp_status = "⚠️ НЕТ ЗАТРОНУТЫХ SLA"

        return res_status, resp_status
    except Exception as e:
        log(f"❌ Ошибка обработки {request_id}: {e}")
        return "ОШИБКА ДАННЫХ", "ОШИБКА ДАННЫХ"


def run_worstcase_batch(ids, headers, log, progress_cb):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "SLA Анализ"
    ws.append(["Номер запроса", "Время решения (SLA)", "Время реакции (SLA)"])

    hdr_font = Font(bold=True)
    hdr_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
    for c in ws[1]:
        c.font = hdr_font
        c.fill = hdr_fill
        c.alignment = Alignment(horizontal="center")

    res_ok = resp_ok = 0
    total = len(ids)

    for i, rid in enumerate(ids, start=1):
        log(f"[{i}/{total}] {rid}...")
        res_st, resp_st = analyze_worstcase_for_request(rid, headers, log)
        ws.append([rid, res_st, resp_st])
        if "ВЫПОЛНЕН" in res_st:
            res_ok += 1
        if "ВЫПОЛНЕН" in resp_st:
            resp_ok += 1
        progress_cb(i)
        time.sleep(REQUEST_DELAY)

    ws.append([])
    ws.append(["ИТОГО:", "", ""])
    ws.append(["Всего запросов:", total, ""])
    ws.append(["Выполнено (Решение):",
               f"{res_ok} из {total} ({res_ok / total * 100:.1f}%)", ""])
    ws.append(["Выполнено (Реакция):",
               f"{resp_ok} из {total} ({resp_ok / total * 100:.1f}%)", ""])

    for col in range(1, 4):
        letter = get_column_letter(col)
        width = max(len(str(ws[f"{letter}{r}"].value or "")) for r in range(1, ws.max_row + 1))
        ws.column_dimensions[letter].width = width + 2

    ts = datetime.now().strftime("%d.%m.%Y_%H-%M")
    out = f"SLA_Final_{ts}.xlsx"
    wb.save(out)
    return out, res_ok, resp_ok, total


# ==========================================
# 4. АУДИТ И КОММЕНТАРИИ
# ==========================================
def format_value(val):
    if val is None:
        return "пусто"
    if isinstance(val, dict):
        return str(val.get("name") or val.get("display_name") or val.get("id") or str(val))
    if isinstance(val, list):
        return ", ".join(format_value(v) for v in val)
    return str(val)


def format_changes(changes):
    lines = []
    for field, value in changes.items():
        if field == "custom_fields" and isinstance(value, list):
            old_val = value[0] if len(value) > 0 else None
            new_val = value[1] if len(value) > 1 else None
            if isinstance(old_val, list) and isinstance(new_val, list):
                old_d = {i['id']: i.get('value') for i in old_val if isinstance(i, dict)}
                new_d = {i['id']: i.get('value') for i in new_val if isinstance(i, dict)}
                cf = []
                for k in set(old_d) | set(new_d):
                    if old_d.get(k) != new_d.get(k):
                        cf.append(f"  • {k}: '{format_value(old_d.get(k))}' → '{format_value(new_d.get(k))}'")
                if cf:
                    lines.append("Поле 'custom_fields':\n" + "\n".join(cf))
            else:
                lines.append(f"Поле '{field}': {format_value(old_val)} → {format_value(new_val)}")
        elif field == "custom_data" and isinstance(value, list):
            old_val = value[0] if len(value) > 0 else {}
            new_val = value[1] if len(value) > 1 else {}
            if isinstance(old_val, dict) and isinstance(new_val, dict):
                cf = []
                for k in set(old_val) | set(new_val):
                    if old_val.get(k) != new_val.get(k):
                        cf.append(f"  • {k}: '{format_value(old_val.get(k))}' → '{format_value(new_val.get(k))}'")
                if cf:
                    lines.append("Поле 'custom_data':\n" + "\n".join(cf))
            else:
                lines.append(f"Поле '{field}': {format_value(old_val)} → {format_value(new_val)}")
        elif isinstance(value, list) and len(value) == 2:
            lines.append(f"Поле '{field}': '{format_value(value[0])}' → '{format_value(value[1])}'")
        else:
            lines.append(f"Поле '{field}': {format_value(value)}")
    return "\n".join(lines)


def format_audit_entry(entry):
    action = entry.get("action", "unknown")
    if action == "info":
        return None
    created = entry.get("created_at", "")
    user = (entry.get("user", {}).get("display_name")
            or entry.get("created_by", {}).get("name") or "Неизвестный")
    changes = entry.get("changes", {})
    try:
        dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
        date_str = dt.strftime("%d.%m.%Y %H:%M:%S")
    except Exception:
        date_str = created
    return f"[{date_str}] {user} ({action})\n{format_changes(changes)}"


def format_notes(notes_data):
    if not notes_data or not isinstance(notes_data, list):
        return "Нет комментариев"
    lines = []
    for n in notes_data:
        created = n.get("created_at", "")
        author = (n.get("person", {}).get("display_name")
                  or n.get("person", {}).get("name") or "Неизвестный")
        text = re.sub(r'<[^>]+>', '', n.get("text", ""))
        try:
            dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
            date_str = dt.strftime("%d.%m.%Y %H:%M:%S")
        except Exception:
            date_str = created
        lines.append(f"[{date_str}] {author}:\n{text}\n")
    return "\n" + ("—" * 40) + "\n".join(lines)


def run_audit_notes(ids, headers, log, progress_cb):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Аудит и Комментарии"
    ws.append(["Номер запроса", "Журнал аудита", "Комментарии"])

    hdr_font = Font(bold=True)
    hdr_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
    for c in ws[1]:
        c.font = hdr_font
        c.fill = hdr_fill
        c.alignment = Alignment(horizontal="center")

    for i, rid in enumerate(ids, start=1):
        log(f"[{i}/{len(ids)}] {rid}...")
        audit = fetch_json("audit", rid, headers, log)
        if isinstance(audit, list):
            audit.sort(key=lambda x: x.get("created_at", ""))
            lines = [format_audit_entry(e) for e in audit]
            lines = [l for l in lines if l]
            audit_text = ("\n\n" + ("—" * 40) + "\n\n".join(lines)
                          if lines else "Нет значимых изменений")
        else:
            audit_text = "❌ ОШИБКА API (аудит)"
        time.sleep(REQUEST_DELAY)

        notes = fetch_json("notes", rid, headers, log)
        notes_text = format_notes(notes)

        ws.append([rid, audit_text, notes_text])
        progress_cb(i)
        time.sleep(REQUEST_DELAY)

    ws.column_dimensions["A"].width = 20
    ws.column_dimensions["B"].width = 100
    ws.column_dimensions["C"].width = 80
    for row in range(2, ws.max_row + 1):
        ws.row_dimensions[row].height = 300
        for col in range(1, 4):
            ws.cell(row=row, column=col).alignment = Alignment(wrap_text=True, vertical="top")

    ts = datetime.now().strftime("%d.%m.%Y_%H-%M")
    out = f"Audit_Notes_{ts}.xlsx"
    wb.save(out)
    return out


# ==========================================
# 5. ПОЛНАЯ ВЫГРУЗКА (requests_full)
# ==========================================
def is_system_or_robot(note):
    medium = (note.get("medium") or "").lower()
    if medium in ("system", "automation"):
        return True
    person = note.get("person") or {}
    author_name = (person.get("display_name") or person.get("name") or "").lower()
    if any(w in author_name for w in ("робот", "robot", "служебная",
                                      "автоматизац", "system", "bot")):
        return True
    return False


def extract_notes_human(notes_data):
    if not notes_data or not isinstance(notes_data, list):
        return "Нет комментариев", "Нет комментариев"

    human_notes = [n for n in notes_data if not is_system_or_robot(n)]
    if not human_notes:
        return "Нет комментариев", "Нет комментариев"

    def fmt(n):
        author = ((n.get("person") or {}).get("display_name")
                  or (n.get("person") or {}).get("name") or "Неизвестный")
        created = n.get("created_at") or ""
        text = re.sub(r'<[^>]+>', '', n.get("text") or "").strip()
        try:
            dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
            date_str = dt.strftime("%d.%m.%Y %H:%M:%S")
        except Exception:
            date_str = created
        return f"[{date_str}] {author}: {text}"

    first = fmt(human_notes[0])
    last = fmt(human_notes[-1]) if len(human_notes) > 1 else first
    return first, last


def analyze_sla_compact(data):
    """Компактный (worst-case) анализ SLA — как в requests_full."""
    if not data or not isinstance(data, list):
        return "⚠️ НЕТ ЗАТРОНУТЫХ SLA", "⚠️ НЕТ ЗАТРОНУТЫХ SLA"

    not_affected = [s for s in data if s.get("accountability") == "sla_not_affected"]
    if not_affected:
        # Решение
        s = max(not_affected, key=lambda x: x.get("actual_resolution_duration") or 0)
        act = s.get("actual_resolution_duration") or 0
        norm = s.get("maximum_resolution_duration") or DEFAULT_NORM_MINUTES
        t = s.get("resolution_target_at")
        a = s.get("actual_resolution_at")
        overdue = False
        if t and t != "no_target" and a:
            overdue = datetime.fromisoformat(a) > datetime.fromisoformat(t)
        res_status = ("❌ ПРОСРОЧЕН (not affected)"
                      if (act > norm or overdue) else "✅ ВЫПОЛНЕН")

        # Реакция
        s = max(not_affected, key=lambda x: x.get("actual_response_duration") or 0)
        act = s.get("actual_response_duration") or 0
        norm = s.get("maximum_response_duration") or DEFAULT_NORM_MINUTES
        t = s.get("response_target_at")
        a = s.get("actual_response_at")
        overdue = False
        if t and t != "no_target" and a:
            overdue = datetime.fromisoformat(a) > datetime.fromisoformat(t)
        resp_status = ("❌ ПРОСРОЧЕН (not affected)"
                       if (act > norm or overdue) else "✅ ВЫПОЛНЕН")
        return res_status, resp_status

    res_worst = resp_worst = 0
    active_res = active_resp = 0
    has_active = False

    for sla in data:
        if sla.get("accountability") == "sla_not_affected":
            continue
        has_active = True

        r_tgt = sla.get("resolution_target_at")
        r_act = sla.get("actual_resolution_at")
        if r_tgt and r_tgt != "no_target":
            active_res += 1
            tgt = datetime.fromisoformat(r_tgt)
            if r_act:
                if datetime.fromisoformat(r_act) > tgt:
                    res_worst = max(res_worst, 2)
            else:
                if datetime.now(tgt.tzinfo) > tgt:
                    res_worst = max(res_worst, 1)

        p_tgt = sla.get("response_target_at")
        p_act = sla.get("actual_response_at")
        if p_tgt and p_tgt != "no_target":
            active_resp += 1
            tgt = datetime.fromisoformat(p_tgt)
            if p_act:
                if datetime.fromisoformat(p_act) > tgt:
                    resp_worst = max(resp_worst, 2)
            else:
                if datetime.now(tgt.tzinfo) > tgt:
                    resp_worst = max(resp_worst, 1)

    if active_res > 0:
        res_status = {0: "✅ ВЫПОЛНЕН", 1: "❌ ПРОСРОЧЕН", 2: "❌ НАРУШЕН"}[res_worst]
    elif has_active:
        res_status = "⚠️ НЕ ТРЕБУЕТСЯ"
    else:
        res_status = "⚠️ НЕТ ЗАТРОНУТЫХ SLA"

    if active_resp > 0:
        resp_status = {0: "✅ ВЫПОЛНЕН", 1: "❌ ПРОСРОЧЕН", 2: "❌ НАРУШЕН"}[resp_worst]
    elif has_active:
        resp_status = "⚠️ НЕ ТРЕБУЕТСЯ"
    else:
        resp_status = "⚠️ НЕТ ЗАТРОНУТЫХ SLA"

    return res_status, resp_status


def run_full_dump(ids, headers, log, progress_cb):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Запросы"

    # Собираем список custom_fields с первого запроса
    first_req = fetch_json("requests", None, headers, log) if False else None
    # правильный вызов — /requests/{id}
    first_req = fetch_json(f"requests/{ids[0]}", None, headers, log) if False else None
    # используем универсальный хелпер:
    first_req = fetch_request(ids[0], headers, log)
    time.sleep(REQUEST_DELAY)

    all_cf_ids = []
    if isinstance(first_req, dict):
        for cf in first_req.get("custom_fields") or []:
            if cf.get("id") not in all_cf_ids:
                all_cf_ids.append(cf.get("id"))

    headers_row = [
        "Номер запроса", "Тема", "Категория", "Статус", "Команда",
        "Услуга (Service Instance)", "Создан", "Обновлен", "Завершен",
        "Участник", "Аккаунт", "Requested By", "Requested For",
    ]
    for fid in all_cf_ids:
        headers_row.append(f"cf_{fid}")
    headers_row.extend([
        "Описание (первый комментарий)",
        "Ответ СТП (последний комментарий)",
        "SLA решение", "SLA реакция",
    ])

    ws.append(headers_row)
    hdr_font = Font(bold=True)
    hdr_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
    for cell in ws[1]:
        cell.font = hdr_font
        cell.fill = hdr_fill
        cell.alignment = Alignment(horizontal="center")

    for i, rid in enumerate(ids, start=1):
        log(f"[{i}/{len(ids)}] {rid}...")

        req_data = fetch_request(rid, headers, log)
        time.sleep(REQUEST_DELAY)

        if not req_data or not isinstance(req_data, dict):
            ws.append([rid] + ["ОШИБКА API"] * (len(headers_row) - 1))
            progress_cb(i)
            continue

        notes_data = fetch_json("notes", rid, headers, log)
        time.sleep(REQUEST_DELAY)
        first_note, last_note = extract_notes_human(notes_data)

        sla_data = fetch_json("affected_slas", rid, headers, log)
        time.sleep(REQUEST_DELAY)
        res_status, resp_status = analyze_sla_compact(sla_data)

        cf_map = {}
        for cf in req_data.get("custom_fields") or []:
            cf_map[cf.get("id")] = cf.get("value")

        row = [
            rid,
            get_nested(req_data, "subject"),
            get_nested(req_data, "category"),
            get_nested(req_data, "status"),
            get_nested(req_data, "team.name"),
            get_nested(req_data, "service_instance.name"),
            get_nested(req_data, "created_at"),
            get_nested(req_data, "updated_at"),
            get_nested(req_data, "completed_at"),
            get_nested(req_data, "member.name"),
            get_nested(req_data, "account.name"),
            get_nested(req_data, "requested_by.name"),
            get_nested(req_data, "requested_for.name"),
        ]
        for fid in all_cf_ids:
            row.append(cf_map.get(fid, ""))
        row.extend([first_note, last_note, res_status, resp_status])
        ws.append(row)

        progress_cb(i)

    for col in range(1, len(headers_row) + 1):
        letter = get_column_letter(col)
        max_len = 0
        for cell in ws[letter]:
            try:
                v = str(cell.value) if cell.value is not None else ""
                max_len = max(max_len, len(v))
            except Exception:
                pass
        ws.column_dimensions[letter].width = min(max_len + 2, 60)

    for row in range(2, ws.max_row + 1):
        ws.row_dimensions[row].height = 80
        for col in range(1, len(headers_row) + 1):
            ws.cell(row=row, column=col).alignment = Alignment(wrap_text=True, vertical="top")

    ts = datetime.now().strftime("%d.%m.%Y_%H-%M")
    out = f"Requests_Full_{ts}.xlsx"
    wb.save(out)
    return out


def fetch_request(request_id, headers, log):
    """GET /requests/{id}."""
    url = f"{API_URL}/requests/{request_id}"
    for attempt in range(MAX_RETRIES):
        try:
            r = requests.get(url, headers=headers, timeout=30)
            if r.status_code == 429:
                retry_after = int(r.headers.get('Retry-After', 5))
                log(f"⏳ 429 для requests/{request_id}. Ждём {retry_after} сек "
                    f"(попытка {attempt + 1}/{MAX_RETRIES})")
                time.sleep(retry_after)
                continue
            r.raise_for_status()
            return r.json()
        except requests.exceptions.RequestException as e:
            if attempt == MAX_RETRIES - 1:
                log(f"❌ Ошибка requests/{request_id}: {e}")
                return None
            time.sleep(2)
    return None


# ==========================================
# GUI
# ==========================================
class SLAApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ITSM SLA Toolkit")
        self.geometry("1000x860")

        self.token_var = tk.StringVar()
        self.account_var = tk.StringVar(value=ACCOUNT_ID)
        self.token_valid = False

        self.reaction_id = tk.StringVar()
        self.solution_id = tk.StringVar()
        self.worstcase_ids_text = None
        self.audit_ids_text = None
        self.full_ids_text = None

        self._build_ui()
        self._bind_clipboard()
        self._set_token_valid(False)

    # ---------- верхняя панель ----------
    def _build_top(self, parent):
        top = ttk.LabelFrame(parent, text="Авторизация", padding=8)
        top.pack(fill="x", padx=8, pady=(8, 4))

        ttk.Label(top, text="Токен:").grid(row=0, column=0, sticky="w")
        self.entry_token = ttk.Entry(top, textvariable=self.token_var, show="*", width=60)
        self.entry_token.grid(row=0, column=1, sticky="we", padx=5)
        top.columnconfigure(1, weight=1)

        self.show_token_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(top, text="👁 Показать", variable=self.show_token_var,
                        command=self._toggle_token_visibility).grid(row=0, column=2, padx=2)

        self.btn_check = ttk.Button(top, text="Проверить токен", command=self.on_check_token)
        self.btn_check.grid(row=0, column=3, padx=5)

        ttk.Label(top, text="Аккаунт:").grid(row=1, column=0, sticky="w", pady=(6, 0))
        ttk.Entry(top, textvariable=self.account_var, width=20).grid(
            row=1, column=1, sticky="w", padx=5, pady=(6, 0))

        self.token_status = ttk.Label(top, text="🔒 Токен не проверен",
                                      foreground="#b00020")
        self.token_status.grid(row=1, column=3, sticky="e", pady=(6, 0))

    # ---------- нижняя панель с логом ----------
    def _build_log(self, parent):
        lf = ttk.LabelFrame(parent, text="Журнал", padding=4)
        lf.pack(fill="both", expand=True, padx=8, pady=(4, 8))

        self.log_area = scrolledtext.ScrolledText(lf, height=14, state="disabled")
        self.log_area.pack(fill="both", expand=True)

    def _build_ui(self):
        self._build_top(self)

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill="both", expand=True, padx=8, pady=4)

        # ---- вкладка 1: SLA Реакция ----
        tab1 = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab1, text="1. SLA Реакция")
        ttk.Label(tab1, text="Номер запроса:").grid(row=0, column=0, sticky="w")
        self.entry_reaction = ttk.Entry(tab1, textvariable=self.reaction_id, width=20)
        self.entry_reaction.grid(row=0, column=1, padx=5)
        self.btn_reaction = ttk.Button(tab1, text="▶ Анализировать реакцию",
                                       command=self.on_run_reaction)
        self.btn_reaction.grid(row=0, column=2, padx=5)
        ttk.Label(tab1, text="Детальный вывод — в журнале ниже.",
                  foreground="#666").grid(row=1, column=0, columnspan=3, sticky="w", pady=(8, 0))

        # ---- вкладка 2: SLA Решение ----
        tab2 = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab2, text="2. SLA Решение")
        ttk.Label(tab2, text="Номер запроса:").grid(row=0, column=0, sticky="w")
        self.entry_solution = ttk.Entry(tab2, textvariable=self.solution_id, width=20)
        self.entry_solution.grid(row=0, column=1, padx=5)
        self.btn_solution = ttk.Button(tab2, text="▶ Анализировать решение",
                                       command=self.on_run_solution)
        self.btn_solution.grid(row=0, column=2, padx=5)
        ttk.Label(tab2, text="Детальный вывод — в журнале ниже.",
                  foreground="#666").grid(row=1, column=0, columnspan=3, sticky="w", pady=(8, 0))

        # ---- вкладка 3: Пакетный Worst-case ----
        tab3 = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab3, text="3. Пакетный SLA (Excel)")
        ttk.Label(tab3, text="Номера запросов (через запятую/пробел/перенос):").grid(
            row=0, column=0, sticky="w")
        self.worstcase_ids_text = scrolledtext.ScrolledText(tab3, height=8, width=70)
        self.worstcase_ids_text.grid(row=1, column=0, columnspan=3, sticky="we", pady=4)

        self.btn_load_wc = ttk.Button(tab3, text="📂 Загрузить из requests.txt",
                                      command=lambda: self.on_load_file(self.worstcase_ids_text))
        self.btn_load_wc.grid(row=2, column=0, sticky="w", pady=4)

        self.btn_worstcase = ttk.Button(tab3, text="▶ Запустить пакетный анализ",
                                        command=self.on_run_worstcase)
        self.btn_worstcase.grid(row=2, column=1, sticky="w", padx=5, pady=4)

        self.progress_wc = ttk.Progressbar(tab3, mode="determinate", length=350)
        self.progress_wc.grid(row=2, column=2, sticky="we", padx=5)

        tab3.columnconfigure(0, weight=1)

        # ---- вкладка 4: Аудит и комментарии ----
        tab4 = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab4, text="4. Аудит и комментарии")
        ttk.Label(tab4, text="Номера запросов (через запятую / пробел / перенос):").grid(
            row=0, column=0, sticky="w")
        self.audit_ids_text = scrolledtext.ScrolledText(tab4, height=8, width=70)
        self.audit_ids_text.grid(row=1, column=0, columnspan=3, sticky="we", pady=4)

        self.btn_load_audit = ttk.Button(tab4, text="📂 Загрузить из requests.txt",
                                         command=lambda: self.on_load_file(self.audit_ids_text))
        self.btn_load_audit.grid(row=2, column=0, sticky="w", pady=4)

        self.btn_audit = ttk.Button(tab4, text="▶ Собрать аудит и комментарии",
                                    command=self.on_run_audit)
        self.btn_audit.grid(row=2, column=1, sticky="w", padx=5, pady=4)

        self.progress_audit = ttk.Progressbar(tab4, mode="determinate", length=350)
        self.progress_audit.grid(row=2, column=2, sticky="we", padx=5)

        ttk.Label(tab4, text="Результат сохраняется в Excel (Audit_Notes_*.xlsx).",
                  foreground="#666").grid(row=3, column=0, columnspan=3, sticky="w", pady=(8, 0))

        tab4.columnconfigure(0, weight=1)

        # ---- вкладка 5: Полная выгрузка ----
        tab5 = ttk.Frame(self.notebook, padding=10)
        self.notebook.add(tab5, text="5. Полная выгрузка")
        ttk.Label(tab5, text="Номера запросов (через запятую / пробел / перенос):").grid(
            row=0, column=0, sticky="w")
        self.full_ids_text = scrolledtext.ScrolledText(tab5, height=8, width=70)
        self.full_ids_text.grid(row=1, column=0, columnspan=3, sticky="we", pady=4)

        self.btn_load_full = ttk.Button(tab5, text="📂 Загрузить из requests.txt",
                                        command=lambda: self.on_load_file(self.full_ids_text))
        self.btn_load_full.grid(row=2, column=0, sticky="w", pady=4)

        self.btn_full = ttk.Button(tab5, text="▶ Полная выгрузка запросов",
                                   command=self.on_run_full)
        self.btn_full.grid(row=2, column=1, sticky="w", padx=5, pady=4)

        self.progress_full = ttk.Progressbar(tab5, mode="determinate", length=350)
        self.progress_full.grid(row=2, column=2, sticky="we", padx=5)

        ttk.Label(tab5, text="Результат сохраняется в Excel (Requests_Full_*.xlsx): "
                             "тема, статус, команда, услуга, участники, custom_fields, "
                             "первый/последний комментарий, SLA решение/реакция.",
                  foreground="#666", wraplength=700, justify="left").grid(
            row=3, column=0, columnspan=3, sticky="w", pady=(8, 0))

        tab5.columnconfigure(0, weight=1)

        # ---- лог ----
        self._build_log(self)

    # ---------- буфер обмена ----------
    def _bind_clipboard(self):
        entry_widgets = [self.entry_token, self.entry_reaction, self.entry_solution]
        text_widgets = [self.worstcase_ids_text, self.audit_ids_text, self.full_ids_text]

        for w in entry_widgets:
            w.bind("<Control-v>", lambda e, ww=w: self._paste_into_entry(ww))
            w.bind("<Control-V>", lambda e, ww=w: self._paste_into_entry(ww))
            w.bind("<Control-a>", lambda e, ww=w: self._select_all(ww))
            w.bind("<Control-A>", lambda e, ww=w: self._select_all(ww))
            w.bind("<Button-3>", self._show_context_menu_entry)

        for w in text_widgets:
            w.bind("<Control-v>", lambda e, ww=w: self._paste_into_text(ww))
            w.bind("<Control-V>", lambda e, ww=w: self._paste_into_text(ww))
            w.bind("<Control-a>", lambda e, ww=w: self._select_all_text(ww))
            w.bind("<Control-A>", lambda e, ww=w: self._select_all_text(ww))
            w.bind("<Button-3>", self._show_context_menu_text)

    def _paste_into_entry(self, widget):
        try:
            widget.insert("insert", self.clipboard_get().strip())
        except tk.TclError:
            pass
        return "break"

    def _select_all(self, widget):
        widget.select_range(0, "end")
        widget.icursor("end")
        return "break"

    def _paste_into_text(self, widget):
        try:
            widget.insert("insert", self.clipboard_get().strip())
        except tk.TclError:
            pass
        return "break"

    def _select_all_text(self, widget):
        widget.tag_add("sel", "1.0", "end")
        widget.mark_set("insert", "end")
        return "break"

    def _show_context_menu_entry(self, event):
        w = event.widget
        m = tk.Menu(self, tearoff=0)
        m.add_command(label="Вставить", command=lambda: self._paste_into_entry(w))
        m.add_command(label="Копировать", command=lambda: w.event_generate("<<Copy>>"))
        m.add_command(label="Вырезать", command=lambda: w.event_generate("<<Cut>>"))
        m.add_separator()
        m.add_command(label="Выделить всё", command=lambda: self._select_all(w))
        try:
            m.tk_popup(event.x_root, event.y_root)
        finally:
            m.grab_release()

    def _show_context_menu_text(self, event):
        w = event.widget
        m = tk.Menu(self, tearoff=0)
        m.add_command(label="Вставить", command=lambda: self._paste_into_text(w))
        m.add_command(label="Копировать", command=lambda: w.event_generate("<<Copy>>"))
        m.add_command(label="Вырезать", command=lambda: w.event_generate("<<Cut>>"))
        m.add_separator()
        m.add_command(label="Выделить всё", command=lambda: self._select_all_text(w))
        try:
            m.tk_popup(event.x_root, event.y_root)
        finally:
            m.grab_release()

    def _toggle_token_visibility(self):
        self.entry_token.config(show="" if self.show_token_var.get() else "*")

    # ---------- утилиты ----------
    def log(self, msg):
        self.log_area.config(state="normal")
        self.log_area.insert("end", msg + "\n")
        self.log_area.see("end")
        self.log_area.config(state="disabled")

    def _set_token_valid(self, valid):
        self.token_valid = valid
        state = "normal" if valid else "disabled"
        self.btn_reaction.config(state=state)
        self.btn_solution.config(state=state)
        self.btn_worstcase.config(state=state)
        self.btn_audit.config(state=state)
        self.btn_full.config(state=state)
        if valid:
            self.token_status.config(text="✅ Токен принят", foreground="#1a7f37")
        else:
            self.token_status.config(text="🔒 Токен не проверен", foreground="#b00020")

    # ---------- проверка токена ----------
    def on_check_token(self):
        token = self.token_var.get().strip()
        account = self.account_var.get().strip() or ACCOUNT_ID
        if not token:
            messagebox.showwarning("Внимание", "Введите токен")
            return
        self.btn_check.config(state="disabled")
        self.log("🔐 Проверка токена...")

        def worker():
            ok = check_token(token, account, self.log)
            self.after(0, lambda: self._after_check(ok))

        threading.Thread(target=worker, daemon=True).start()

    def _after_check(self, ok):
        self._set_token_valid(ok)
        self.btn_check.config(state="normal")
        if ok:
            messagebox.showinfo("Успех", "Токен принят. Выберите вкладку и запускайте.")
        else:
            messagebox.showerror("Ошибка", "Токен не принят. Проверьте значение.")

    # ---------- вкладка 1 ----------
    def on_run_reaction(self):
        self._run_single(self.reaction_id, self.btn_reaction, analyze_reaction)

    # ---------- вкладка 2 ----------
    def on_run_solution(self):
        self._run_single(self.solution_id, self.btn_solution, analyze_solution)

    def _run_single(self, id_var, btn, func):
        if not self.token_valid:
            messagebox.showwarning("Внимание", "Сначала проверьте токен")
            return
        ids = parse_request_ids(id_var.get())
        if not ids:
            messagebox.showwarning("Внимание", "Введите номер запроса (5–10 цифр)")
            return
        rid = ids[0]
        token = self.token_var.get().strip()
        account = self.account_var.get().strip() or ACCOUNT_ID
        btn.config(state="disabled")

        def worker():
            headers = build_headers(token, account)
            func(rid, headers, self.log)
            self.after(0, lambda: btn.config(state="normal"))

        threading.Thread(target=worker, daemon=True).start()

    # ---------- вкладка 3 ----------
    def on_run_worstcase(self):
        if not self.token_valid:
            messagebox.showwarning("Внимание", "Сначала проверьте токен")
            return
        ids = parse_request_ids(self.worstcase_ids_text.get("1.0", "end"))
        if not ids:
            messagebox.showwarning("Внимание", "Введите хотя бы один номер запроса")
            return
        token = self.token_var.get().strip()
        account = self.account_var.get().strip() or ACCOUNT_ID
        self.btn_worstcase.config(state="disabled")
        self.progress_wc["maximum"] = len(ids)
        self.progress_wc["value"] = 0

        def progress(i):
            self.after(0, lambda: self.progress_wc.configure(value=i))

        def worker():
            headers = build_headers(token, account)
            out, res_ok, resp_ok, total = run_worstcase_batch(
                ids, headers, self.log, progress)
            self.after(0, lambda: self._after_wc(out, res_ok, resp_ok, total))

        threading.Thread(target=worker, daemon=True).start()

    def _after_wc(self, out, res_ok, resp_ok, total):
        self.btn_worstcase.config(state="normal")
        self.log(f"✅ Готово! Файл: {out}")
        self.log(f"   Решение: {res_ok}/{total}   Реакция: {resp_ok}/{total}")
        messagebox.showinfo("Готово", f"Файл сохранён:\n{os.path.abspath(out)}")

    # ---------- вкладка 4 ----------
    def on_run_audit(self):
        if not self.token_valid:
            messagebox.showwarning("Внимание", "Сначала проверьте токен")
            return
        ids = parse_request_ids(self.audit_ids_text.get("1.0", "end"))
        if not ids:
            messagebox.showwarning("Внимание", "Введите хотя бы один номер запроса")
            return
        token = self.token_var.get().strip()
        account = self.account_var.get().strip() or ACCOUNT_ID
        self.btn_audit.config(state="disabled")
        self.progress_audit["maximum"] = len(ids)
        self.progress_audit["value"] = 0

        def progress(i):
            self.after(0, lambda: self.progress_audit.configure(value=i))

        def worker():
            headers = build_headers(token, account)
            out = run_audit_notes(ids, headers, self.log, progress)
            self.after(0, lambda: self._after_audit(out))

        threading.Thread(target=worker, daemon=True).start()

    def _after_audit(self, out):
        self.btn_audit.config(state="normal")
        self.log(f"✅ Готово! Файл: {out}")
        messagebox.showinfo("Готово", f"Файл сохранён:\n{os.path.abspath(out)}")

    # ---------- вкладка 5 ----------
    def on_run_full(self):
        if not self.token_valid:
            messagebox.showwarning("Внимание", "Сначала проверьте токен")
            return
        ids = parse_request_ids(self.full_ids_text.get("1.0", "end"))
        if not ids:
            messagebox.showwarning("Внимание", "Введите хотя бы один номер запроса")
            return
        token = self.token_var.get().strip()
        account = self.account_var.get().strip() or ACCOUNT_ID
        self.btn_full.config(state="disabled")
        self.progress_full["maximum"] = len(ids)
        self.progress_full["value"] = 0

        def progress(i):
            self.after(0, lambda: self.progress_full.configure(value=i))

        def worker():
            headers = build_headers(token, account)
            out = run_full_dump(ids, headers, self.log, progress)
            self.after(0, lambda: self._after_full(out))

        threading.Thread(target=worker, daemon=True).start()

    def _after_full(self, out):
        self.btn_full.config(state="normal")
        self.log(f"✅ Готово! Файл: {out}")
        messagebox.showinfo("Готово", f"Файл сохранён:\n{os.path.abspath(out)}")

    # ---------- загрузка файла ----------
    def on_load_file(self, widget):
        path = filedialog.askopenfilename(
            title="Выберите файл с номерами запросов",
            filetypes=[("Текстовые файлы", "*.txt"), ("Все файлы", "*.*")]
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                ids = parse_request_ids(f.read())
            widget.delete("1.0", "end")
            widget.insert("1.0", "\n".join(ids))
            self.log(f"📂 Загружено {len(ids)} запросов из {os.path.basename(path)}")
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось прочитать файл: {e}")


if __name__ == "__main__":
    SLAApp().mainloop()