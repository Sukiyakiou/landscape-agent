list = [88,92,75,60,95]
with open("scores.txt","w",encoding="UTF-8") as f:
    for line in list:
        f.write(str(line) + "\n")
num = 0
with open("scores.txt","r",encoding="UTF-8") as f:
    for line in f:
        num += int(line)

print(num)