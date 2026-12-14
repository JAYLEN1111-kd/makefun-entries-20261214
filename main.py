import os

LINE = "I rang at 7, 7:09 and 7:18; you snoozed me like a terms-and-conditions page, so I took the hint."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
