from deep_translator import GoogleTranslator
from translate import Translator as OfflineTranslator

text = "一個漂亮的女孩"

print("--- Testing deep_translator ---")
try:
    translator = GoogleTranslator(source='auto', target='en')
    translated = translator.translate(text)
    print(f"Original: {text}")
    print(f"Translated: {translated}")
except Exception as e:
    print(f"Error: {e}")

print("\n--- Testing translate library ---")
try:
    translator = OfflineTranslator(to_lang="en", from_lang="zh")
    translated = translator.translate(text)
    print(f"Original: {text}")
    print(f"Translated: {translated}")
except Exception as e:
    print(f"Error: {e}")
