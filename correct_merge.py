#!/usr/bin/env python3
import json
import os

def load_partial(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    # 尝试直接解析，如果失败，可能是没有数组包裹的多个 JSON 对象
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        # 尝试用正则表达式拆分多个 JSON 对象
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
    # 1. 加载 01_meta.json 作为基础结构（包含 vars、characters、years 等）
    partials_dir = 'src/components/game/partials'
    with open(os.path.join(partials_dir, '01_meta.json'), 'r', encoding='utf-8') as f:
        game_data = json.load(f)
    
    # 2. 加载其他 partials 文件作为 steps
    partials_files = [
        '02_Day1_ECAT.json',
        '03_Day2_TikTube.json',
        '04_Day3_Teens.json',
        '05_Day4_Leaker.json',
        '06_Day5_Academic.json',
        '07_Day6_Experiment.json',
        '98_endings.json',
        '99_explainers.json'
    ]
    
    all_steps = []
    for filename in partials_files:
        file_path = os.path.join(partials_dir, filename)
        data = load_partial(file_path)
        if isinstance(data, list):
            all_steps.extend(data)
        else:
            all_steps.append(data)
        print(f"Loaded {filename}: {len(data) if isinstance(data, list) else 1} items")
    
    # 3. 01_meta.json 可能已经包含了部分 steps，让我们检查一下
    if 'steps' in game_data:
        # 如果 01_meta.json 已经有 steps，先保留它，再追加其他 partials
        # 但先清空 steps，然后重新添加
        game_data['steps'] = []
    
    # 添加所有 steps
    game_data['steps'] = all_steps
    
    # 4. 保存结果
    with open('src/components/game/game.json', 'w', encoding='utf-8') as f:
        json.dump(game_data, f, ensure_ascii=False, indent=2)
    
    print(f"\nSuccessfully created game.json!")
    print(f"Total steps: {len(all_steps)}")
    print(f"Keys in game.json: {list(game_data.keys())}")

if __name__ == '__main__':
    main()
