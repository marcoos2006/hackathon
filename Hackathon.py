while True:
    freq = float(input("Frequency: "))
    if freq > 150:
        print("Potential Leak")
    else:
        print("")