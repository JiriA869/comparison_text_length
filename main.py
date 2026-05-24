from utils import compare_two_text_length

"""
This program asks for two user's text string and writes their difference. 
"""

longer_text = input("Zadejte delší slovo:\n")
shorter_text = input("Zadejte kratší slovo:\n")

print(f"Slova se liší délkou o {compare_two_text_length(longer_text, shorter_text)} znaků")
