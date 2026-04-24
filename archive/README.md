# 归档文件说明

本目录包含中文本地化过程中的临时文件和备份文件，仅用于历史参考和备用。

## 目录结构

```
archive/
├── README.md          # 本说明文件
├── merge_scripts/     # 合并脚本文件
└── backup_files/      # 备份文件
```

## merge_scripts/ - 合并脚本

本目录包含用于合并中文翻译到 game.json 的各种 Python 脚本。这些脚本是在本地化过程中尝试不同合并策略时创建的。

### 脚本列表
- `add_zh_translations.py`
- `analyze_game_json.py`
- `combine_partials_and_merge_zh.py`
- `correct_merge.py`
- `extract_and_merge_01_meta.py`
- `final_merge.py`
- `final_merge_zh.py`
- `fix_01_meta.py`
- `merge_json.py`
- `merge_partials_to_game.py`
- `merge_zh_from_partials.py`
- `real_final_merge.py`
- `simple_01_meta_fix.py`
- `simple_merge.py`
- `simple_verify.py`
- `smart_merge_partials.py`
- `ultimate_merge.py`

### 说明
最终成功的合并方案是将 partials 目录中的中文翻译合并到 game.json 中，使用了多个脚本逐步调试和完善。

## backup_files/ - 备份文件

本目录包含 game.json 的备份文件，用于在本地化过程中回滚和参考。

### 文件列表
- `game.64fd37d.json` - git 提交 64fd37d 时的 game.json 备份
- `game.back.json` - 某个时间点的备份
- `game.original.json` - 原始英文版本的 game.json

### 说明
这些备份文件用于确保在合并过程中不会丢失原始数据，可以随时回滚到之前的状态。

## 注意事项
1. 归档文件仅用于历史参考，不应用于生产环境
2. 如果需要重新合并翻译，请参考 changenote.md 中的最终方案
3. 归档目录可以安全删除，不会影响当前项目的正常运行
