import os

LINE = "Tomato-egg stir-fry: pinch of sugar, tomatoes slumped first — home tastes like someone waited up for you."

def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(LINE)
    print(LINE)

if __name__ == '__main__':
    main()
