import requests

def fetch_dog_images(count):
    url = "https://dog.ceo/api/breeds/image/random"

    images = []

    for _ in range(count):
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()

            if "message" in data:
                images.append(data["message"])

        except requests.exceptions.RequestException as e:
            print(f"Network/API error: {e}")
            continue
        except ValueError:
            print("Error parsing JSON data.")
            continue
    return images

def ask_user_for_number():
    while True:
        user_input = input("How many dog images would you like (1-10)? ")
        if user_input.isdigit():
            number = int(user_input)
            if 1 <= number <= 10:
                return number
        print("Please enter a number between 1 and 10.")


def main():
    print("🐶 Welcome to the Live Dog Image Generator! 🐕")
    count = ask_user_for_number()
    print("\nFetching dog data...\n")

    images = fetch_dog_images(count)

    if not images:
        print("No data retrieved.")
        return

    filtered_images = []
    for img in images:
        if len(img) < 200:
            filtered_images.append(img)

    filtered_images.sort(key=len)

    print(f"Successfully fetched {len(filtered_images)} dog images:\n")

    for i, img in enumerate(filtered_images, start=1):
        short_img = img[:80] + "..." if len(img) > 80 else img
        print(f"{i}. {short_img}")



if __name__ == "__main__":
    main()

