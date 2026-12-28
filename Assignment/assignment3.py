<<<<<<< HEAD
#**Assignment 3: JSON-Based Test Case Management**
# Scenario
#A testing team maintains GenAI test cases in Excel or JSON files.
#The team wants a Python script that loads test cases from JSON, executes them, and stores the results in another JSON file.

import json
test_cases = [
    {
        "test_id": "TC001",
        "scenario": "Return product",
        "prompt": "How can I return a  product?",
        "expected_keyword": "return",
        "expected_type": "text"
    },
     {
        "test_id": "TC002",
        "scenario": "payment method",
        "prompt": "Which payment method can I use?",
        "expected_keyword": "payment",
        "expected_type": "text"
        },
     {
         "test_id": "TC003",
         "scenario": "order delivery",
         "prompt": "When will my order be drlivered?",
         "expected_keyword": "delivery",
         "expected_type": "text"
             }, 
        {
         "test_id": "TC004",
         "scenario": "product availability",
         "prompt": "Is this product availabe in stock?",
         "expected_keyword": "available",
         "expected_type": "text"
                },
        {
        "test_id": "TC005",
         "scenario": "return policy",
         "prompt": "What is your return policy?",
         "expected_keyword": "return",
         "expected_type": "text"
              },  
        {
        "test_id": "TC006",
        "scenario": "refund status",
        "prompt": "When will my refund arrive?",
        "expected_keyword": "refund",
         "expected_type": "text"
        }, 
         {
         "test_id": "TC007",
         "scenario": "refund time",
         "prompt": "How long does a refund take?",
         "expected_keyword": "refund",
         "expected_type": "text"
         }, 
         {
         "test_id": "TC008",
         "scenario": "order tracking",
         "prompt": "How can i track my order?",
         "expected_keyword": "tracking",
         "expected_type": "text"
         }, 
         {
         "test_id": "TC009",
         "scenario": "Cancel order",
         "prompt": "Can I cancel track my order?",
         "expected_keyword": "cancel",
         "expected_type": "text"
         }, 
         {
         "test_id": "TC010",
         "scenario": "delivery time",
         "prompt": "How many days does delivery take?",
         "expected_keyword": "delivery",
         "expected_type": "text"
         }, 
          {
          "test_id": "TC011",
         "scenario": "Exchange product",
         "prompt": "Can I exchange my order?",
         "expected_keyword": "cancel",
        "expected_type": "text"
          }, 
           {
         "test_id": "TC012",
         "scenario": "order confirmation",
         "prompt": "How do I confirm my order?",
         "expected_keyword": "confirmed",
         "expected_type": "text"
         },
        {
        "test_id": "TC013",
        "scenario": "Discount offer",
        "prompt": "Are there any discount offers?",
        "expected_keyword": "discount",
        "expected_type": "text"
        },
        {
        "test_id": "TC014",
        "scenario": "Customer support",
        "prompt": "How can I contact customer support?",
        "expected_keyword": "support",
        "expected_type": "text"
        }, 
        {
        "test_id": "TC015",
        "scenario": "Payment failure",
        "prompt": "Why did my payment fail?",
        "expected_keyword": "failed",
        "expected_type": "text"
         }
]
try:
    with open("test_cases.json","w") as f:
        json.dump(test_cases,f,indent="")
    with open("test_cases.json","r") as f:
        loaded_data = json.load(f)
    if not isinstance(loaded_data, list):
        raise ValueError("JSON must contain a list")
    print("Test cases loaded successfully:", len(loaded_data))
    responses = {
        "TC001": "You can return the product within 7 days.",
        "TC002": "We accept all major payment methods.",
        "TC003": "Your order is out for delivery.",
        "TC004": "This product is currently available.",
        "TC005": "Our return policy allows returns within 7 days.",
        "TC006": "Your refund will be processed soon.",
        "TC007": "Your refund will arrive within 5 days.",
        "TC008": "Use the tracking link to track your order.",
        "TC009": "You can cancel your order before shipping.",
        "TC010": "Your delivery will take 3 to 5 days.",
        "TC011": "You can exchange the product within 7 days.",
        "TC012": "Your order has been confirmed.",
        "TC013": "We provide discount offers.",
        "TC014": "Contact our customer support team.",
        "TC015": "Your payment failed due to a bank issue."
    }
    passed = 0
    failed = 0
    for test in loaded_data:
        test_id = test["test_id"]
        keyword = test["expected_keyword"]
        response = responses.get(test_id, "")
        if keyword.lower() in response.lower():
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1
        test["actual_response"] = response
        test["execution_status"] = status
        print(test_id, "-", status)
    total = len(loaded_data)
    print("\nTest execution completed.")
    print("Total tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    with open("test_results.json", "w") as f:
        json.dump(loaded_data, f, indent=4)
    print("\nResults saved to test_results.json")
except FileNotFoundError:
    print("Error: JSON file not found.")
except json.JSONDecodeError:
=======
#**Assignment 3: JSON-Based Test Case Management**
# Scenario
#A testing team maintains GenAI test cases in Excel or JSON files.
#The team wants a Python script that loads test cases from JSON, executes them, and stores the results in another JSON file.

import json
test_cases = [
    {
        "test_id": "TC001",
        "scenario": "Return product",
        "prompt": "How can I return a  product?",
        "expected_keyword": "return",
        "expected_type": "text"
    },
     {
        "test_id": "TC002",
        "scenario": "payment method",
        "prompt": "Which payment method can I use?",
        "expected_keyword": "payment",
        "expected_type": "text"
        },
     {
         "test_id": "TC003",
         "scenario": "order delivery",
         "prompt": "When will my order be drlivered?",
         "expected_keyword": "delivery",
         "expected_type": "text"
             }, 
        {
         "test_id": "TC004",
         "scenario": "product availability",
         "prompt": "Is this product availabe in stock?",
         "expected_keyword": "available",
         "expected_type": "text"
                },
        {
        "test_id": "TC005",
         "scenario": "return policy",
         "prompt": "What is your return policy?",
         "expected_keyword": "return",
         "expected_type": "text"
              },  
        {
        "test_id": "TC006",
        "scenario": "refund status",
        "prompt": "When will my refund arrive?",
        "expected_keyword": "refund",
         "expected_type": "text"
        }, 
         {
         "test_id": "TC007",
         "scenario": "refund time",
         "prompt": "How long does a refund take?",
         "expected_keyword": "refund",
         "expected_type": "text"
         }, 
         {
         "test_id": "TC008",
         "scenario": "order tracking",
         "prompt": "How can i track my order?",
         "expected_keyword": "tracking",
         "expected_type": "text"
         }, 
         {
         "test_id": "TC009",
         "scenario": "Cancel order",
         "prompt": "Can I cancel track my order?",
         "expected_keyword": "cancel",
         "expected_type": "text"
         }, 
         {
         "test_id": "TC010",
         "scenario": "delivery time",
         "prompt": "How many days does delivery take?",
         "expected_keyword": "delivery",
         "expected_type": "text"
         }, 
          {
          "test_id": "TC011",
         "scenario": "Exchange product",
         "prompt": "Can I exchange my order?",
         "expected_keyword": "cancel",
        "expected_type": "text"
          }, 
           {
         "test_id": "TC012",
         "scenario": "order confirmation",
         "prompt": "How do I confirm my order?",
         "expected_keyword": "confirmed",
         "expected_type": "text"
         },
        {
        "test_id": "TC013",
        "scenario": "Discount offer",
        "prompt": "Are there any discount offers?",
        "expected_keyword": "discount",
        "expected_type": "text"
        },
        {
        "test_id": "TC014",
        "scenario": "Customer support",
        "prompt": "How can I contact customer support?",
        "expected_keyword": "support",
        "expected_type": "text"
        }, 
        {
        "test_id": "TC015",
        "scenario": "Payment failure",
        "prompt": "Why did my payment fail?",
        "expected_keyword": "failed",
        "expected_type": "text"
         }
]
try:
    with open("test_cases.json","w") as f:
        json.dump(test_cases,f,indent="")
    with open("test_cases.json","r") as f:
        loaded_data = json.load(f)
    if not isinstance(loaded_data, list):
        raise ValueError("JSON must contain a list")
    print("Test cases loaded successfully:", len(loaded_data))
    responses = {
        "TC001": "You can return the product within 7 days.",
        "TC002": "We accept all major payment methods.",
        "TC003": "Your order is out for delivery.",
        "TC004": "This product is currently available.",
        "TC005": "Our return policy allows returns within 7 days.",
        "TC006": "Your refund will be processed soon.",
        "TC007": "Your refund will arrive within 5 days.",
        "TC008": "Use the tracking link to track your order.",
        "TC009": "You can cancel your order before shipping.",
        "TC010": "Your delivery will take 3 to 5 days.",
        "TC011": "You can exchange the product within 7 days.",
        "TC012": "Your order has been confirmed.",
        "TC013": "We provide discount offers.",
        "TC014": "Contact our customer support team.",
        "TC015": "Your payment failed due to a bank issue."
    }
    passed = 0
    failed = 0
    for test in loaded_data:
        test_id = test["test_id"]
        keyword = test["expected_keyword"]
        response = responses.get(test_id, "")
        if keyword.lower() in response.lower():
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1
        test["actual_response"] = response
        test["execution_status"] = status
        print(test_id, "-", status)
    total = len(loaded_data)
    print("\nTest execution completed.")
    print("Total tests:", total)
    print("Passed:", passed)
    print("Failed:", failed)
    with open("test_results.json", "w") as f:
        json.dump(loaded_data, f, indent=4)
    print("\nResults saved to test_results.json")
except FileNotFoundError:
    print("Error: JSON file not found.")
except json.JSONDecodeError:
>>>>>>> 92bb8d8 (agent_run_log_analysis.md)
    print("Error: Invalid JSON format.")