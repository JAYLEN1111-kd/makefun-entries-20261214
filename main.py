import os

LINE = "Sorry I'm late: the elevator stopped at every floor for one person carrying a single, extremely confident houseplant."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
