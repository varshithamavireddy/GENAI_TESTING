class TestCase:
    def __init__(self,test_id,test_name,expected_result,actual_result):
        self.test_id = test_id
        self.test_name = test_name
        self.expected_result = expected_result
        self.actual_result = actual_result
    def run(self):
        if self.expected_result == self.actual_result:
            return "PASS"
        return "FAIL"
    def report(self):
        return self.test_id + " | " + self.test_name + " | " + self.run()
t1 = TestCase("TC01","Valid registration","Success","Success")
t2 = TestCase("TC02","Invalid email","Error","Error")
t3 = TestCase("TC03","Empty username","Error","Success")
t4 = TestCase("TC04","Duplicate email","Error","Error")
t5 = TestCase("TC05","Valid password","Success","Success")
testcases = [t1,t2,t3,t4,t5]
pass_count = 0
fail_count = 0
for t in testcases:
    print(t.report())
    if t.run() == "PASS":
        pass_count +=1
    else:
        fail_count +=1
print("Total:",len(testcases))
print("PASS:",pass_count)
print("FAIL:",fail_count)