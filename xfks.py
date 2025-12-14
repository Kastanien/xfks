# -*- coding: utf-8 -*-
import requests, time, random

# ======== 多组任务定义 ========
TASKS = [
    # [course_id, start_chapter_id, end_chapter_id]
    [14676, 14833, 15103],
    [1321, 1322, 1755],
]
# 延时区间（防封）
DELAY_MIN, DELAY_MAX = 2, 5
BASE_URL = "https://xfks-study.gdsf.gov.cn"
# =================================

JSESSION = input("请输入 JSession 值：").strip()

headers_common = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64; rv:56.0) Gecko/20100101 Firefox/56.0",
    "Accept-Language": "en-US,en;q=0.5",
    "Accept-Encoding": "gzip, deflate",
    "Cookie": f"JSession={JSESSION}",
    "DNT": "1",
    "Sec-GPC": "1"
}

s = requests.Session()

for course_id, start_id, end_id in TASKS:
    print(f"\n===== 开始任务组：课程 {course_id}，章节 {start_id} ~ {end_id} =====")
    for cid in range(start_id, end_id + 1):
        chapter_url = f"{BASE_URL}/study/course/{course_id}/chapter/{cid}"
        learn_url   = f"{BASE_URL}/study/learn/{cid}"

        try:
            # 第一步：GET 打开章节页
            r1 = s.get(chapter_url, headers={
                **headers_common,
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Referer": f"{BASE_URL}/study/course/{course_id}"
            }, timeout=10)
            print(f"[GET {course_id}-{cid}] 状态: {r1.status_code}")

            # 第二步：POST /study/learn/{cid}
            r2 = s.post(learn_url, headers={
                **headers_common,
                "Accept": "*/*",
                "Referer": chapter_url,
                "X-Requested-With": "XMLHttpRequest",
                "Origin": BASE_URL
            }, data=b"", timeout=10)
            print(f"  └─ [POST] 状态: {r2.status_code} 内容: {r2.text[:60]}")

        except Exception as e:
            print(f"[ERR {course_id}-{cid}] {e}")

        time.sleep(random.uniform(DELAY_MIN, DELAY_MAX))

print("\n全部任务完成 ✅")
