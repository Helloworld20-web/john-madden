filename = input("Enter a file to access: ")


n = int(input("How many characters to preview? "))
file = open(f"{filename}.txt", "r")
print(file.read(n))
file.close()
print()

file = open(f"{filename}.txt", "r")
lines = file.readlines()
file.close()
print("Total lines:", len(lines))
for i in range(len(lines)):
    print(i + 1, "->", lines[i].strip())
print()

start = input("Skip lines starting with: ")
file = open(f"{filename}.txt", "r")
for line in file:
    if line.startswith(start):
        print("skip ->", line.strip())
    else:
        print("keep ->", line.strip())
file.close()
print()

end = input("Skip lines ending with: ")
file = open(f"{filename}.txt", "r")
for line in file:
    if line.endswith(end):
        print("skip ->", line.strip())
    else:
        print("keep ->", line.strip())
file.close()
print()

numed = int(input("Enter number for steps: "))
outputfilename = input("Enter file output name")
file = open(f"{filename}.txt", "r")
lines = file.readlines()
file.close()
out = open(f"{outputfilename}.txt", "w")
for i in range(0, len(lines), 2):
    out.write(lines[i])
out.close()
print("Lines saved to lines.txt")
