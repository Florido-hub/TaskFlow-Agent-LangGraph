# 📊 Relatório de Testes: TaskFlow Assistant

---

## 🧾 Resumo

| 🧪 Teste | ❌ Falhou | ✅ Passou | 🔢 Total | 📈 Aprovação |
|:---------|:--------:|:--------:|:-------:|:-----------:|
| **Answer Relevancy** | 6 | 7 | 13 | 53,8% |

> 📌 **Obs:** **83,3%** dos casos que falharam no Answer Relevancy (5 de 6) foram por **limite de uso do modelo**.

---

## 🔍 Motivos das falhas

| Motivo | Casos | Qtd. | % das falhas |
|:-------|:------|:----:|:------------:|
| ⏳ Limite de uso do Gemini (erro 429) | CR03, AT01, AT02, OP01, OP02 | 5 | 83,3% |
| 🌐 Falha de conexão com a API (DNS) | CD01 | 1 | 16,7% |

---

## 📋 Resultado por caso

| Categoria | ✅ Passou | ❌ Falhou |
|:----------|:---------|:---------|
| Consulta | CD02, CD03, CD04, CD05 | CD01 |
| Criação | CR01, CR02 | CR03 |
| Atualização | — | AT01, AT02 |
| Operação | — | OP01, OP02 |
| Não identificada | 13º caso (`caso12`) | — |

---

## 💡 Conclusão

Nenhuma das falhas foi causada por nota de relevância abaixo do mínimo (0,7). Os 6 casos foram interrompidos por **problemas de infraestrutura** e precisam ser executados novamente para se obter uma avaliação completa.

## 🚀 Próximos passos

1. Adicionar uma pausa entre os testes ou executá-los em grupos menores.
2. Verificar a conexão com a API hospedada no Render.
3. Restaurar a massa de teste antes da nova execução.