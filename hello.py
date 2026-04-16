import sys

def greet(name="World"):
    print(f"Hello, {name}!")

if __name__ == "__main__":
    # Use the first command line argument if it is provided, otherwise fallback to the default
    if len(sys.argv) > 1:
        name = sys.argv[1]
        greet(name)
    else:
        greet()
