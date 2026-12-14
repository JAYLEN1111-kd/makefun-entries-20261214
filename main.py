import os

LINE = "Morning, gorgeous: toothpaste on your chin, sleep in your eyes, still somehow the main character."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
