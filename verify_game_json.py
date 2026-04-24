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

with open('src/components/game/game.json', 'r', encoding='utf-8') as f:
    game_data = json.load(f)

print("game.json 结构检查:")
print(f"  keys: {list(game_data.keys())}")
print(f"  vars: {'vars' in game_data}")
print(f"  characters: {'characters' in game_data}")
print(f"  years: {'years' in game_data}")
print(f"  steps: {'steps' in game_data}")
print(f"  steps 数量: {len(game_data.get('steps', []))}")
zh_count = count_zh(game_data)
print(f"  @zh 翻译数量: {zh_count}")
