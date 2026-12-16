#!/c/Users/User/AppData/Local/Programs/Python/Python313/python.exe
import sys
if len(sys.argv) >= 3:
    for arg in reversed(sys.argv[1:]):
        print(arg)
else:
    print("none")