import csv
from pathlib import Path
from typing import Any


def carregar_referencia_csv(caminho_csv: str) -> dict[str, dict[str, Any]]:
    arquivo = Path(caminho_csv)
    if not arquivo.exists():
        raise FileNotFoundError(f"Arquivo de referência não encontrado: {caminho_csv}")

    referencia: dict[str, dict[str, Any]] = {}
    with arquivo.open("r", encoding="utf-8-sig", newline="") as f:
        leitor = csv.DictReader(f)
        for linha in leitor:
            doc_id = str(linha.get("doc_id", "")).strip()
            if not doc_id:
                continue
            referencia[doc_id] = {
                "doc_id": doc_id,
                "data": str(linha.get("data", "")).strip(),
                "valor": round(float(linha.get("valor", 0.0)), 2),
            }
    return referencia


def conciliar_registros(
    documentos_validos: list[dict[str, Any]],
    referencia: dict[str, dict[str, Any]],
) -> dict[str, list[dict[str, Any]]]:
    conciliados: list[dict[str, Any]] = []
    divergentes: list[dict[str, Any]] = []
    ids_vistos: set[str] = set()

    for doc in documentos_validos:
        doc_id = doc["doc_id"]
        ids_vistos.add(doc_id)
        ref = referencia.get(doc_id)

        if not ref:
            divergentes.append({
                "doc_id": doc_id,
                "status": "nao_encontrado_na_referencia",
                "data_doc": doc["data"],
                "data_ref": "",
                "valor_doc": doc["valor"],
                "valor_ref": "",
                "diferenca_valor": "",
            })
            continue

        mesma_data = doc["data"] == ref["data"]
        mesmo_valor = abs(doc["valor"] - ref["valor"]) < 0.001

        if mesma_data and mesmo_valor:
            conciliados.append({
                "doc_id": doc_id,
                "status": "conciliado",
                "data": doc["data"],
                "valor": doc["valor"],
                "confianca": doc["confianca"],
            })
        else:
            diferenca = round(doc["valor"] - ref["valor"], 2)
            divergentes.append({
                "doc_id": doc_id,
                "status": "divergencia_dados",
                "data_doc": doc["data"],
                "data_ref": ref["data"],
                "valor_doc": doc["valor"],
                "valor_ref": ref["valor"],
                "diferenca_valor": diferenca,
            })

    for doc_id, ref in referencia.items():
        if doc_id not in ids_vistos:
            divergentes.append({
                "doc_id": doc_id,
                "status": "ausente_nos_documentos",
                "data_doc": "",
                "data_ref": ref["data"],
                "valor_doc": "",
                "valor_ref": ref["valor"],
                "diferenca_valor": "",
            })

    return {
        "conciliados": conciliados,
        "divergentes": divergentes,
    }
