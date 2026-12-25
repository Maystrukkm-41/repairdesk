def assign_technician(ticket: dict, technician: dict) -> dict:
    """
    Призначає майстра на нову заявку відповідно до правила FR-01 (формат обслуговування).
    Змінює заявку на місці лише у разі успішного призначення.
    """
    # Перевірка, чи заявка дійсно нова
    if ticket.get("status") != "new" or ticket.get("technician_id") is not None:
        return {"ok": False, "reason": "Заявка не є новою або вже має призначеного майстра"}

    # Перевірка активності майстра
    if not technician.get("active", False):
        return {"ok": False, "reason": "Майстер неактивний"}

    ticket_mode = ticket.get("mode")
    tech_mode = technician.get("mode")

    # Перевірка відповідності формату обслуговування
    if tech_mode != "both" and tech_mode != ticket_mode:
        return {
            "ok": False,
            "reason": f"Формат майстра ({tech_mode}) не відповідає формату заявки ({ticket_mode})",
        }

    # Успішне призначення
    ticket["technician_id"] = technician["id"]
    ticket["status"] = "in_progress"
    return {"ok": True, "reason": "Майстра успішно призначено"}


def run_checks() -> None:
    cases = [
        (
            "AC-01",
            {"status": "new", "technician_id": None, "mode": "remote"},
            {"id": 101, "active": True, "mode": "remote"},
            True,
        ),
        (
            "AC-02",
            {"status": "new", "technician_id": None, "mode": "onsite"},
            {"id": 102, "active": True, "mode": "both"},
            True,
        ),
        (
            "AC-03",
            {"status": "new", "technician_id": None, "mode": "onsite"},
            {"id": 103, "active": True, "mode": "remote"},
            False,
        ),
        (
            "AC-04",
            {"status": "new", "technician_id": None, "mode": "onsite"},
            {"id": 104, "active": False, "mode": "both"},
            False,
        ),
    ]

    for ac_id, ticket, technician, expected_ok in cases:
        result = assign_technician(ticket, technician)
        status = "PASS" if result["ok"] == expected_ok else "FAIL"
        print(f"{ac_id}: {status} | ok={result['ok']} | reason='{result['reason']}' | ticket={ticket}")


if __name__ == "__main__":
    run_checks()