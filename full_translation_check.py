#!/usr/bin/env python3
import json
import os
import csv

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

def check_translations(data, parent_key="", results=None):
    if results is None:
        results = {
            'total_en': 0,
            'total_zh': 0,
            'missing_zh': [],
            'all_translations': []
        }
    
    if isinstance(data, dict):
        for key, value in data.items():
            if key.endswith('@en'):
                results['total_en'] += 1
                base_key = key[:-3]
                zh_key = base_key + '@zh'
                has_zh = zh_key in data
                if has_zh:
                    results['total_zh'] += 1
                    results['all_translations'].append({
                        'location': parent_key,
                        'key': base_key,
                        'en': value,
                        'zh': data[zh_key],
                        'has_zh': True
                    })
                else:
                    results['missing_zh'].append({
                        'location': parent_key,
                        'key': base_key,
                        'en': value
                    })
                    results['all_translations'].append({
                        'location': parent_key,
                        'key': base_key,
                        'en': value,
                        'zh': None,
                        'has_zh': False
                    })
            elif isinstance(value, (dict, list)):
                new_key = f"{parent_key}.{key}" if parent_key else key
                check_translations(value, new_key, results)
    
    elif isinstance(data, list):
        for i, item in enumerate(data):
            new_key = f"{parent_key}[{i}]" if parent_key else f"[{i}]"
            check_translations(item, new_key, results)
    
    return results

def main():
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
    
    all_partials_results = {}
    
    print("=" * 80)
    print("检查所有 partials 文件的翻译状态")
    print("=" * 80)
    
    for filename in partials_files:
        file_path = os.path.join(partials_dir, filename)
        data = load_partial(file_path)
        
        if not data:
            continue
        
        results = check_translations(data)
        all_partials_results[filename] = results
        
        print(f"\n【{filename}】")
        print(f"  text@en 总数: {results['total_en']}")
        print(f"  text@zh 总数: {results['total_zh']}")
        print(f"  缺失翻译: {len(results['missing_zh'])} 个")
        
        if results['missing_zh']:
            print(f"  缺失的翻译:")
            for miss in results['missing_zh']:
                print(f"    - {miss['key']}: {miss['en'][:50]}...")
    
    print("\n" + "=" * 80)
    print("检查 game.json 的翻译状态")
    print("=" * 80)
    
    with open('src/components/game/game.json', 'r', encoding='utf-8') as f:
        game_data = json.load(f)
    
    game_results = check_translations(game_data)
    print(f"\n【game.json】")
    print(f"  text@en 总数: {game_results['total_en']}")
    print(f"  text@zh 总数: {game_results['total_zh']}")
    print(f"  缺失翻译: {len(game_results['missing_zh'])} 个")
    
    if game_results['missing_zh']:
        print(f"  缺失的翻译:")
        for miss in game_results['missing_zh']:
            print(f"    - {miss['location']}.{miss['key']}: {miss['en'][:80]}...")
    
    print("\n" + "=" * 80)
    print("生成 Markdown 报告")
    print("=" * 80)
    
    with open('translation_check_report.md', 'w', encoding='utf-8') as f:
        f.write("# 翻译检查报告\n\n")
        f.write("## 总体概览\n\n")
        
        total_partials_en = sum(r['total_en'] for r in all_partials_results.values())
        total_partials_zh = sum(r['total_zh'] for r in all_partials_results.values())
        total_partials_missing = sum(len(r['missing_zh']) for r in all_partials_results.values())
        
        f.write(f"- Partials 总 text@en: {total_partials_en}\n")
        f.write(f"- Partials 总 text@zh: {total_partials_zh}\n")
        f.write(f"- Partials 缺失翻译: {total_partials_missing}\n")
        f.write(f"- game.json 总 text@en: {game_results['total_en']}\n")
        f.write(f"- game.json 总 text@zh: {game_results['total_zh']}\n")
        f.write(f"- game.json 缺失翻译: {len(game_results['missing_zh'])}\n\n")
        
        f.write("## Partials 文件详情\n\n")
        
        for filename, results in all_partials_results.items():
            f.write(f"### {filename}\n\n")
            f.write(f"- text@en: {results['total_en']}\n")
            f.write(f"- text@zh: {results['total_zh']}\n")
            f.write(f"- 缺失: {len(results['missing_zh'])}\n\n")
            
            if results['missing_zh']:
                f.write("#### 缺失的翻译\n\n")
                for miss in results['missing_zh']:
                    f.write(f"- **{miss['key']}**: {miss['en']}\n\n")
        
        f.write("## game.json 缺失的翻译\n\n")
        if game_results['missing_zh']:
            for miss in game_results['missing_zh']:
                f.write(f"- **{miss['location']}.{miss['key']}**: {miss['en']}\n\n")
        else:
            f.write("game.json 没有缺失的翻译！\n\n")
    
    print("Markdown 报告已生成: translation_check_report.md")
    
    print("\n" + "=" * 80)
    print("生成 CSV 报告")
    print("=" * 80)
    
    with open('translation_check_report.csv', 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['file', 'location', 'key', 'en', 'zh', 'has_zh'])
        writer.writeheader()
        
        for filename, results in all_partials_results.items():
            for trans in results['all_translations']:
                writer.writerow({
                    'file': filename,
                    'location': trans['location'],
                    'key': trans['key'],
                    'en': trans['en'],
                    'zh': trans['zh'] if trans['zh'] else '',
                    'has_zh': 'YES' if trans['has_zh'] else 'NO'
                })
        
        for trans in game_results['all_translations']:
            writer.writerow({
                'file': 'game.json',
                'location': trans['location'],
                'key': trans['key'],
                'en': trans['en'],
                'zh': trans['zh'] if trans['zh'] else '',
                'has_zh': 'YES' if trans['has_zh'] else 'NO'
            })
    
    print("CSV 报告已生成: translation_check_report.csv")

if __name__ == '__main__':
    main()
