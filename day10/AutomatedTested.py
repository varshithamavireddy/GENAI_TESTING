def test_division():
    try:
        result = 10/0
    except ZeroDivisionError:
        print("Test Passed: division by zero")
    else:
        print("Test Failed: Exception not generated")
    finally:
        print("Test ececution completed!")
test_division()