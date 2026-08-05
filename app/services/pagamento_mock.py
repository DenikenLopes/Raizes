from uuid import uuid4


def pagamento_mock(
    pedido_id: int,
    valor: float,
    forma_pagamento: str
) -> dict:

    forma = forma_pagamento.upper()

    formas_aceitas = [
        "PIX",
        "CARTAO",
        "DINHEIRO"
    ]

    if forma not in formas_aceitas:
        return {
            "transacao_id": str(uuid4()),
            "pedido_id": pedido_id,
            "valor": valor,
            "forma_pagamento": forma,
            "status": "RECUSADO",
            "mensagem": "Forma de pagamento não aceita."
        }

    return {
        "transacao_id": str(uuid4()),
        "pedido_id": pedido_id,
        "valor": valor,
        "forma_pagamento": forma,
        "status": "APROVADO",
        "mensagem": "Pagamento aprovado pelo serviço mock."
    }