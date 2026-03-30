from examples.agent_automation.tools import calculator, summarize_text_stub, word_count


def test_calculator():
    assert calculator.invoke({"expression": "2 + 2"}) == "4"


def test_word_count():
    assert word_count.invoke({"text": "a b c"}) == 3


def test_summarize_stub():
    t = "First sentence. Second sentence. Third here."
    s = summarize_text_stub(t, max_sentences=2)
    assert "First" in s and "Second" in s
