import pandas as pd
import os
import re

#去除emoji等表情符号
def filter_emoji(desstr, restr=''):
    # 过滤表情
    try:
        co = re.compile(u'[\U00010000-\U0010ffff]')
    except re.error:
        co = re.compile(u'[\uD800-\uDBFF][\uDC00-\uDFFF]')
    return co.sub(restr, desstr)
  
def clean_text(text):  
    # 去除HTML标签  
    text = re.sub('<[^>]+>', '', text)  
    # 去除【】及其中的内容  
    text = re.sub(r'【.*?】', '', text)  
    # 去除#及其后面的内容，遇到空格停止（假设#后面是话题标签，不需要保留）  
    text = re.sub(r'#.*?\s', ' ', text)  
    # 去除emoji表情符号  
    text = filter_emoji(text)  
    # 删除换行符，并将它们替换为空格  
    text = text.replace('\n', ' ').replace('\r', ' ').replace('\t', ' ')  
    # 删除所有表情  
    text = filter_emoji(text)
    # 可以进一步压缩连续的空白字符为一个空格  
    text = re.sub(r'\s+', ' ', text).strip()
    return text  

# 读取数据
df = pd.read_csv(r'E:\MyWork\小红书\20240824 LDA主题聚类模型\武当山评论_时间排序_3000.csv')


columns_to_drop = ['用户名']
# 使用列表推导式来保留只存在于数据框中的列名
columns_to_drop = [column for column in columns_to_drop if column in df.columns]
# 一次性删除所有不需要的列
df = df.drop(columns=columns_to_drop) 
# 修改date列，确保其格式正确
df['用户评论时间'] = pd.to_datetime(df['用户评论时间'].astype(str), format='%Y/%m/%d')  # 确保日期格式正确，并转换为datetime类型
# 过滤出2023年的数据
df = df[df['用户评论时间'].between('2023-01-01', '2023-12-31')]
# 如果需要，可以将日期重新转换为字符串格式
df['用户评论时间'] = df['用户评论时间'].dt.strftime('%Y/%m/%d')
# 删除重复的评论  
df = df.drop_duplicates(subset=['用户评论内容'])
# 应用清洗函数到‘用户评论内容’列，并将结果保存到新列‘cleaned_review’  
df['cleaned_review'] = df['用户评论内容'].apply(clean_text)
# 删除review列
df = df.drop(['用户评论内容'], axis=1)

df.to_csv(r'E:\MyWork\小红书\20240824 LDA主题聚类模型\武当山评论_时间排序_3000_cleaned.csv', index=False,encoding='utf-8-sig')
