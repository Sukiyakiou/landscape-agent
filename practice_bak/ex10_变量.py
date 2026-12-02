my_list = [88,92,75,60,95]
with open("tmp/scores.txt","w",encoding="UTF-8") as f:
    for line in my_list:
        f.write(str(line) + "\n")
num = 0
with open("tmp/scores.txt","r",encoding="UTF-8") as f:
    for line in f:
        num += int(line)

print(num)