import json
from pathlib import Path
import pytest
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase

from application.chatbot.agent import _modo_interativo

from tests.config.juiz import obter_juiz

JUIZ_MODEL = obter_juiz()


'''
Necessário configurar o juiz e também catalogar um golden_dataset.json
e exporta-lo para ser executado pelos testes

caminho_json = Path(__file__).resolve().parent / "dataset" / "golden_dataset.json"
dataset = json.loads(caminho_json.read_text(encoding="utf-8"))
'''

@pytest.mark.parametrize("caso") #,dataset)
def test_answer_relevancy(caso):
    resposta = _modo_interativo(caso["input"])

    teste = LLMTestCase(
        input=caso["input"],
        actual_output=resposta
    )

    '''metric = AnswerRelevancyMetric(
        threshold=0.7,
        model=UIZ_MODEL,
        include_reason=True
    )

    assert_test(test_case=teste, metrics=[metric])'''