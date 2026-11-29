from urllib.parse import urlparse, parse_qs
#法一
url = "https://example.com/course?course=landscape&week=3"

params_course = url.split("?")[1]

params_value = params_course.split("&")

result = {}
for param in params_value:
    key,value = param.split("=")
    result[key] = value
print(f"course:{result['course']},week:{result['week']}") 

#法二
parsed_url = urlparse(url)
query_dict = parse_qs(parsed_url.query)
print(f"course: {query_dict['course'][0]}, week: {query_dict['week'][0]}")