from event import check_event

def test_check_student():
    assert check_event("student", 3) == 6000

def test_check_faculty():
    assert check_event("faculty", 2) == 8000 

def test_check_industry():
    assert check_event("industry", 1) == 5000       
    