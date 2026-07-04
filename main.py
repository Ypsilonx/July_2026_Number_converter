def main():
    print("Konverze na římské číslice")
    print("Zadejte číslo:")
    number = input()
    verified_input(number)
    roman_numeral = convert_to_roman(number)
    print(f"Římské číslo: {roman_numeral}")
    
def verified_input(number):
    if str(number).isdigit():
        return number
    else:
        print("Zadejte platné číslo.")
        exit()
        
def convert_to_roman(num):
    val = [
        10000000, 500000, 100000, 50000, 10000, 5000,
        1000, 900, 500, 400,
        100, 90, 50, 40,
        10, 9, 5, 4,
        1
    ]
    syms = [
        "*M", "*D", "*C", "*L", "*X", "*V",
        "M", "CM", "D", "CD",
        "C", "XC", "L", "XL",
        "X", "IX", "V", "IV",
        "I"
    ]
    roman_num = ''
    i = 0
    while num > 0:
        for _ in range(num // val[i]):
            roman_num += syms[i]
            num -= val[i]
        i += 1
    return roman_num


if __name__ == "__main__":
    main()
