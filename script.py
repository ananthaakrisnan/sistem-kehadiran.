import os

fail = "index.html"

if os.path.exists(fail):
    print("Fail HTML wujud")
    
    with open(fail,'r') as f:
        content = f.read()
        
        if "alert(" in content:
            print("Fungsi alert dijumpai")
        else:
            print("Tiada fungsi alert")
else:
    print("Fail tidak wujud")
