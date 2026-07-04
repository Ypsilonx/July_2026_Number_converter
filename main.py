ROMAN_NUMERAL_MAP: dict[int, str] = {
    1000: "M",
    900: "CM",
    500: "D",
    400: "CD",
    100: "C",
    90: "XC",
    50: "L",
    40: "XL",
    10: "X",
    9: "IX",
    5: "V",
    4: "IV",
    1: "I"
}

ROMAN_TO_INT_MAP: dict[str, int] = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}

def main():
    print("Konverze na římské číslice a zpět.")
    print("Zadejte '1' pro převod čísla na římské číslice nebo '2' pro převod římských číslic na číslo.")
    convert_metod = input()
    if convert_metod == '1':
        print("Zadejte číslo:")
        number = input().strip()
        try: 
            roman_numeral = convert_to_roman(int(number))
            print(f"Římské číslo: {roman_numeral}")
        except ValueError as e:
            print(e)
    elif convert_metod == '2':
        print("Zadejte římské číslice:")
        roman_string = input().strip()
        try:
            integer_value = roman_to_int(roman_string)
            print(f"Číslo: {integer_value}")
        except ValueError as e:
            print(e)
    else:
        print("Neplatná volba. Zadejte '1' nebo '2'.")
        exit()
    
def convert_to_roman(num):
    if num == 0:
        return ""
    for value, symbol in ROMAN_NUMERAL_MAP.items():
        if num >= value:
            return symbol + convert_to_roman(num - value)

def roman_to_int(roman_string: str) -> int:
    total = 0
    prev_value = 0
    for char in reversed(roman_string.upper()):
        if char not in ROMAN_TO_INT_MAP:
            raise ValueError(f"Neplatný znak v římské číslici: '{char}'")
        current_value = ROMAN_TO_INT_MAP[char]
        if current_value < prev_value:
            total -= current_value
        else:
            total += current_value
        prev_value = current_value
    return total

if __name__ == "__main__":
    main()
