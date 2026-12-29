class Bug:
    def __init__(self,bug_id,summary,severity):
        self.bug_id=bug_id
        self.summary=summary
        self.severity=severity
        self.status = "Open"
    
    def display(self):
        print("Bug_ID:", self.bug_id)
        print("Summary:", self.summary)
        print("Severity:", self.severity)
        print("Status:", self.status)
    def close(self):
        self.status="closed"
t1 = Bug("BUG101"," Login button not working","High")
t2 = Bug("BUG102","Incorrect page title","Low",)
t3 = Bug("BUG103","Payment failure","Critical",)
bug = [t1,t2,t3]
for b in bug:
    b.display()
t2.close()
print("After closing BUG102: ")
t2.display()