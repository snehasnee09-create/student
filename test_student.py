test student import student_details
def test_student():
    s=student_details(
        "sneha",
        "01fe25bca189"
        "kle"
        "hubuli"
    )
    assert s["name"]=="sneha"
     assert s["city"]=="hubuli"
     assert s["usn"]=="01fe25bca189"
     assert s["college"]=="kle"