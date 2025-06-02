# main.py
from server import mcp
from tools.user_functions import user_login

def main():
    print(" Starting SUPER-STORE servers ...")
    mcp.run()

if __name__ == "__main__":
    main()