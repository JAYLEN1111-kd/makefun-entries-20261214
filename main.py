import os

LINE = "I'm at 3% and you're filming in 4K? Bold. Tell my charger I loved it."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
