import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api)

response = client.models.generate_content(model="gemini-3.5-flash",contents="Act as a senior QA engineer generate 10 test cases for shooping cart of meesho application following test case template which consists of the following fields:id|scenario|title|precondition|test data|steps|expected resullt|Actual result:Not Run in json format.")
print(response.text)
