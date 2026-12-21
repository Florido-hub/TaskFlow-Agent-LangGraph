# 📊 Relatório de Testes: TaskFlow Assistant

---

## 🧾 Resumo

| 🧪 Teste | ❌ Falhou | ✅ Passou | 🔢 Total | 📈 Aprovação |
|:---------|:--------:|:--------:|:-------:|:-----------:|
| **Answer Relevancy** | 6 | 7 | 13 | 53,8% |
| **Faithfulness** | 8 | 5 | 13 | 38,5% |
| **GEval** | 11 | 2 | 13 | 15,4% |
| **Total** | **25** | **14** | **39** | **35,9%** |

> 📌 **Obs:** **83,3%** dos casos que falharam no Answer Relevancy (5 de 6) foram por **limite de uso do modelo**.
>
> 📌 **Obs:** No Faithfulness, **62,5%** das falhas foram por conexão (5 de 8) e **37,5%** por indisponibilidade do modelo (3 de 8).
>
> 📌 **Obs:** No GEval, **90,9%** das falhas foram por infraestrutura (10 de 11) e **9,1%** pela automação (1 de 11).

---

## 🔍 Motivos das falhas

| Motivo | Answer Relevancy | Faithfulness | GEval | Total | % das falhas |
|:-------|:----------------:|:------------:|:-----:|:-----:|:------------:|
| 🌐 Conexão de rede (DNS) | 1 | 5 | 5 | 11 | 44% |
| 🔥 Modelo sobrecarregado (503) | 0 | 3 | 5 | 8 | 32% |
| ⏳ Limite de uso do modelo (429) | 5 | 0 | 0 | 5 | 20% |
| ⌨️ Confirmação manual no teste | 0 | 0 | 1 | 1 | 4% |

---

## 📋 Resultado por caso

| Caso | Categoria | Answer Relevancy | Faithfulness | GEval |
|:----:|:----------|:----------------:|:------------:|:-----:|
| CD01 | Consulta | ❌ DNS | ❌ 503 | ❌ DNS |
| CD02 | Consulta | ✅ | ✅ | ❌ DNS |
| CD03 | Consulta | ✅ | ✅ | ❌ 503 |
| CD04 | Consulta | ✅ | ❌ 503 | ❌ 503 |
| CD05 | Consulta | ✅ | ✅ | ✅ |
| CR01 | Criação | ✅ | ❌ 503 | ✅ |
| CR02 | Criação | ✅ | ✅ * | ❌ 503 |
| CR03 | Criação | ❌ 429 | ✅ | ❌ 503 |
| AT01 | Atualização | ❌ 429 | ❌ DNS | ❌ 503 |
| AT02 | Atualização | ❌ 429 | ❌ DNS | ❌ DNS |
| OP01 | Operação | ❌ 429 | ❌ DNS | ❌ DNS |
| OP02 | Operação | ❌ 429 | ❌ DNS | ❌ DNS |
| EX01 | Exclusão | ✅ | ❌ DNS | ❌ Confirmação |

\* **CR02 (Faithfulness):** considerado aprovado. A reprovação original (nota 0,0) veio de um erro na massa de teste, que informava a data de vencimento como opcional.

---
