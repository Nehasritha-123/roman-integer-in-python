class RomanConverter:
    def __init__(self):
        self.values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        self.symbols = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]

    def int_to_roman(self, num):
        result = ""
        for i in range(len(self.values)):
            while num >= self.values[i]:
                result += self.symbols[i]
                num -= self.values[i]
        return result


converter = RomanConverter()
print(converter.int_to_roman(9))   
print(converter.int_to_roman(35))   
print(converter.int_to_roman(280))  
print(converter.int_to_roman(4716)) 
