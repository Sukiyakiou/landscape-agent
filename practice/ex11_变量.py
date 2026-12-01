try:
    with open("nothing.txt","r",encoding="utf-8") as f:
        print("111")
except FileNotFoundError as m:
    print("文件不存在,nothing.txt")    
