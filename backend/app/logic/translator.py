import requests
import os

TRANSLATE_URL = os.environ.get(
    "LIBRETRANSLATE_URL", "https://translate.disroot.org/translate"
)

class TranslationError(Exception):
    pass


def translate_text(query):
    """使用 LibreTranslate 将中文翻译为英文，无需额外依赖。"""
    try:
        response = requests.post(
            TRANSLATE_URL,
            json={"q": query, "source": "zh", "target": "en", "format": "text"},
            timeout=(5, 20),
        )
        response.raise_for_status()
        data = response.json()
    except (requests.RequestException, ValueError) as exc:
        raise TranslationError("翻译服务暂时不可用，请稍后重试") from exc

    translated = data.get("translatedText") if isinstance(data, dict) else None
    if not isinstance(translated, str) or not translated.strip() or data.get("error"):
        raise TranslationError("翻译服务未返回有效结果，请稍后重试")
    return translated.strip()

def format_variable_names(phrase):
    words = phrase.strip().lower().split()
    camelCase = words[0] + ''.join(w.capitalize() for w in words[1:])
    PascalCase = ''.join(w.capitalize() for w in words)
    snake_case = '_'.join(words)
    SCREAMING_SNAKE_CASE = '_'.join(words).upper()
    kebab_case = '-'.join(words)
    HungarianNotation = 'str' + ''.join(w.capitalize() for w in words)  # 假设是字符串类型
    Train_Case = '-'.join(w.capitalize() for w in words)
    return {
        "camelCase": camelCase,
        "PascalCase": PascalCase,
        "snake_case": snake_case,
        "SCREAMING_SNAKE_CASE": SCREAMING_SNAKE_CASE,
        "kebab-case": kebab_case,
        "HungarianNotation": HungarianNotation,
        "Train-Case": Train_Case
    }
