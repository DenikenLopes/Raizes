def email_anonimo(email: str):

    if "@" not in email:
        return "Email inválido"
    
    usuario, dominio = email.split("@", 1)

    if len(usuario) <= 2:
        usuario = usuario[0] + "***"
    else:
        usuario = usuario[:2] + "***"

    return f"{usuario}@{dominio}"


def tel_anonimo(tel: str): 
    if len(tel) < 4:
        return "***"
    
    return f"******{tel[-4:]}" 