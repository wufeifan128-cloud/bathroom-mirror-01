"""Bathroom Mirror Note 参赛入口，140 字符内。"""
from pathlib import Path

LINE = (
    "You're not behind; you're just early for a version of today that "
    "hasn't started yet. Also, we need milk."
)


# 修订：暖心句 + 买牛奶，真实生活感。
def main() -> None:
    assert 1 <= len(LINE) <= 140 and "\n" not in LINE
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
