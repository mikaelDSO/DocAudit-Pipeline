import argparse
import csv
import json
from pathlib import Path
from typing import Any

from parser import carregar_e_validar_documentos
from reconciler import carregar_referencia_csv, conciliar_registros


def salvar_csv(caminho: Path, linhas: list[dict[str, Any]], colunas: list[str]) -> None:
    with caminho.open("w", encoding="utf-8", newline="") as f:
        escritor = csv.DictWriter(f, fieldnames=colunas)
        escritor.writeheader()
        for linha in linhas:
            escritor.writerow(linha)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="DocAudit-Pipeline: Extração, validação e conciliação de dados."
    )
    parser.add_argument(
        "--docs",
        default="data/samples/documentos_extraidos.json",
        help="Caminho do JSON de documentos.",
    )
    parser.add_argument(
        "--ref",
        default="data/samples/base_referencia.csv",
        help="Caminho do CSV de referência.",
    )
    parser.add_argument(
        "--out",
        default="output",
        help="Diretório de saída dos relatórios.",
    )
    parser.add_argument(
        "--min-confianca",
        type=float,
        default=0.80,
        help="Limite mínimo de confiança (0.0 a 1.0).",
    )
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    validos, quarentena = carregar_e_validar_documentos(
        args.docs, limite_confianca=args.min_confianca
    )
    referencia = carregar_referencia_csv(args.ref)
    resultado = conciliar_registros(validos, referencia)

    salvar_csv(
        out_dir / "conciliados.csv",
        resultado["conciliados"],
        ["doc_id", "status", "data", "valor", "confianca"],
    )

    salvar_csv(
        out_dir / "divergentes.csv",
        resultado["divergentes"],
        ["doc_id", "status", "data_doc", "data_ref", "valor_doc", "valor_ref", "diferenca_valor"],
    )

    with (out_dir / "quarentena.json").open("w", encoding="utf-8") as f:
        json.dump(quarentena, f, indent=2, ensure_ascii=False)

    print("=== DocAudit-Pipeline Concluído ===")
    print(f"Documentos válidos para conciliação : {len(validos)}")
    print(f"Itens enviados para quarentena       : {len(quarentena)}")
    print(f"Registros conciliados                 : {len(resultado['conciliados'])}")
    print(f"Registros divergentes/pendentes      : {len(resultado['divergentes'])}")
    print(f"Relatórios salvos em                 : {out_dir.resolve()}")


if __name__ == "__main__":
    main()
