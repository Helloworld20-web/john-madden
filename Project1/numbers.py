m = int(input("Enter a number: "))
file = open("words.txt", "r")
lines = file.readlines()
file.close()
out = open("odd-lines.txt", "w")
for i in range(0, len(lines), m):
    out.write(lines[i].strip())
out.close()
print("Odd lines saved to odd-lines.txt")