# 📋 个人任务看板 (Task Board)

一个基于 Python 的命令行任务管理工具，支持看板式状态管理、数据持久化。

## ✨ 功能特点
- ✅ 添加任务（自动分配 ID）
- 👀 按状态分组查看（待办 / 进行中 / 已完成）
- 🗑️ 删除任务（带二次确认）
- 🔄 移动任务状态（看板流转）
- ✏️ 编辑任务详情（空值保留原内容）
- 📊 统计信息 + 过期任务自动提醒
- 💾 数据自动保存到 JSON 文件

## 🚀 如何运行
1. 确保安装 Python 3.8+
2. 克隆本仓库：`git clone https://github.com/hebi3344/task-board.git`
3. 运行主程序：`python main.py`

## 📁 项目结构
- `main.py` - 主程序入口与交互菜单
- `models.py` - 任务数据模型（对象 ↔ 字典转换）
- `storage.py` - 数据持久化（JSON 文件读写）

## 🛠️ 技术栈
- Python 3.8+
- 标准库（dataclasses, json, os, datetime）
