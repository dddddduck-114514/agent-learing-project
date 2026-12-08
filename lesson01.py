import json

def summrize(text:str)->dict:
    return{
        "summrize":text[:12],
        "original_length":len(text),
    }

request={
    "text":"我正在学习如何把网页中的数据保存到数据库。"
}

response=summrize(request["text"])
print(json.dumps(response, ensure_ascii=False, indent=2))