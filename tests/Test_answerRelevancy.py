import json
import time
from pathlib import Path
from uuid import UUID, uuid4

import pytest
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase

from application.chatbot.agent import perguntar
from application.chatbot.graph import build_graph

from tests.config.juiz import obter_juiz

JUIZ_MODEL = obter_juiz()

caminho_json = Path(__file__).resolve().parent/ "config" / "golden_dataset.json"
dataset = json.loads(caminho_json.read_text(encoding="utf-8"))

PAUSA_SEGUNDOS = 30

@pytest.fixture(autouse=True)
def pausa_entre_testes():
    yield
    time.sleep(PAUSA_SEGUNDOS)

@pytest.mark.parametrize("caso",dataset)
def test_answer_relevancy(caso):
    sessao = str(uuid4())
    graph = build_graph()

    resposta = perguntar(graph,caso["input"], sessao)
    result = resposta['messages'][-1].text

    teste = LLMTestCase(
        input=caso["input"],
        actual_output=result
    )

    metric = AnswerRelevancyMetric(
        threshold=0.7,
        model=JUIZ_MODEL,
        include_reason=True
    )

    assert_test(test_case=teste, metrics=[metric])