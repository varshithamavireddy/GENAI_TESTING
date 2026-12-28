<<<<<<< HEAD
# Activity 5
#**Assignment 1: AI Chatbot Response Validation**
#Scenario
#A company has developed an AI customer support chatbot for an e-commerce website.
#The chatbot answers customer questions about:
#- Order delivery
#- Return policy
#- Payment issues
#- Product availability
#As a tester, you need to validate whether the chatbot responses contain expected information.
#Requirements:
#1. Create a Python list containing at least 10 test questions.
#2. Store the expected keywords for each question in a dictionary.
#3. Create another dictionary containing sample chatbot responses.
#4. Write a program that iterates through all test cases.
#5. Check whether the expected keyword is present in the response.
#6. Mark each test case as PASS or FAIL.
#7. Display the total number of passed and failed test cases.
 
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

passed = 0
fail=0
for test in test_cases:
    test_id = test["id"]
    expected_keyword = test["expected_keyword"]
    response = responses.get(test_id, "")
    if expected_keyword.lower() in response.lower():
        print(test_id +" -PASS")
        passed +=1
    else:
        print(test_id + "-FAIL" )
        fail +=1
print("Total test cases:", len(test_cases))
print("Passed:",passed)
=======
# Activity 5
#**Assignment 1: AI Chatbot Response Validation**
#Scenario
#A company has developed an AI customer support chatbot for an e-commerce website.
#The chatbot answers customer questions about:
#- Order delivery
#- Return policy
#- Payment issues
#- Product availability
#As a tester, you need to validate whether the chatbot responses contain expected information.
#Requirements:
#1. Create a Python list containing at least 10 test questions.
#2. Store the expected keywords for each question in a dictionary.
#3. Create another dictionary containing sample chatbot responses.
#4. Write a program that iterates through all test cases.
#5. Check whether the expected keyword is present in the response.
#6. Mark each test case as PASS or FAIL.
#7. Display the total number of passed and failed test cases.
 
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

passed = 0
fail=0
for test in test_cases:
    test_id = test["id"]
    expected_keyword = test["expected_keyword"]
    response = responses.get(test_id, "")
    if expected_keyword.lower() in response.lower():
        print(test_id +" -PASS")
        passed +=1
    else:
        print(test_id + "-FAIL" )
        fail +=1
print("Total test cases:", len(test_cases))
print("Passed:",passed)
>>>>>>> 92bb8d8 (agent_run_log_analysis.md)
print("Fail:",fail)