from gensim.models import LdaModel
import pandas as pd
from gensim.corpora import Dictionary
from gensim import corpora, models
import csv
import pyLDAvis.gensim_models
 
# 准备数据
PATH = "武当山评论_时间排序_3000_cleaned_seg.csv"
 
file_object2=open(PATH,encoding = 'utf-8',errors = 'ignore').read().split('\n')  #一行行的读取内容
data_set=[] #建立存储分词的列表
for i in range(len(file_object2)):
    result=[]
    seg_list = file_object2[i].split()
    for w in seg_list :#读取每一行分词
        result.append(w)
    data_set.append(result)
 
dictionary = corpora.Dictionary(data_set)  # 构建词典
corpus = [dictionary.doc2bow(text) for text in data_set]
 
lda = LdaModel(corpus=corpus, id2word=dictionary, num_topics=19, passes = 30,random_state=1)
# 获取每行文本的主题分布
document_topics = lda.get_document_topics(corpus)

# 准备一个字典来存储每个词汇及其最可能的主题
word_topics = {}

# 遍历每行文本及其主题分布
for doc_index, topic_distribution in enumerate(document_topics):
    for topic_id, probability in topic_distribution:
        # 遍历当前文档（行）的词汇
        for word_id, _ in dictionary.doc2bow(data_set[doc_index]):
            word = dictionary[word_id]
            # 检查该词汇是否已经有主题分配，如果没有或新主题的概率更高，则更新它
            if word not in word_topics or probability > word_topics.get(word, (0, None))[0]:
                word_topics[word] = (probability, topic_id)

# 创建一个新的CSV文件，保存每个词汇和它的最可能主题编号
output_word_topics_path = r"word_topics.csv"
with open(output_word_topics_path, 'w', encoding='utf-8-sig', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Word", "Most Probable Topic ID", "Probability"])
    for word, (probability, topic_id) in word_topics.items():
        writer.writerow([word, topic_id, probability])

print(f"词汇和它们的最可能主题已保存到文件：{output_word_topics_path}")
 
# for i in lda.get_document_topics(corpus)[:]:
#     listj=[]
#     for j in i:
#         listj.append(j[1])
#     bz=listj.index(max(listj))
#     print(i[bz][0])

# 获取每行文本的主题分布
lda_display = pyLDAvis.gensim_models.prepare(lda, corpus, dictionary) 

# 这部分代码是保存可视化结果中，主题词频分布的表格
df_1 = lda_display[0][:]
df_2 = lda_display[1][:]
df_3 = lda_display[2][:]

df_1.to_csv('Topic_Freq_1.csv',index=False, encoding='utf-8-sig')
df_2.to_csv('Topic_Freq_Total_Term_2.csv',index=False, encoding='utf-8-sig')
df_3.to_csv('Topic_Freq_Term_3.csv',index=False, encoding='utf-8-sig')

# 保存可视化结果
pyLDAvis.save_html(lda_display, 'lda_visualization_4_19_去除空白行.html')

print(f"文本和相应的主题已保存到文件")