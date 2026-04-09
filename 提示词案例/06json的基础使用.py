import json
# json是一种带有格式的字符串  便于不同程序之间的数据交互
#  json.dumps 把python数据结构转为json字符串
#  json.loads将json字符串转为python数据结构
d = {
    "name": "周杰伦",
    "age": "11",
    "gender": "男"
}
print(str(d))
s = json.dumps(d, ensure_ascii=False)
print("这里是json:" + s)

l = [
    {
        "name": "周杰伦",
        "age": "11",
        "gender": "男"
    },
    {
        "name": "蔡依林",
        "age": "12",
        "gender": "女"
    },
    {
        "name": "小明",
        "age": "15",
        "gender": "男"
    }
]
# 转换成json字符串
print("这里是字典" + json.dumps(l, ensure_ascii=False))

json_str = '{"name": "周杰伦", "age": "11", "gender": "男"}'
json_arrary_str = '[{"name": "周杰伦", "age": "11", "gender": "男"}]'
# 转换成python字典或者python列表
res_dict = json.loads(json_str)
print(res_dict, type(res_dict))

res_list = json.loads(json_arrary_str)
print(res_list, type(res_list))


