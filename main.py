import os

LINE = "Happy Compliment Your Houseplant Day: tell the fern it's thriving, then finally water it like you mean it."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
