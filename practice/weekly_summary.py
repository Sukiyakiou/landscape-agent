#01
name = input("你的名字")
age = int(input("你的年龄"))

print(f"01:你好,{name},明年你{age + 1}岁")
print("------------------------")

#02
scores = [88,92,75,60,95]

average = sum(scores)/len(scores)

scores_max = max(scores)
scores_min = min(scores)
print(f"02:平均数:{average:.1f},最高分:{scores_max},最低分:{scores_min}")
print("------------------------")

#03
nums = list(range(1,21))
print(f"03:{nums[:5]}")
print(nums[-5:])
for num in nums:
    if num % 2 == 0:
        print(num)
print(nums[::-1])
print("------------------------")

#04
text = "风风景园林是是处理人人人与自自然关系系的学科"

count_dict = {}
for ch in text:
    count_dict[ch] = count_dict.get(ch,0) + 1

sorted_items = sorted(count_dict.items(),key=lambda x:x[1],reverse=True)
print("04:")
for ch,count in sorted_items[:3]:
    print(f"{ch}:{count}")
print("------------------------")

#05
students = [
    {"name": "小林", "score": 88},
    {"name": "小周", "score": 95},
    {"name": "小陈", "score": 72},
]
sorted_students = sorted(students,key = lambda x:x["score"],reverse=True)

print("05")
for student in sorted_students:
    print(f"{student['name']}:{student['score']}")
print("------------------------")

#06
print("06")
count = 0
for num in range(1,101):

    if (num % 3 == 0) != (num % 5 == 0):
        print(num)
        count += 1
print(count)
print("------------------------")

#07
def is_prime(n):
    for num in range(2,int(n**0.5) + 1):
        if n % num == 0:
            return False
    
    return True
for num in range(2,50):
    if is_prime(num):
        print(num)
    else:
        continue
print("------------------------")

#08
def greet(name,prefix = "你好"):
    print(f"{prefix},{name}")

name = input("请问你叫什么名字：")
greet(name,)
greet(name,"嗨")
print("------------------------")

#09
#法一
url = "https://example.com/course?course=landscape&week=3"

params_course = url.split("?")[1]
params_value = params_course.split("&")

result = {}

for param in params_value:
    key,value = param.split("=")
    result[key] = value
print(f"course:{result['course']},week:{result['week']}") 
print("------------------------")

#10
nums = [88, 92, 75, 60, 95]

with open("tmp/scores.txt","w",encoding="utf-8") as f:
    for num in nums:
        f.write(str(num) + "\n")
num_sum = 0
with open("tmp/scores.txt","r",encoding="utf-8") as f:
    for line in f:
        num_sum += int(line.strip())
print("------------------------")

#11
try:
    with open("nothing.txt","r",encoding="utf-8") as f:
        print(" ")
except FileNotFoundError as m:
    print(f"文件不存在,{m}")
