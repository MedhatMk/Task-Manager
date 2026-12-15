from app.services.task_service import calculate_priority

def test_calculate_priority():
    assert calculate_priority("This is an urgent task") == "high"
    assert calculate_priority("This is a normal task") == "normal"
    assert calculate_priority("URGENT: Fix the bug") == "high"
    assert calculate_priority("Complete the report") == "normal"