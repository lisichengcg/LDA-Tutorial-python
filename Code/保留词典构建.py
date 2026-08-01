import jieba.posseg as pseg
n = 'n'
# 打开并读取文本文件，假设每行是一个词汇
with open('dict_file_5272_20150413145446.txt', 'r', encoding='gb18030') as file:
    for line in file:
        # 去除行尾的换行符（如果存在）
        word = line.strip()
        if word:  # 跳过空行
            with open('景区词汇2.txt', 'a', encoding='utf-8') as output_file:
                output_file.write(f'{word} {n}\n')

print('词性标注完成并写入文件。')