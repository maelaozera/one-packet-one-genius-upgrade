import os

ENTRY = "Whisk a raw egg yolk and a spoonful of chili crisp into the hot broth off the heat: it turns silky, glossy, fiery and fragrant, clinging to every noodle like restaurant ramen."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
