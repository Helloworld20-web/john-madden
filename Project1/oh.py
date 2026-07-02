# open the file
file = open('words.txt', 'r')

# loop through every line one at a time
for line in file:
    print(line.strip())

# close the file
file.close()

# output:
# Maths: Learn equations today
# Coding: Variables and loops
# Science: Photosynthesis
# ...