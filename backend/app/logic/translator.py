import requests
import os

# 禁用系统代理
os.environ["http_proxy"] = ""
os.environ["https_proxy"] = ""
os.environ["HTTP_PROXY"] = ""
os.environ["HTTPS_PROXY"] = ""

def translate_mymemory(query):
    url = "https://api.mymemory.translated.net/get"
    params = {"q": query, "langpair": "zh|en"}
    response = requests.get(url, params=params,proxies={"http": None, "https": None})
    return response.json()["responseData"]["translatedText"]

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

# if __name__ == "__main__":
#     print(translate_mymemory("定位系统"))