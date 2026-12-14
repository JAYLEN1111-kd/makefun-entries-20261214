import os

LINE = "I set five alarms and slept through every one like it was a lullaby with a snooze button."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
