from datetime import datetime, timedelta

def generate_schedule(subjects, daily_hours):
    schedule = {}
    today = datetime.today().date()

    # 預先計算每科：剩餘天數 + 每日需求
    plan = []
    for sub in subjects:
        exam = datetime.strptime(sub["exam_date"], "%Y-%m-%d").date()
        days_left = (exam - today).days
        if days_left <= 0:
            continue

        per_day = sub["hours"] / days_left

        plan.append({
            "name": sub["name"],
            "remaining_hours": sub["hours"],
            "per_day": per_day,
            "exam_date": exam,
        })

    # 開始每天排程
    for i in range(60):  # 限制最多往後排 60 天
        day = today + timedelta(days=i)

        # 判斷平日/假日
        weekday = day.weekday()
        available = daily_hours["weekend"] if weekday >= 5 else daily_hours["weekday"]

        daily_tasks = []

        # 按「最早考試」排序
        plan.sort(key=lambda x: x["exam_date"])

        for subject in plan:
            if subject["remaining_hours"] <= 0:
                continue

            allocate = min(subject["per_day"], available)
            if allocate <= 0:
                continue

            daily_tasks.append({
                "subject": subject["name"],
                "hours": round(allocate, 2)
            })

            subject["remaining_hours"] -= allocate
            available -= allocate

        if daily_tasks:
            schedule[day.isoformat()] = daily_tasks

    return schedule
