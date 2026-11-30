def validar_email(email):
    return "@" in email and "." in email


def validar_hora(hora):
    partes = hora.split(":")
    if len(partes) != 2:
        return False
    try:
        return 0 <= int(partes[0]) <= 23 and 0 <= int(partes[1]) <= 59
    except ValueError:
        return False

