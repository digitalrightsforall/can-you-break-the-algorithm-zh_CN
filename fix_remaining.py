#!/usr/bin/env python3
import json

# 翻译映射
translation_map = {
    "Thanks.": "谢谢。",
    "Looking forward.": "期待。",
    "Sure.": "好的。",
    "No way.": "没门。"
}

# 处理 07_Day6_Experiment.json
with open('src/components/game/partials/07_Day6_Experiment.json', 'r', encoding='utf-8') as f:
    content = f.read()

# 替换所有缺失的翻译
for en, zh in translation_map.items():
    # 查找模式："text@en" : "Thanks.", ... 没有 @zh
    old_pattern = f'"text@en" : "{en}",\n      "text@es":'
    new_pattern = f'"text@en" : "{en}",\n      "text@es":'
    
    # 先检查是否需要添加 @zh
    check_pattern = f'"text@en" : "{en}",'
    if check_pattern in content and f'"text@zh": "{zh}"' not in content:
        # 找到需要插入的位置
        lines = content.split('\n')
        new_lines = []
        i = 0
        while i < len(lines):
            new_lines.append(lines[i])
            if f'"text@en" : "{en}",' in lines[i]:
                # 找到 text@de 行
                j = i + 1
                while j < len(lines) and 'text@de' not in lines[j]:
                    new_lines.append(lines[j])
                    j += 1
                if j < len(lines):
                    new_lines.append(lines[j])
                    # 添加 text@zh
                    indent = lines[j].split('"text@de"')[0]
                    new_lines.append(f'{indent}"text@zh": "{zh}",')
                    i = j
            i += 1
        content = '\n'.join(new_lines)

with open('src/components/game/partials/07_Day6_Experiment.json', 'w', encoding='utf-8') as f:
    f.write(content)

print("已补充 07_Day6_Experiment.json 的缺失翻译")
