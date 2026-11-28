# DocAudit-Pipeline 📄🔍

<div align="center">

![python](https://img.shields.io/badge/python-3.9%2B-blue)
![plataformas](https://img.shields.io/badge/plataformas-Windows%20%7C%20Linux-blue)
![licenca](https://img.shields.io/badge/licen%C3%A7a-MIT-green)
![status](https://img.shields.io/badge/status-stable-orange)
![arquitetura](https://img.shields.io/badge/arquitetura-ETL%20%26%20Auditoria-informational)
![tests](https://img.shields.io/badge/tests-passing-brightgreen)

</div>

---

Pipeline modular e de código aberto desenvolvido em **Python** para ingestão, validação de confiança, isolamento em quarentena e conciliação automatizada de dados entre documentos extraídos e bases de referência.

---

## 🎯 Sobre o Projeto

O **DocAudit-Pipeline** resolve um dos maiores gargalos em fluxos de automação e engenharia de dados: garantir que informações extraídas de documentos semiestruturados estejam íntegras antes de serem consolidadas. 

Em vez de confiar cegamente na extração bruta, o motor aplica regras de validação de esquema e *score* de confiança (*Confidence Threshold*), desviando registros suspeitos para uma camada de quarentena e auditando os registros válidos contra uma base oficial de referência.

---

## 🏗️ Arquitetura do Sistema

O processamento é dividido em três estágios desacoplados: **Ingestão/Validação**, **Reconciliação** e **Auditoria de Saída**:

```text
[ Documentos Extraídos (JSON) ]
              │
              ▼
┌──────────────────────────────┐     Confiança < Limite     ┌──────────────────────────┐
│  Parser & Validador          │ ─────────────────────────► │  output/quarentena.json  │
└──────────────────────────────┘                            └──────────────────────────┘
              │
              │ Registros Válidos
              ▼
┌──────────────────────────────┐     Cruzamento de Dados    ┌──────────────────────────┐
│  Reconciler Engine           │ ◄───────────────────────── │  Base Referência (CSV)   │
└──────────────────────────────┘                            └──────────────────────────┘
              │
              ├──────────────────────────────┐
              ▼                              ▼
┌──────────────────────────┐   ┌──────────────────────────┐
│  output/conciliados.csv  │   │  output/divergentes.csv  │
└──────────────────────────┘   └──────────────────────────┘
```

---

## 📂 Estrutura de Pastas

```text
DocAudit-Pipeline/
├── data/
│   └── samples/
│       ├── base_referencia.csv          # Base oficial simulada para cruzamento
│       └── documentos_extraidos.json    # Lote de documentos extraídos com score
├── output/
│   └── .gitkeep                         # Diretório de relatórios gerados (ignorado no Git)
├── src/
│   ├── __init__.py
│   ├── cli.py                           # Interface de linha de comando e orquestração
│   ├── parser.py                        # Validação de campos, normalização e quarentena
│   └── reconciler.py                    # Motor de cruzamento e detecção de divergências
├── .gitignore                           # Regras de exclusão do controlo de versão
├── LICENSE                              # Licença oficial do projeto (MIT)
├── README.md                            # Documentação técnica
└── requirements.txt                     # Dependências do projeto
```

---

## 🚀 Tecnologias e Design

* **Python 3.9+** — Núcleo desenvolvido utilizando apenas a biblioteca padrão (`json`, `csv`, `pathlib`, `argparse`, `typing`), garantindo zero dependências externas e execução instantânea.
* **Resiliência de Encoding (`utf-8-sig`)** — Tratamento nativo de ficheiros com ou sem *UTF-8 BOM* gerados em ambientes Windows e Linux.
* **Isolamento por Quarentena** — Separação preventiva de dados incompletos ou com baixa confiança para evitar contaminação da base conciliada.

---

## 📦 Como Instalar e Configurar

1. **Clonar o repositório:**
   ```bash
   git clone [https://github.com/mikaelDSO/DocAudit-Pipeline.git](https://github.com/mikaelDSO/DocAudit-Pipeline.git)
   cd DocAudit-Pipeline
   ```

2. *(Opcional)* Criar e ativar um ambiente virtual:
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # Linux/macOS:
   source .venv/bin/activate
   ```

---

## 🧪 Como Executar e Testar

### 🔹 Execução Padrão (Dados de Exemplo)
Na raiz do projeto, execute o pipeline utilizando os lotes de exemplo inclusos:

```bash
python src/cli.py
```

### 🔹 Execução Customizada (Parâmetros via CLI)
Podes apontar para os teus próprios ficheiros e ajustar o rigor do filtro de confiança:

```bash
python src/cli.py --docs caminho/docs.json --ref caminho/base.csv --out output --min-confianca 0.90
```

### 📊 Resultados Esperados na Pasta `output/`
Com os dados padrão em `data/samples/`, o motor classificará os registros da seguinte forma:

* **`output/conciliados.csv`**: Contém `DOC-001` (ID, data e valor conferem exatamente com a base).
* **`output/divergentes.csv`**: Contém `DOC-002` (divergência de valor entre documento e referência) e `DOC-004` (presente na base de referência, mas ausente nos documentos).
* **`output/quarentena.json`**: Contém `DOC-003` (isolado automaticamente por possuir `confianca: 0.62`, abaixo do limite padrão de `0.80`).

---

## 📄 Licença

Este projeto está distribuído sob a licença **MIT**. Consulte o ficheiro [LICENSE](LICENSE) para mais detalhes.