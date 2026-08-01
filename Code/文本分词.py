import csv  
import jieba.posseg as pseg  
import pandas as pd  
import jieba
import os
import re

# 读取CSV文件  
def read_csv(file_path):  
    try:
        # 尝试使用utf-8编码读取文件
        data = pd.read_csv(file_path, encoding='utf-8')
    except UnicodeDecodeError:
        # 如果utf-8编码失败，尝试使用gb18030编码
        data = pd.read_csv(file_path, encoding='gb18030')
    return data
  
# 写入CSV文件  
def write_csv(data, file_path):  
    data.to_csv(file_path, index=False, encoding='utf-8-sig')  
  
# 加载停用词和保留词  
def load_words(file_path):  
    with open(file_path, 'r', encoding='utf-8') as f:  
        words = [line.strip() for line in f]  
    return set(words)  



# 分词和词性标注，并过滤停用词，只保留名词、形容词和动词  
def segment_and_tag(sentence, stopwords):  
    words = pseg.cut(sentence)
    result = []  
    desired_pos = {'n', 'nr', 'ns', 'nt', 'nz', 'a', 'v'}  # 添加你想要的词性
    for word, flag in words:  
        # 只保留不在停用词列表中或者是在保留词列表中的词，并且是名词、形容词或动词  
        if word not in stopwords and flag in desired_pos:  
            result.append(word)  # 如果需要添加词性，可以改成 result.append(f"{word}/{flag}") 
    # for i, word in enumerate(result):
    #     if word in synonyms_dict:
    #         result[i] = synonyms_dict[word]
    return ' '.join(result)
  
# 主函数  
def batch_process_csv_files(folder_path, stopwords_file, keepwords_file, output_folder):  
    # 确保输出文件夹存在  
    if not os.path.exists(output_folder):  
        os.makedirs(output_folder)  
  
    # 加载停用词和保留词  
    stopwords = load_words(stopwords_file)  
  
    # 遍历文件夹中的所有文件  
    for filename in os.listdir(folder_path):  
        if filename.endswith('.csv'):  
            csv_file = os.path.join(folder_path, filename)  
            output_file = os.path.join(output_folder, filename)  
              
            # 读取CSV文件  
            data = read_csv(csv_file)  
    
            # 对第二列数据进行分词和词性标注，并保存到第三列  
            data['分词结果'] = data['cleaned_review'].apply(  # 使用列名而非硬编码索引
                lambda x: segment_and_tag(str(x) if not pd.isnull(x) else '', stopwords)) 
              
            # 写入CSV文件  
            write_csv(data, output_file)  
            print(f"Processed {filename} and saved to {output_file}")  
  
# 使用示例：  
input_folder = r'E:\MyStudy\生态系统文化服务\5A级景区数据\初步处理后文件\第二周_补'          # 输入文件夹路径
stopwords_file = 'E:\MyStudy\城垣杯\景区数据\停用词.txt'      # 停用词文件路径 
keepwords_file = 'E:\MyStudy\生态系统文化服务\百度词库\保留词典.txt'      # 保留词文件路径
output_folder = r'E:\MyStudy\生态系统文化服务\5A级景区数据\分词数据\第二周_补'        # 输出文件夹路径  

jieba.load_userdict(keepwords_file)

batch_process_csv_files(input_folder, stopwords_file, keepwords_file, output_folder)