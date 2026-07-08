# PBL – Aula 17
# Integração Contínua, Qualidade Automatizada, Métricas e Gestão de Defeitos

## Integrantes

- Caio Assmann

---

# 1. Repositório da Atividade

| Item | Descrição |
|------|-----------|
| Nome do repositório | localeats-ci-laboratorio |
| Link do repositório | https://github.com/CaioAssmann03/localeats-ci-laboratorio |

## Estrutura do projeto

```text
localeats-ci-laboratorio/
│
├── app/
│   └── order.py
│
├── tests/
│   └── test_order.py
│
├── .github/
│   └── workflows/
│       └── quality.yml
│
├── requirements.txt
├── pytest.ini
└── README.md
```

---

# 2. Planejamento da Funcionalidade

| Item | Descrição |
|------|-----------|
| Título da Issue | Implementar cálculo do valor total do pedido |
| Objetivo da funcionalidade | Desenvolver uma função responsável por calcular o valor total de um pedido somando todos os preços informados. |
| Link da Issue | https://github.com/CaioAssmann03/localeats-ci-laboratorio/issues/1 |

---

# 3. Teste Automatizado

| Item | Descrição |
|------|-----------|
| Tipo de teste | Unitário (Pytest) |
| Objetivo do teste | Garantir que a função calcule corretamente o valor total do pedido e trate listas vazias. |
| Link do teste | https://github.com/CaioAssmann03/localeats-ci-laboratorio/blob/main/tests/test_order.py |

## Código do teste

```python
from app.order import calculate_order_total

def test_calculate_order_total():
    prices = [10.0, 20.0, 30.0]
    assert calculate_order_total(prices) == 60.0

def test_empty_order():
    prices = []
    assert calculate_order_total(prices) == 0
```

---

# 4. Pipeline de Integração Contínua

| Item | Descrição |
|------|-----------|
| Nome do Workflow | Quality Pipeline |
| Evento | Push |
| Workflow | https://github.com/CaioAssmann03/localeats-ci-laboratorio/blob/main/.github/workflows/quality.yml |
| Execução | https://github.com/CaioAssmann03/localeats-ci-laboratorio/actions/runs/28904254900 |

## Código do Workflow

```yaml
name: Quality Pipeline

on:
  push:

jobs:
  test:

    runs-on: ubuntu-latest

    steps:

      - uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.12'

      - name: Instalar dependências
        run: |
          pip install -r requirements.txt

      - name: Executar testes
        run: |
          pytest
```

---

# 5. Indicadores de Qualidade

| Indicador | Valor |
|-----------|-------|
| Testes executados | 2 |
| Testes aprovados | 2 |
| Testes com falha | 0 |
| Status do Pipeline | ✅ Success |

---

# 6. Registro de Defeito

| Item | Descrição |
|------|-----------|
| Título | Erro ao calcular pedido vazio |
| Severidade | Baixa |
| Link | https://github.com/CaioAssmann03/localeats-ci-laboratorio/issues/2 |

## Descrição

Durante o desenvolvimento foi identificado que pedidos sem itens precisavam retornar o valor **0** para evitar inconsistências no cálculo do total. O defeito foi identificado por meio dos testes automatizados e corrigido implementando o tratamento para listas vazias.

---

# Evidências

## Issues criadas

- Implementar cálculo do valor total do pedido
- Erro ao calcular pedido vazio

## Pipeline executado

Status: **Success**

Todos os testes foram executados automaticamente pelo GitHub Actions.

## Resultado dos testes

```
============================= test session starts =============================

collected 2 items

tests/test_order.py ..

============================= 2 passed =============================
```

---

# Conclusão

A atividade permitiu aplicar conceitos de Integração Contínua utilizando GitHub Actions para automatizar a execução dos testes sempre que ocorre um push no repositório. Além disso, foi utilizado o GitHub Issues para registrar uma funcionalidade e um defeito, proporcionando maior rastreabilidade e organização do desenvolvimento. Os testes automatizados garantiram a validação da funcionalidade implementada, demonstrando a importância da automação na melhoria da qualidade do software.
