import json
from pprint import pprint

# 从文件读取JSON数据
with open(r".\tests\test_data\test1\sample-1.json", "r", encoding="utf-8") as f:
    data = json.load(f)  # json.load() 直接读取文件对象


# 打印数据
print("从文件读取的JSON数据：")
pprint(data)