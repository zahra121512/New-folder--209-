import time

def welcome_message():
    print("Welcome to the Picture Stylist!")
    print("This tool helps you set the mood of your picture to either 'light' or 'dark'.")
    print("Let's create the perfect atmosphere for your image.\n")

def get_user_mood():
    while True:
        mood = input("Would you like your picture to have a 'light' or 'dark' mood? ").strip().lower()
        if mood in ('light', 'dark'):
            return mood
        else:
            print("Please enter 'light' or 'dark'.")

def describe_mood(mood):
    print("\nStyling your picture...")
    time.sleep(1)
    if mood == 'light':
        print("""
A 'light' mood features:
- Bright, airy lighting
- Soft pastel colors
- Gentle highlights and minimal shadows
- An uplifting, cheerful atmosphere
Perfect for portraits, celebrations, and positive themes!
""")
    else:
        print("""
A 'dark' mood features:
- Deep shadows and dramatic contrasts
- Rich, moody colors
- Focused highlights and mysterious tones
- An intense, cinematic atmosphere
Ideal for dramatic scenes, night shots, or artistic portraits!
""")

def restart():
    while True:
        answer = input("Would you like to style another picture? (y/n): ").strip().lower()
        if answer in ('y', 'yes'):
            return True
        elif answer in ('n', 'no'):
            return False
        else:
            print("Please enter 'y' or 'n'.")

def main():
    while True:
        welcome_message()
        mood = get_user_mood()
        describe_mood(mood)
        if not restart():
            print("Thank you for using Picture Stylist! Goodbye.")
            break

if __name__ == "__main__":
    main()
