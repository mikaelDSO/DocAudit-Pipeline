@'
# DocAudit-Pipeline 📄🔍

![python](https://img.shields.io/badge/python-3.9%2B-blue)
![licenca](https://img.shields.io/badge/licen%C3%A7a-MIT-green)
![status](https://img.shields.io/badge/status-active-orange)
![dominio](https://img.shields.io/badge/dom%C3%ADnio-ETL%20%26%20Auditoria-informational)

Pipeline modular em **Python** para ingestão, validação de confiança, quarentena e conciliação de dados entre documentos extraídos e bases de referência.

---

## 🏗️ Fluxo do Pipeline

```text
[ Documentos Extraídos (JSON) ] ──► [ Validação & Quarentena ] ──► [ Conciliação vs. Referência (CSV) ]
                                                                             │
                                                                             ▼
                                                              [ conciliados.csv | divergentes.csv | quarentena.json ]