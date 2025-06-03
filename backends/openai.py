import openai
def gen_msg(diff):
    client = openai.OpenAI()
    res = client.chat.completions.create(model='gpt-4o', messages=[{'role':'user','content':f'Gen commit for {diff}'}])
    return res.choices[0].message.content
