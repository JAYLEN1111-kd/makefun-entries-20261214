import os

LINE = "Sorry I'm late — my cat sat on my keys and stared like moving her was the actual crime."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
