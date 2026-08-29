from storage import load_tasks, save_tasks
from models import Task
from datetime import datetime

def show_menu():
    """打印菜单选项"""
    print("\n" + "=" * 30)
    print("        📋 个人任务看板")
    print("=" * 30)
    print("1. 查看所有任务")
    print("2. 添加新任务")
    print("3. 删除任务")
    print("4. 移动任务（更改状态）")
    print("5. 编辑任务")
    print("6. 查看统计信息")
    print("7. 退出并保存")
    print("=" * 30)

def show_tasks(tasks: list[Task]):
    """展示所有任务，按状态分组"""
    # 1. 如果任务列表为空，直接提示并返回
    if not tasks:
        print("📭 当前没有任何任务，快去添加吧！")
        return

    # 2. 按状态分组：把任务放进对应的状态桶里
    status_group = {"待办": [],"进行中": [],"已完成": []}
    for t in tasks:
        if t.status in status_group:
            status_group[t.status].append(t)

    # 3. 遍历每个状态桶，打印出来
    for status, task_list in status_group.items():
        print(f"\n【{status}】（共 {len(task_list)} 个）")
        if not task_list:
            print("  (空)")
        else:
            for t in task_list:
                print(f"  📌 ID:{t.id} | {t.title} | 优先级:{t.priority} | 截止:{t.deadline}")

def add_task(tasks: list[Task]):
    """交互式添加任务"""
    print("\n--- 添加新任务 ---")

    # 1. 自动生成唯一编号 ID
    if tasks:
        new_id = max(t.id for t in tasks) + 1
    else:
        new_id = 1
    print(f"📌 系统将分配 ID 为: {new_id}")

    # 2. 获取用户输入
    title = input("请输入标题: ").strip()
    if not title:
        print("❌ 标题不能为空！")
        return

    description = input("请输入描述: ").strip()
    priority = input("请输入优先级 (高/中/低，直接回车默认中): ").strip()
    if priority not in ["高", "中", "低"]:
        priority = "中"

    deadline = input("请输入截止日期 (格式 YYYY-MM-DD，例如 2026-12-31): ").strip()
    # 简单验证日期格式：如果输入格式不对，程序会报错提示，不让继续
    try:
        datetime.strptime(deadline, "%Y-%m-%d")
    except ValueError:
        print("❌ 日期格式错误，请使用 YYYY-MM-DD 格式")
        return

    # 3. 获取当前时间作为创建时间
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # 4. 创建新任务对象并加入列表
    new_task = Task(new_id, title, description, "待办", priority, deadline, now)
    tasks.append(new_task)
    print(f"✅ 任务 '{title}' 添加成功！当前共有 {len(tasks)} 个任务")

def show_stats(tasks: list[Task]):
    """统计信息 + 过期提醒"""
    print("\n--- 📊 统计信息 ---")

    total = len(tasks)
    if total == 0:
        print("暂无任务，快去添加吧！")
        return

    # 1. 统计各状态数量
    status_counts = {"待办": 0, "进行中": 0, "已完成": 0}
    overdue_count = 0
    today = datetime.now().date()

    # 2. 遍历所有任务，进行统计
    for t in tasks:
        # 统计状态
        if t.status in status_counts:
            status_counts[t.status] += 1

        # 统计过期（只针对未完成的任务）
        if t.status != "已完成":
            try:
                deadline_date = datetime.strptime(t.deadline, "%Y-%m-%d").date()
                if deadline_date < today:
                    overdue_count += 1
            except ValueError:
                # 如果日期格式不对，跳过这个任务，不计数（防止程序崩溃）
                pass

    # 3. 打印统计结果
    print(f"📌 总任务数: {total}")
    print(f"  - 待办: {status_counts['待办']}")
    print(f"  - 进行中: {status_counts['进行中']}")
    print(f"  - 已完成: {status_counts['已完成']}")

    # 4. 打印过期提醒（带表情符号，更醒目）
    if overdue_count > 0:
        print(f"⚠️  有 {overdue_count} 个任务已过期（未完成且截止日期已过）！快去处理吧！")
    else:
        print("🎉 没有过期任务，继续保持！")

def delete_task(tasks: list[Task]):
    """根据 ID 删除任务"""
    print("\n--- 删除任务 ---")

    # 1. 获取用户输入的 ID（并处理输入非数字的情况）
    try:
        task_id = int(input("请输入要删除的任务 ID: ").strip())
    except ValueError:
        print("❌ ID 必须是数字！")
        return

    # 2. 遍历列表，查找匹配的 ID
    for i, t in enumerate(tasks):
        if t.id == task_id:
            # 找到了！先显示任务信息，让用户二次确认
            print(f"📌 找到任务：ID:{t.id} | {t.title} | 状态:{t.status}")
            confirm = input(f"确认删除该任务吗？(y/n): ").strip().lower()
            if confirm == 'y' or confirm == 'yes':
                # 从列表中移除（通过索引 i）
                deleted = tasks.pop(i)
                print(f"✅ 已删除任务 '{deleted.title}'")
            else:
                print("已取消删除")
            # 无论是否删除，找到后都要 return，结束函数
            return

    # 3. 如果遍历完整个列表都没找到匹配的 ID
    print(f"❌ 没有找到 ID 为 {task_id} 的任务")

def move_task(tasks: list[Task]):
    """更改任务状态（移动看板）"""
    print("\n--- 移动任务 ---")

    # 1. 获取用户输入的 ID
    try:
        task_id = int(input("请输入要移动的任务 ID: ").strip())
    except ValueError:
        print("❌ ID 必须是数字！")
        return

    # 2. 在列表中查找该任务
    for t in tasks:
        if t.id == task_id:
            # 找到了！显示当前状态
            print(f"📌 找到任务：{t.title} | 当前状态：{t.status}")
            # 获取新状态
            new_status = input("请输入新状态 (待办/进行中/已完成): ").strip()
            if new_status not in ["待办", "进行中", "已完成"]:
                print("❌ 状态必须为：待办/进行中/已完成")
                return
            # 更新状态
            t.status = new_status
            print(f"✅ 任务 '{t.title}' 已移至 '{new_status}'")
            return

    # 3. 如果遍历完都没找到
    print(f"❌ 没有找到 ID 为 {task_id} 的任务")

def edit_task(tasks: list[Task]):
    """编辑任务详情（标题、描述、优先级、截止日期）"""
    print("\n--- 编辑任务 ---")
    print("💡 提示：直接按回车保留原值")

    # 1. 获取用户输入的 ID
    try:
        task_id = int(input("请输入要编辑的任务 ID: ").strip())
    except ValueError:
        print("❌ ID 必须是数字！")
        return

    # 2. 在列表中查找该任务
    for t in tasks:
        if t.id == task_id:
            # 找到了！显示当前信息
            print(f"\n📌 正在编辑任务：{t.title}")
            print(f"   当前描述：{t.description}")
            print(f"   当前优先级：{t.priority}")
            print(f"   当前截止日期：{t.deadline}")

            # 3. 逐项获取新值（空输入则保留原值）
            new_title = input(f"\n新标题 ({t.title}): ").strip()
            if new_title:
                t.title = new_title

            new_desc = input(f"新描述 ({t.description}): ").strip()
            if new_desc:
                t.description = new_desc

            new_priority = input(f"新优先级 ({t.priority}): ").strip()
            if new_priority:
                if new_priority in ["高", "中", "低"]:
                    t.priority = new_priority
                else:
                    print("❌ 优先级无效，保留原值")

            new_deadline = input(f"新截止日期 ({t.deadline}): ").strip()
            if new_deadline:
                try:
                    datetime.strptime(new_deadline, "%Y-%m-%d")
                    t.deadline = new_deadline
                except ValueError:
                    print("❌ 日期格式错误，保留原值")

            print(f"✅ 任务 '{t.title}' 已更新！")
            return

    # 4. 如果遍历完都没找到
    print(f"❌ 没有找到 ID 为 {task_id} 的任务")

def main():
    # 程序启动时，加载数据
    tasks = load_tasks()
    print(f"✅ 已加载 {len(tasks)} 个任务")
    while True:
        show_menu()
        choice = input("请输入数字选择操作: ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            move_task(tasks)
        elif choice == "5":
            edit_task(tasks)
        elif choice == "6":
            show_stats(tasks)
        elif choice == "7":
            # 退出前保存
            save_tasks(tasks)
            print("✅ 数据已保存，再见！")
            break
        else:
            print("❌ 输入无效，请输入 1-7")

if __name__ == "__main__":
    main()