from flask import Blueprint, request, jsonify
from ..logic.translator import TranslationError, translate_text, format_variable_names


translator_bp = Blueprint('translator', __name__)

@translator_bp.route('/translate', methods=['POST'])
def translate():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({'error': 'Expected a JSON object'}), 400
    text = data.get('text', '')
    if not isinstance(text, str) or not text.strip():
        return jsonify({'error': 'No text provided'}), 400

    try:
        translated = translate_text(text.strip())
    except TranslationError as exc:
        return jsonify({'error': str(exc)}), 502
    processor = format_variable_names(translated)
    return jsonify({
        'translated_text': translated,
        'variable_formats': processor
    })

# 将中文和英文对齐
def align_words(chinese: str, english: str):
    import math

    chinese_len = len(chinese)
    english_words = english.split()

    if not chinese or not english_words:
        return []

    # 平均每段中文字符数
    avg_len = math.ceil(chinese_len / len(english_words))

    result = []
    i = 0
    for word in english_words:
        part = chinese[i:i+avg_len]
        result.append((part, word))
        i += avg_len

    return result
