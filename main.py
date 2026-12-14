import os

LINE = "My AI reminded me to drink water, stretch, and reply to Mom — it's basically parenting me now."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
