#!/usr/bin/env python3
import json
import os

def build_translation_map(data, translation_map=None):
    """从 data 中构建英文→中文的翻译映射"""
    if translation_map is None:
        translation_map = {}
    
    if isinstance(data, dict):
        # 先查找 @en 和 @zh 配对的情况
        keys = list(data.keys())
        for key in keys:
            if key.endswith('@en'):
                base_key = key[:-3]
                zh_key = base_key + '@zh'
                if zh_key in data and data[key]:
                    translation_map[data[key]] = data[zh_key]
        # 递归处理
        for value in data.values():
            build_translation_map(value, translation_map)
    elif isinstance(data, list):
        for item in data:
            build_translation_map(item, translation_map)
    
    return translation_map

def apply_translations(data, translation_map):
    """将翻译应用到 data 中"""
    if isinstance(data, dict):
        result = dict(data)
        # 查找需要翻译的键
        keys = list(result.keys())
        for key in keys:
            if key.endswith('@en'):
                base_key = key[:-3]
                zh_key = base_key + '@zh'
                # 如果还没有 @zh 翻译，尝试从映射中添加
                if zh_key not in result and result[key] in translation_map:
                    result[zh_key] = translation_map[result[key]]
            # 递归处理
            result[key] = apply_translations(result[key], translation_map)
        return result
    elif isinstance(data, list):
        return [apply_translations(item, translation_map) for item in data]
    else:
        return data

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

def main():
    # 1. 从 c5333a1 的 game.json 中提取翻译映射
    with open('/tmp/game_full_zh.json', 'r', encoding='utf-8') as f:
        game_data = json.load(f)
    
    translation_map = build_translation_map(game_data)
    print(f"从 game.json 中提取了 {len(translation_map)} 个翻译")
    
    # 2. 应用翻译到所有 partials 文件
    partials_dir = 'src/components/game/partials'
    partials_files = [
        '01_meta.json',
        '02_Day1_ECAT.json',
        '03_Day2_TikTube.json',
        '04_Day3_Teens.json',
        '05_Day4_Leaker.json',
        '06_Day5_Academic.json',
        '07_Day6_Experiment.json',
        '98_endings.json',
        '99_explainers.json'
    ]
    
    for filename in partials_files:
        file_path = os.path.join(partials_dir, filename)
        print(f"\n处理 {filename}...")
        
        data = load_partial(file_path)
        if not data:
            continue
        
        translated_data = apply_translations(data, translation_map)
        
        # 保存
        with open(file_path, 'w', encoding='utf-8') as f:
            if isinstance(translated_data, list) and len(translated_data) == 1:
                json.dump(translated_data[0], f, ensure_ascii=False, indent=2)
            else:
                json.dump(translated_data, f, ensure_ascii=False, indent=2)
        
        print(f"  已保存")

if __name__ == '__main__':
    main()
