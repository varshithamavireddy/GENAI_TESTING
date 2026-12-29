class TestCase:
    def __init__(self,tcid,question,expectedresult,actual):
        self.tcid=tcid
        self.question=question
        self.expectedresult=expectedresult
        self.actual=actual
    def report(self):
        print("Test Case : ", self.tcid)
        print("Question : ", self.question)
        print("expected : ", self.expectedresult)
        print("Actual : ", self.actual)
        print("Status : ", self.evaluate())
    def evaluate(self):
        if self.expectedresult.lower() == self.actual.lower():
            return "PASS"
        else:
            return "FAIL"


t1 = TestCase("TC_001","what is java?","is a programming language","Island in Indonesia")
t2 = TestCase("TC_002","what is java?","is a programming language","is a programming language")
t1.report()
t2.report()