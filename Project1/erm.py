word = input('Skip lines starting with: ')

file = open('words.txt', 'r')
for line in file:
    if line.startswith(word):
        print('skip ->', line.strip())
    else:
        print('keep ->', line.strip())
file.close()

# example with input: Coding
# keep -> Maths: Learn equations today
# skip -> Coding: Variables and loops
# keep -> Science: Photosynthesis
# skip -> Coding: If statements