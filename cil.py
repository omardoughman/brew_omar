import sys
import requests
import subprocess

SERVER = "http://localhost:5000"

def install(package):
    print(f"Installing {package} from Omar Server...")
    r = requests.get(f"{SERVER}/packages/{package}")
    
    if r.status_code != 200:
        print("Package not found.")
        return
    
    filename = f"{package}.whl"
    with open(filename, "wb") as f:
        f.write(r.content)

    subprocess.run(["pip", "install", filename])

def main():
    if len(sys.argv) < 3:
        print("Usage: omar install <package>")
        return

    command = sys.argv[1]
    package = sys.argv[2]

    if command == "install":
        install(package)

if __name__ == "__main__":
    main()
