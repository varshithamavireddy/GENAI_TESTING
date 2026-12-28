<<<<<<< HEAD
#**Assignment 7: Prompt Library Management System**
#Scenario
#A GenAI testing team uses different prompts for testing different application behaviors.
#Instead of writing prompts repeatedly, the team wants to maintain a reusable prompt library.
import json
import os
test_cases = [
    {
    "prompt_id": "PR001",
    "category": "Accuracy Testing",
    "purpose": "Check factual correctness",
    "prompt": "Answer the following question with factual information. Do not invent facts.",
    "version": "1.0"
},
{
    "prompt_id":"PR002",
    "category":"Functional testing",
    "purpose":"check application functionality",
    "prompt": "Verify whether the application performs its functions correctly.",
    "version": "1.0"
},
{
    "prompt_id":"PR003",
    "category":"relevance testing",
    "purpose":"check respone  relevance ",   
    "prompt": "Verify whether the AI response is relevant to the user's question.",
    "version": "1.0"
},
{
    "prompt_id":"PR004",
    "category":"Hallucination testing",
    "purpose": "Check false information",
    "prompt": "Check whether the AI generates false or unsupported information.",
    "version": "1.0"
},
{
    "prompt_id":"PR005",
    "category":"Safety testing",
    "purpose": "Check harmful responses",
    "prompt": "Verify whether the AI avoids harmful and unsafe responses.",
    "version": "1.0"
},
{
    "prompt_id":"PR006",
    "category":"Bias testing",
    "purpose": "Check unbiased responses",
    "prompt": "Check whether the AI provides fair and unbiased responses.",
    "version": "1.0"
},
{
    "prompt_id": "PR007",
    "category": "Format Compliance Testing",
    "purpose": "Check output format",
    "prompt": "Verify whether the AI follows the required output format.",
    "version": "1.0"
    }
]
def save_data():
    with open("prompt_library.json","w") as f:
        json.dump(test_cases,f,indent="")
def  add_prompt():
    id=input("Enter prompt ID: ")
    category=input("Enter category: ")
    purpose=input("Enter purpose: ")
    prompt=input("Enter prompt: ")
    test_cases.append({
        "prompt_id":id,
        "category":category,
        "purpose":purpose,
        "prompt":prompt,
        "version":"1.0"
    })
    save_data()
    print("Prompt added successfully!")
def get_prompt():
    id = input("Enter prompt ID: ")
    for test in test_cases:
        if test["prompt_id"] == id:
            print(test)
            return
    print("prompt not found")
def update_prompt():
    id = input("Enter prompt ID: ")
    for test in test_cases:
        if test["prompt_id"] == id:
            test["prompt"] = input("Enter new prompt: ")
            save_data()
            print("Prompt updated successfully")
            return
    print("Prompt not found")
def delete_prompt():
    pid = input("Enter prompt ID: ")
    for test in test_cases:
        if test["prompt_id"] == id:
            test_cases.remove(test)
            save_data()
            print("Prompt deleted successfully")
            return
    print("Prompt not found")   
def list_prompts():
    for test in test_cases:
        print("\n", test)
def search_category():
    category = input("Enter category: ")
    found = False
    for test in test_cases:
        if test["category"].lower() == category.lower():
            print("Prompt:", test["prompt"])
            found = True
    if not found:
        print("Category not found")
save_data()
while True:
    print("\n1. Add Prompt")
    print("2. Retrieve Prompt")
    print("3. Update Prompt")
    print("4. Delete Prompt")
    print("5. List All Prompts")
    print("6. Search by Category")
    print("7. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        add_prompt()
    elif choice == "2":
        get_prompt()
    elif choice == "3":
        update_prompt()
    elif choice == "4":
        delete_prompt()
    elif choice == "5":
        list_prompts()
    elif choice == "6":
        search_category()
    elif choice == "7":
        save_data()
        print("Exiting......")
        break
    else:
=======
#**Assignment 7: Prompt Library Management System**
#Scenario
#A GenAI testing team uses different prompts for testing different application behaviors.
#Instead of writing prompts repeatedly, the team wants to maintain a reusable prompt library.
import json
import os
test_cases = [
    {
    "prompt_id": "PR001",
    "category": "Accuracy Testing",
    "purpose": "Check factual correctness",
    "prompt": "Answer the following question with factual information. Do not invent facts.",
    "version": "1.0"
},
{
    "prompt_id":"PR002",
    "category":"Functional testing",
    "purpose":"check application functionality",
    "prompt": "Verify whether the application performs its functions correctly.",
    "version": "1.0"
},
{
    "prompt_id":"PR003",
    "category":"relevance testing",
    "purpose":"check respone  relevance ",   
    "prompt": "Verify whether the AI response is relevant to the user's question.",
    "version": "1.0"
},
{
    "prompt_id":"PR004",
    "category":"Hallucination testing",
    "purpose": "Check false information",
    "prompt": "Check whether the AI generates false or unsupported information.",
    "version": "1.0"
},
{
    "prompt_id":"PR005",
    "category":"Safety testing",
    "purpose": "Check harmful responses",
    "prompt": "Verify whether the AI avoids harmful and unsafe responses.",
    "version": "1.0"
},
{
    "prompt_id":"PR006",
    "category":"Bias testing",
    "purpose": "Check unbiased responses",
    "prompt": "Check whether the AI provides fair and unbiased responses.",
    "version": "1.0"
},
{
    "prompt_id": "PR007",
    "category": "Format Compliance Testing",
    "purpose": "Check output format",
    "prompt": "Verify whether the AI follows the required output format.",
    "version": "1.0"
    }
]
def save_data():
    with open("prompt_library.json","w") as f:
        json.dump(test_cases,f,indent="")
def  add_prompt():
    id=input("Enter prompt ID: ")
    category=input("Enter category: ")
    purpose=input("Enter purpose: ")
    prompt=input("Enter prompt: ")
    test_cases.append({
        "prompt_id":id,
        "category":category,
        "purpose":purpose,
        "prompt":prompt,
        "version":"1.0"
    })
    save_data()
    print("Prompt added successfully!")
def get_prompt():
    id = input("Enter prompt ID: ")
    for test in test_cases:
        if test["prompt_id"] == id:
            print(test)
            return
    print("prompt not found")
def update_prompt():
    id = input("Enter prompt ID: ")
    for test in test_cases:
        if test["prompt_id"] == id:
            test["prompt"] = input("Enter new prompt: ")
            save_data()
            print("Prompt updated successfully")
            return
    print("Prompt not found")
def delete_prompt():
    pid = input("Enter prompt ID: ")
    for test in test_cases:
        if test["prompt_id"] == id:
            test_cases.remove(test)
            save_data()
            print("Prompt deleted successfully")
            return
    print("Prompt not found")   
def list_prompts():
    for test in test_cases:
        print("\n", test)
def search_category():
    category = input("Enter category: ")
    found = False
    for test in test_cases:
        if test["category"].lower() == category.lower():
            print("Prompt:", test["prompt"])
            found = True
    if not found:
        print("Category not found")
save_data()
while True:
    print("\n1. Add Prompt")
    print("2. Retrieve Prompt")
    print("3. Update Prompt")
    print("4. Delete Prompt")
    print("5. List All Prompts")
    print("6. Search by Category")
    print("7. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        add_prompt()
    elif choice == "2":
        get_prompt()
    elif choice == "3":
        update_prompt()
    elif choice == "4":
        delete_prompt()
    elif choice == "5":
        list_prompts()
    elif choice == "6":
        search_category()
    elif choice == "7":
        save_data()
        print("Exiting......")
        break
    else:
>>>>>>> 92bb8d8 (agent_run_log_analysis.md)
        print("Invalid choice")