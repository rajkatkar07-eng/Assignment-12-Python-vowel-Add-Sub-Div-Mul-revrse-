def main():
    ch = input("Enter a Character")

    if ch.lower() in "aeiou":
        print("It is an vowel")

    else:
        print("It is not vowel")

if __name__=="__main__":
    main()
