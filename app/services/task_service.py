
def calculate_priority(title: str) -> str:

    if "urgent" in title.lower():
        return "high"
    else:
        return "normal"