import os

LINE = "Great news: I force-pushed a cleaner main this Friday. Sorry — your commits now live only in reflog and our hearts."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
