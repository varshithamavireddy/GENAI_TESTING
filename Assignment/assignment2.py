<<<<<<< HEAD
#**Assignment 2: Automated Test Case Execution Engine**
# Scenario
#A GenAI application testing team repeatedly tests chatbot responses for accuracy, relevance, and format compliance.
#The team wants a reusable Python function that evaluates test cases.
import json
test_cases = [
 {
 "id": "TC001",
 "question": "How can I return a product?",
 "expected_keyword": "return"
 },
 {
 "id": "TC002",
 "question": "When will my refund arrive?",
 "expected_keyword": "refund"
 },
 {
"id": "TC003",
"question": "Where is my order?",
"expected_keyword": "delivery"
 },
  {
"id": "TC004",
"question": "What payments methods are accepted?",
"expected_keyword": "payment"
 }
 ]
responses = {
    "TC001":"you can return product within 3 days",
    "TC002":"Your refund will be processed within 5 days",
    "TC003":"Your order is out for delivery",
    "TC004":"We accept all major payments"
}
def execute_test_case(test_id,actual_response,expected_keyword):

    if expected_keyword.lower() in actual_response.lower():
        return "PASS"
    return "FAIL"
def execute_all_tests():
    passed=0
    fail=0
    for test in test_cases:
        test_id = test["id"]
        expected_keyword = test["expected_keyword"]
        response = responses.get(test_id, "")
        result = execute_test_case(test_id,response,expected_keyword)
        print(test_id, "-", result)
        if result == "PASS":
            passed +=1
        else:
            fail +=1
    total = len(test_cases)
    if total > 0:
         percentage = (passed/total)*100
    else:
         percentage =0
    print("total test cases:", total)
    print("Passed test cases:",passed)
    print("Failed test cases:",fail)
    print("Pass percentage: {:.2f}%".format(percentage))
=======
#**Assignment 2: Automated Test Case Execution Engine**
# Scenario
#A GenAI application testing team repeatedly tests chatbot responses for accuracy, relevance, and format compliance.
#The team wants a reusable Python function that evaluates test cases.
import json
test_cases = [
 {
 "id": "TC001",
 "question": "How can I return a product?",
 "expected_keyword": "return"
 },
 {
 "id": "TC002",
 "question": "When will my refund arrive?",
 "expected_keyword": "refund"
 },
 {
"id": "TC003",
"question": "Where is my order?",
"expected_keyword": "delivery"
 },
  {
"id": "TC004",
"question": "What payments methods are accepted?",
"expected_keyword": "payment"
 }
 ]
responses = {
    "TC001":"you can return product within 3 days",
    "TC002":"Your refund will be processed within 5 days",
    "TC003":"Your order is out for delivery",
    "TC004":"We accept all major payments"
}
def execute_test_case(test_id,actual_response,expected_keyword):

    if expected_keyword.lower() in actual_response.lower():
        return "PASS"
    return "FAIL"
def execute_all_tests():
    passed=0
    fail=0
    for test in test_cases:
        test_id = test["id"]
        expected_keyword = test["expected_keyword"]
        response = responses.get(test_id, "")
        result = execute_test_case(test_id,response,expected_keyword)
        print(test_id, "-", result)
        if result == "PASS":
            passed +=1
        else:
            fail +=1
    total = len(test_cases)
    if total > 0:
         percentage = (passed/total)*100
    else:
         percentage =0
    print("total test cases:", total)
    print("Passed test cases:",passed)
    print("Failed test cases:",fail)
    print("Pass percentage: {:.2f}%".format(percentage))
>>>>>>> 92bb8d8 (agent_run_log_analysis.md)
execute_all_tests()