#!/usr/bin/env python3
import json
import os

def load_partial(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        objects = []
        stack = 0
        start = 0
        for i, char in enumerate(content):
            if char == '{':
                if stack == 0:
                    start = i
                stack += 1
            elif char == '}':
                stack -= 1
                if stack == 0:
                    obj_str = content[start:i+1]
                    try:
                        obj = json.loads(obj_str)
                        objects.append(obj)
                    except:
                        pass
        return objects

def merge_translations(base_obj, translation_obj):
    """递归地将 translation_obj 中的 @zh 翻译合并到 base_obj"""
    if isinstance(base_obj, dict):
        result = dict(base_obj)
        for key, value in translation_obj.items():
            if key not in result:
                result[key] = value
            elif key.endswith('@zh'):
                result[key] = value
            elif isinstance(value, (dict, list)):
                result[key] = merge_translations(result[key], value)
        return result
    elif isinstance(base_obj, list):
        result = list(base_obj)
        for i in range(min(len(result), len(translation_obj))):
            if isinstance(translation_obj[i], (dict, list)):
                result[i] = merge_translations(result[i], translation_obj[i])
        if len(translation_obj) > len(result):
            result.extend(translation_obj[len(result):])
        return result
    else:
        return base_obj

def main():
    partials_dir = 'src/components/game/partials'
    
    # 1. 加载 01_meta.json 获取 vars、characters、years
    with open(os.path.join(partials_dir, '01_meta.json'), 'r', encoding='utf-8') as f:
        content = f.read()
    
    meta_data = {}
    # 找到 vars 并提取
    vars_start = content.find('"vars": {')
    if vars_start != -1:
        stack = 0
        i = vars_start + len('"vars": {') - 1
        while i < len(content):
            if content[i] == '{':
                stack += 1
            elif content[i] == '}':
                stack -= 1
                if stack == 0:
                    vars_end = i + 1
                    vars_str = content[vars_start:vars_end]
                    vars_str = '{' + vars_str + '}'
                    vars_data = json.loads(vars_str)
                    meta_data['vars'] = vars_data['vars']
                    break
            i += 1
    
    chars_start = content.find('"characters": {')
    if chars_start != -1:
        stack = 0
        i = chars_start + len('"characters": {') - 1
        while i < len(content):
            if content[i] == '{':
                stack += 1
            elif content[i] == '}':
                stack -= 1
                if stack == 0:
                    chars_end = i + 1
                    chars_str = content[chars_start:chars_end]
                    chars_str = '{' + chars_str + '}'
                    chars_data = json.loads(chars_str)
                    meta_data['characters'] = chars_data['characters']
                    break
            i += 1
    
    years_start = content.find('"years": {')
    if years_start != -1:
        stack = 0
        i = years_start + len('"years": {') - 1
        while i < len(content):
            if content[i] == '{':
                stack += 1
            elif content[i] == '}':
                stack -= 1
                if stack == 0:
                    years_end = i + 1
                    years_str = content[years_start:years_end]
                    years_str = '{' + years_str + '}'
                    years_data = json.loads(years_str)
                    meta_data['years'] = years_data['years']
                    break
            i += 1
    
    # 2. 构建基础 game_data，先用原始的能工作的结构
    with open('/tmp/game_original.json', 'r', encoding='utf-8') as f:
        game_data = json.load(f)
    
    # 合并 vars、characters、years 的翻译
    for key in ['vars', 'characters', 'years']:
        if key in meta_data:
            game_data[key] = merge_translations(game_data[key], meta_data[key])
    
    # 3. 加载 steps
    steps_files = [
        '02_Day1_ECAT.json',
        '03_Day2_TikTube.json',
        '04_Day3_Teens.json',
        '05_Day4_Leaker.json',
        '06_Day5_Academic.json',
        '07_Day6_Experiment.json'
    ]
    
    all_steps = []
    for filename in steps_files:
        file_path = os.path.join(partials_dir, filename)
        data = load_partial(file_path)
        if isinstance(data, list):
            all_steps.extend(data)
        else:
            all_steps.append(data)
        print(f"Loaded {filename}: {len(data) if isinstance(data, list) else 1} items")
    
    game_data['steps'] = all_steps
    
    # 4. 加载 endings 和 explainers
    # 加载 98_endings.json
    endings_file = os.path.join(partials_dir, '98_endings.json')
    with open(endings_file, 'r', encoding='utf-8') as f:
        endings_data = json.load(f)
    game_data['endings'] = endings_data['endings']
    print("Loaded 98_endings.json")
    
    # 加载 99_explainers.json
    explainers_file = os.path.join(partials_dir, '99_explainers.json')
    with open(explainers_file, 'r', encoding='utf-8') as f:
        explainers_data = json.load(f)
    game_data['explainers'] = explainers_data['explainers']
    print("Loaded 99_explainers.json")
    
    # 5. 保存结果
    with open('src/components/game/game.json', 'w', encoding='utf-8') as f:
        json.dump(game_data, f, ensure_ascii=False, indent=2)
    
    print(f"\nSuccessfully created game.json!")
    print(f"Total steps: {len(all_steps)}")
    print(f"Keys in game.json: {list(game_data.keys())}")

if __name__ == '__main__':
    main()
