#!/usr/bin/env python3
import json

def count_zh(data):
    count = 0
    if isinstance(data, dict):
        for key in data.keys():
            if key.endswith('@zh'):
                count += 1
        for value in data.values():
            count += count_zh(value)
    elif isinstance(data, list):
        for item in data:
            count += count_zh(item)
    return count

with open('/tmp/game_with_zh.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

zh_count = count_zh(data)
print(f"总共 {zh_count} 个 @zh 翻译")
print(f"keys: {list(data.keys())[:10]}")
