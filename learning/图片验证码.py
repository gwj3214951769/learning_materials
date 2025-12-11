import string
import random

string = string.digits + string.ascii_letters
print(string)
data_list = random.sample(string, 6)
print(data_list)
random_string = ''.join(data_list)
print(random_string)
print(random_string.upper())
