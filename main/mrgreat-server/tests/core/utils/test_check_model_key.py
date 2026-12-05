"""check_model_key . 

: Konsol Web MrGreatKonfigurasi api_key , LLM . 
 ``"" in modelKey``, modelKey None 
``TypeError: argument of type 'NoneType' is not iterable``, 
 Konfigurasi Kesalahan provider ——
 API key . 
"""
import pytest

from core.utils.util import check_model_key


@pytest.mark.parametrize("model_key", [None, ""])
def test_missing_key_reports_error_instead_of_crashing(model_key):
    """key (None / ), TypeError. """
    msg = check_model_key("LLM", model_key)
    assert msg is not None, " api_key "
    assert "API key " in msg


def test_placeholder_key_reports_error_with_current_value():
    """, , Pengguna. """
    msg = check_model_key("LLM", "api_key")
    assert msg is not None
    assert "API key " in msg
    assert "api_key" in msg


def test_real_key_passes():
    """ key . """
    assert check_model_key("LLM", "sk-abcdef123456") is None


def test_model_type_is_mentioned_in_the_message():
    """. """
    msg = check_model_key("VLLM", None)
    assert "VLLM" in msg
