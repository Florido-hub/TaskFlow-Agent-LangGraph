import json
from pathlib import Path
import pytest
from deepeval import assert_test
from deepeval.metrics import FaithfulnessMetric
from deepeval.test_case import LLMTestCase

from application.chatbot.agent import _modo_interativo

from tests.config.juiz import obter_juiz

JUIZ_MODEL = obter_juiz()

'''
JUIZ_MODEL = obter_juiz()

caminho_json = Path(__file__).resolve().parent / "dataset" / "golden_dataset.json"
dataset = json.loads(caminho_json.read_text(encoding="utf-8"))'''

@pytest.mark.parametrize("caso")#, dataset)
def test_faithfulness(caso):
    resposta = _modo_interativo(caso["input"])

    teste = LLMTestCase(
        input=caso["input"],
        actual_output=resposta,
        retrieval_context=caso.get("retrieval_context", [])
    )
    '''
    metric = FaithfulnessMetric(
        threshold=0.8,
        model=JUIZ_MODEL
    )

    assert_test(test_case=teste, metrics=[metric])'''