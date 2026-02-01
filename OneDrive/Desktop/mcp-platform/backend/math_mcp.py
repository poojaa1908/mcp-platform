import re

def run(text: str):
    nums = list(map(int, re.findall(r"\d+", text)))
    return f"Sum = {sum(nums)}"
