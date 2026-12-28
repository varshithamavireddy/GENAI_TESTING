<<<<<<< HEAD
#**Assignment 6: LLM-Based Test Case Generator**
# Scenario
# A software testing company receives requirements for different GenAI applications.
# Currently, testers manually create test cases from requirements.
# The company wants to automate test case generation using an LLM.
import json
import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
api = os.getenv("GEMINI_API_KEY")
client= genai.Client(api_key=api)
try:
    response = client.models.generate_content(model="gemini-3.5-flash",contents="Act as an experienced software tester.Generate atleast 15 test cases based on this requirement.In the requirement each test case consists of testcase_id,scenario,prompt,expected_behaviour,test_type and priority.Return these test cases in JSON format.", config={
            "response_mime_type": "application/json"
        })
    generated_data = json.loads(response.text)
    with open("generated_test_cases.json","w") as f:
         json.dump(generated_data,f,indent="4")
    print("File saved:  generated_test_cases.json")
except Exception as e:
=======
#**Assignment 6: LLM-Based Test Case Generator**
# Scenario
# A software testing company receives requirements for different GenAI applications.
# Currently, testers manually create test cases from requirements.
# The company wants to automate test case generation using an LLM.
import json
import os
from dotenv import load_dotenv
from google import genai
load_dotenv()
api = os.getenv("GEMINI_API_KEY")
client= genai.Client(api_key=api)
try:
    response = client.models.generate_content(model="gemini-3.5-flash",contents="Act as an experienced software tester.Generate atleast 15 test cases based on this requirement.In the requirement each test case consists of testcase_id,scenario,prompt,expected_behaviour,test_type and priority.Return these test cases in JSON format.", config={
            "response_mime_type": "application/json"
        })
    generated_data = json.loads(response.text)
    with open("generated_test_cases.json","w") as f:
         json.dump(generated_data,f,indent="4")
    print("File saved:  generated_test_cases.json")
except Exception as e:
>>>>>>> 92bb8d8 (agent_run_log_analysis.md)
     print("Error:",e)