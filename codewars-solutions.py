#vowel count
def get_count(sentence):
    return sum(1 for letter in sentence if letter in "aeiou")

#Even or ODD
def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
    

 #Number to a string
def number_to_string(num):
    return str(num)

#remove string spaces
def no_space(x):
    return x.replace(" ","")