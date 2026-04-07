from flask import Blueprint, request, jsonify
from ..logic.translator import translate_mymemory,format_variable_names  # 注意是logic.routes，不是app.logic了！


translator_bp = Blueprint('translator', __name__)

@translator_bp.route('/translate', methods=['POST'])
def translate():
    data = request.json
    text = data.get('text', '')
    if not text:
        return jsonify({'error': 'No text provided'}), 400

    translated = translate_mymemory(text)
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
