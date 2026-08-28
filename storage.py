import json
import os
from models import Task

# 1. 定义数据文件夹和文件路径
DATA_DIR = "data"
TASKS_FILE = os.path.join(DATA_DIR, "tasks.json")

# 2. 如果 data 文件夹不存在，就自动创建它
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# 3. 定义保存函数
def save_tasks(tasks: list[Task]):
    """把任务列表保存到 JSON 文件"""
    # 把每个 Task 对象都转换成字典，组成一个字典列表
    tasks_dict = [t.to_dict() for t in tasks]
    # 打开文件，把字典列表以 JSON 格式写入
    with open(TASKS_FILE,"w",encoding="utf-8") as f:
        json.dump(tasks_dict,f,ensure_ascii=False,indent=4)

def load_tasks() -> list[Task]:
    """从 JSON 文件读取任务列表，如果没有文件则返回空列表"""
    # 1. 判断文件是否存在
    if not os.path.exists(TASKS_FILE):
        return []
    # 2. 打开文件，读取 JSON 数据
    with open(TASKS_FILE,"r",encoding="utf-8") as f:
        tasks_dict = json.load(f)
    # 3. 把字典列表转为 Task 对象列表
    return [Task.from_dict(d) for d in tasks_dict]

