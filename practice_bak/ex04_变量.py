text = "风景园林是处理人与自然关系的学科"

count_dict = {}
for ch in text:
    count_dict[ch] = count_dict.get(ch, 0) + 1
sorted_items = sorted(count_dict.items(),key = lambda x:x[1],reverse=True)

for ch,count in sorted_items[:3]:
    print(f"'{ch}'出现了{count}次")
    