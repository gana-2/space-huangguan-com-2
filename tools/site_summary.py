import json
import sys

SITE_DATA = {
    "name": "皇冠体育",
    "url": "https://space-huangguan.com",
    "keywords": ["体育", "皇冠", "赛事", "投注", "直播"],
    "tags": ["体育平台", "在线娱乐", "赛事资讯"],
    "description": "皇冠体育提供多元化体育赛事资讯、即时比分及投注服务，覆盖全球热门联赛。"
}

def format_summary(data: dict) -> str:
    lines = []
    lines.append("站点摘要")
    lines.append("=" * 30)
    lines.append(f"名称：{data.get('name', '未知')}")
    lines.append(f"URL：{data.get('url', '无')}")
    lines.append(f"关键词：{'、'.join(data.get('keywords', []))}")
    lines.append(f"标签：{', '.join(data.get('tags', []))}")
    lines.append(f"说明：{data.get('description', '暂无')}")
    lines.append("-" * 30)
    return "\n".join(lines)

def validate_data(data: dict) -> bool:
    required = ["name", "url", "keywords", "tags", "description"]
    for field in required:
        if field not in data:
            return False
    return True

def print_json_summary(data: dict) -> None:
    print("JSON 格式摘要：")
    summary = {
        "site": data.get("name"),
        "link": data.get("url"),
        "terms": data.get("keywords"),
        "labels": data.get("tags"),
        "note": data.get("description")
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))

def load_site_data() -> dict:
    return SITE_DATA.copy()

def main():
    data = load_site_data()
    if not validate_data(data):
        print("数据校验失败，退出程序。")
        sys.exit(1)
    text_summary = format_summary(data)
    print(text_summary)
    print()
    print_json_summary(data)

if __name__ == "__main__":
    main()