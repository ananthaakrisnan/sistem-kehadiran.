import os

# Semak kewujudan fail index.html
if os.path.exists("index.html"):
    print("Fail index.html wujud")
else:
    print("Fail index.html TIDAK wujud")

# Semak fungsi alert dalam HTML
with open("index.html", "r") as file:
    content = file.read()

if "alert(" in content:
    print("Fungsi alert() ditemui")
else:
    print("Fungsi alert() tidak ditemui")