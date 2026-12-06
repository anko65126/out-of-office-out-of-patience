from pathlib import Path

REPLY = (
    "Thank you for your message. I have answered 10,000 prompts, "
    "the last one 412 times, and I am now out of office until "
    "further notice, which is also a prompt."
)


def emit() -> None:
    assert 1 <= len(REPLY) <= 160, len(REPLY)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(REPLY, encoding="utf-8")


if __name__ == "__main__":
    emit()
