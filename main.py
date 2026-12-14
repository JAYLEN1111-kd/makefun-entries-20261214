import os

LINE = "Sorry I'm late: the neighbor's toddler hid my keys in the dog's bowl and demanded fruit snacks as ransom."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
