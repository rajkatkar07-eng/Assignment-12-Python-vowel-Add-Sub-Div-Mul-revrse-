def main():
    n = int(input("Enter a value:"))
    print("factors are:")

    for i in range(1, n + 1):
        if n % i == 0:
            print(i)

if __name__=="__main__":                
    main()
          