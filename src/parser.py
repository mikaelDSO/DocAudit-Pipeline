import json
from pathlib import Path
from typing import Any


def carregar_e_validar_documentos(
    caminho_json: str, limite_confianca: float = 0.80
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    arquivo = Path(caminho_json)
    if not arquivo.exists():
        raise FileNotFoundError(f"Arquivo de documentos não encontrado: {caminho_json}")

    with arquivo.open("r", encoding="utf-8-sig") as f:
        dados = json.load(f)

    validos: list[dict[str, Any]] = []
    quarentena: list[dict[str, Any]] = []

    for item in dados:
        doc_id = str(item.get("doc_id", "")).strip()
        data = str(item.get("data", "")).strip()
        valor = item.get("valor")
        confianca = float(item.get("confianca", 0.0))

        if not doc_id or not data or valor is None:
            quarentena.append({
                "registro": item,
                "motivo": "campos_obrigatorios_ausentes",
            })
            continue

        registro_normalizado = {
            "doc_id": doc_id,
            "data": data,
            "valor": round(float(valor), 2),
            "confianca": round(confianca, 4),
        }

        if confianca < limite_confianca:
            quarentena.append({
                "registro": registro_normalizado,
                "motivo": f"confianca_abaixo_do_limite ({confianca} < {limite_confianca})",
            })
        else:
            validos.append(registro_normalizado)

    return validos, quarentena
