# 中文文本 LDA 主题模型教程（Python）

![项目封面](./Picture/封面.png)

本项目提供了一套基于 Python 的中文文本 LDA（Latent Dirichlet Allocation，隐含狄利克雷分配）主题模型分析流程。

项目以旅游景区网络评论数据为示例，演示如何完成：

* 原始评论数据清洗
* 中文分词与词性筛选
* 停用词过滤与自定义词典加载
* 百度词库格式转换
* LDA 最优主题数量选择
* LDA 主题模型训练
* 主题词及词语主题归属导出
* pyLDAvis 交互式主题可视化

本项目适合希望使用 Python 对中文评论、社交媒体文本、访谈材料或其他短文本开展主题建模的初学者。

---

## 1. 项目流程

完整分析流程如下：

```text
原始评论数据
    ↓
文本清洗
    ↓
构建并加载自定义词典
    ↓
Jieba 分词与词性筛选
    ↓
生成分词语料
    ↓
计算不同主题数的 Coherence
    ↓
确定 LDA 主题数量
    ↓
训练 LDA 模型
    ↓
导出主题词与主题分布
    ↓
生成 pyLDAvis 可视化结果
```

项目中的示例数据为武当山游客评论数据。

---

## 2. 项目结构

```text
LDA-Tutorial-python/
├── Code/
│   ├── 数据清洗.py
│   ├── 文本分词.py
│   ├── 百度词库转换txt.py
│   ├── 保留词典构建.py
│   ├── lda_确定最优主题数.py
│   └── lda_预测与可视化.py
│
├── Data/
│   ├── 武当山评论_时间排序_3000.csv
│   ├── 武当山评论_时间排序_3000_cleaned.csv
│   └── word_topics.csv
│
├── Picture/
│   ├── 封面.png
│   ├── 操作步骤1.png
│   ├── 操作步骤2.png
│   ├── 数据清洗.png
│   ├── 文本分词.png
│   ├── 百度词库格式转换.png
│   ├── 保留词典构建.png
│   ├── 确认LDA最优主题数.png
│   └── LDA词汇预测与结果可视化.png
│
└── Tutor/
    └── 20240824 LDA主题聚类模型.docx
```

### 脚本说明

| 脚本               | 功能                                         |
| ---------------- | ------------------------------------------ |
| `数据清洗.py`        | 清除 HTML 标签、Emoji、话题标签和多余空白，筛选指定时间范围并删除重复评论 |
| `百度词库转换txt.py`   | 将百度输入法 `.bdict` 词库转换为文本词典                  |
| `保留词典构建.py`      | 将普通词语列表转换为 Jieba 用户词典格式                    |
| `文本分词.py`        | 使用 Jieba 对评论进行分词，过滤停用词并保留指定词性              |
| `lda_确定最优主题数.py` | 计算不同主题数量下的 Coherence 或 Perplexity，并绘制变化曲线  |
| `lda_预测与可视化.py`  | 训练 LDA 模型，导出主题数据并生成 pyLDAvis 可视化页面         |

---

## 3. 环境要求

建议使用虚拟环境运行本项目。

主要依赖如下：

```text
Python
pandas
numpy
matplotlib
jieba
gensim
pyLDAvis
```

安装依赖：

```bash
pip install pandas numpy matplotlib jieba gensim pyLDAvis
```

使用 Conda 时可以先创建独立环境：

```bash
conda create -n lda-tutorial python=3.11
conda activate lda-tutorial
pip install pandas numpy matplotlib jieba gensim pyLDAvis
```

---

## 4. 快速开始

### 4.1 克隆仓库

```bash
git clone https://github.com/lisichengcg/LDA-Tutorial-python.git
cd LDA-Tutorial-python
```

### 4.2 修改文件路径

当前脚本中保留了原始项目使用的 Windows 本地绝对路径，例如：

```python
df = pd.read_csv(
    r"E:\MyWork\小红书\20240824 LDA主题聚类模型\武当山评论_时间排序_3000.csv"
)
```

运行前需要将路径修改为自己电脑中的实际路径。

推荐使用相对路径：

```python
df = pd.read_csv(
    "./Data/武当山评论_时间排序_3000.csv",
    encoding="utf-8-sig"
)
```

不同操作系统的路径写法可能存在差异。使用 Windows 绝对路径时，建议在字符串前添加 `r`：

```python
file_path = r"D:\LDA-Tutorial-python\Data\data.csv"
```

---

## 5. 数据格式

### 5.1 原始评论数据

`数据清洗.py` 默认使用以下字段：

| 字段       | 说明             |
| -------- | -------------- |
| `用户名`    | 评论用户名称，可在清洗时删除 |
| `用户评论时间` | 评论发布时间         |
| `用户评论内容` | 原始评论文本         |

示例：

```csv
用户名,用户评论时间,用户评论内容
用户A,2023/05/01,武当山风景优美，道教文化氛围浓厚。
用户B,2023/06/12,景区很大，建议预留充足游览时间。
```

如使用自己的数据，需要在脚本中修改对应的字段名称。

### 5.2 分词语料

LDA 脚本读取的语料应满足：

* 每行代表一条评论或一篇文档；
* 词语之间使用空格分隔；
* 不包含表头；
* 不建议混入日期、用户名等非文本字段。

示例：

```text
武当山 风景 优美 道教 文化 氛围 浓厚
景区 面积 很大 建议 预留 游览 时间
建筑 历史 悠久 自然 景观 壮观
```

运行 `文本分词.py` 后，可以将生成文件中的 `分词结果` 列单独导出，作为 LDA 模型的输入语料。

---

## 6. 使用步骤

### 步骤一：清洗评论数据

打开：

```text
Code/数据清洗.py
```

根据自己的数据修改：

```python
df = pd.read_csv("原始数据路径")
```

以及评论时间、评论内容等字段名称。

运行：

```bash
python Code/数据清洗.py
```

该脚本主要执行：

* 删除 HTML 标签；
* 删除 `【】` 中的内容；
* 删除话题标签；
* 删除 Emoji；
* 处理换行符和多余空格；
* 按评论时间筛选数据；
* 删除重复评论；
* 生成 `cleaned_review` 字段。

![数据清洗](./Picture/数据清洗.png)

---

### 步骤二：准备停用词和保留词典

停用词是指对主题识别作用较小的高频词，例如：

```text
的
了
是
这个
感觉
比较
```

保留词典用于确保领域专有名词不会被错误拆分，例如：

```text
武当山
紫霄宫
金顶
太子坡
道教文化
```

Jieba 用户词典通常采用以下格式：

```text
武当山 10 ns
紫霄宫 10 ns
道教文化 10 n
```

其中：

* 第一列为词语；
* 第二列为可选词频；
* 第三列为可选词性。

---

### 步骤三：转换百度词库

如使用百度输入法的 `.bdict` 词库，可以运行：

```bash
python Code/百度词库转换txt.py
```

运行前需要修改：

```python
path = r"你的百度词库文件路径.bdict"
```

脚本将 `.bdict` 文件转换为普通文本文件。

![百度词库转换](./Picture/百度词库格式转换.png)

---

### 步骤四：构建保留词典

打开：

```text
Code/保留词典构建.py
```

修改输入文件和输出文件名称后运行：

```bash
python Code/保留词典构建.py
```

该脚本会将词语转换为：

```text
词语 n
```

的格式，以便作为 Jieba 用户词典使用。

![保留词典构建](./Picture/保留词典构建.png)

---

### 步骤五：中文分词

打开：

```text
Code/文本分词.py
```

修改以下配置：

```python
input_folder = r"待分词CSV文件所在文件夹"
stopwords_file = r"停用词文件路径"
keepwords_file = r"保留词典文件路径"
output_folder = r"分词结果输出文件夹"
```

运行：

```bash
python Code/文本分词.py
```

脚本默认保留以下词性：

```python
desired_pos = {
    "n",   # 普通名词
    "nr",  # 人名
    "ns",  # 地名
    "nt",  # 机构名
    "nz",  # 其他专名
    "a",   # 形容词
    "v"    # 动词
}
```

可以根据研究目的修改保留词性。例如，只分析景观实体时，可以优先保留名词；分析游客体验时，可以同时保留动词和形容词。

![文本分词](./Picture/文本分词.png)

---

### 步骤六：确定最优主题数量

打开：

```text
Code/lda_确定最优主题数.py
```

修改分词语料路径：

```python
PATH = "分词语料文件路径"
```

当前脚本测试的主题数量范围为：

```python
x = range(2, 16)
```

即依次测试 2 至 15 个主题。

运行：

```bash
python Code/lda_确定最优主题数.py
```

脚本默认计算 `c_v` Coherence：

```python
ldacm = CoherenceModel(
    model=ldamodel,
    texts=data_set,
    dictionary=dictionary,
    coherence="c_v"
)
```

一般来说，Coherence 较高意味着主题内部的词语具有更好的语义一致性。但主题数量不能只根据最高值机械确定，还应同时考虑：

1. 不同主题之间是否具有足够区分度；
2. 每个主题是否具有清晰、可解释的含义；
3. 主题结果是否符合研究问题；
4. 相邻主题是否存在明显重复；
5. 主题数量是否便于后续人工命名和分析。

如需改为困惑度分析，可以启用脚本中的 `perplexity()` 函数。

![确定最优主题数](./Picture/确认LDA最优主题数.png)

---

### 步骤七：训练模型并生成可视化结果

打开：

```text
Code/lda_预测与可视化.py
```

修改语料路径和主题数量：

```python
PATH = "分词语料文件路径"

lda = LdaModel(
    corpus=corpus,
    id2word=dictionary,
    num_topics=19,
    passes=30,
    random_state=1
)
```

其中：

| 参数             | 说明             |
| -------------- | -------------- |
| `num_topics`   | 需要提取的主题数量      |
| `passes`       | 模型遍历语料的训练轮次    |
| `random_state` | 随机种子，用于提高结果复现性 |
| `id2word`      | 词典对象           |
| `corpus`       | 文档—词频稀疏矩阵      |

运行：

```bash
python Code/lda_预测与可视化.py
```

脚本将生成以下结果：

```text
word_topics.csv
Topic_Freq_1.csv
Topic_Freq_Total_Term_2.csv
Topic_Freq_Term_3.csv
lda_visualization_*.html
```

主要文件说明：

| 文件                            | 内容                  |
| ----------------------------- | ------------------- |
| `word_topics.csv`             | 词语、最可能所属主题及相应概率     |
| `Topic_Freq_1.csv`            | pyLDAvis 主题频率相关数据   |
| `Topic_Freq_Total_Term_2.csv` | 全部词语总体频率数据          |
| `Topic_Freq_Term_3.csv`       | 主题内部词语频率数据          |
| `lda_visualization_*.html`    | 可在浏览器中打开的交互式主题可视化页面 |

![LDA可视化](./Picture/LDA词汇预测与结果可视化.png)

---

## 7. pyLDAvis 可视化说明

pyLDAvis 页面通常包括两个区域。

### 左侧：主题间距离图

* 每个圆代表一个主题；
* 圆的面积表示主题在全部语料中的占比；
* 圆心之间的距离表示主题差异程度；
* 主题圆大量重叠，可能意味着部分主题语义相似。

### 右侧：主题关键词

* 显示选中主题中的高相关词语；
* 蓝色条表示词语在全部语料中的总体频率；
* 红色条表示词语在当前主题中的频率；
* 可以调整 λ 参数观察主题的高频词和专属性词语。

LDA 主题需要结合关键词、代表性文本和研究背景进行人工命名，不能仅根据单个高频词判断主题含义。

---

## 8. 参数调整建议

### `num_topics`

主题数量。建议先使用 Coherence 对多个候选主题数进行比较，再结合可解释性确定。

### `passes`

完整遍历语料的次数。较大的数值可能提高模型稳定性，但也会增加运行时间。

### `random_state`

固定随机种子可以让多次运行获得相对稳定的结果。

### `num_words`

控制每个主题输出的关键词数量：

```python
ldamodel.print_topics(
    num_topics=num_topics,
    num_words=10
)
```

### `desired_pos`

控制分词阶段保留的词性。应根据研究问题选择，而不是固定保留所有词性。

---

## 9. 常见问题

### 9.1 找不到文件

错误示例：

```text
FileNotFoundError: No such file or directory
```

请检查：

* 文件路径是否正确；
* 文件名和后缀是否正确；
* Windows 路径是否使用了原始字符串 `r"..."`；
* 当前终端所在目录是否为项目根目录。

### 9.2 CSV 编码错误

错误示例：

```text
UnicodeDecodeError
```

可以依次尝试：

```python
pd.read_csv(file_path, encoding="utf-8")
pd.read_csv(file_path, encoding="utf-8-sig")
pd.read_csv(file_path, encoding="gb18030")
```

### 9.3 中文字体无法显示

脚本使用：

```python
plt.rcParams["font.sans-serif"] = ["SimHei"]
```

如果系统没有安装黑体，可以替换为本机已有的中文字体。

### 9.4 pyLDAvis 无法导入

项目使用：

```python
import pyLDAvis.gensim_models
```

请确认已安装 pyLDAvis：

```bash
pip install pyLDAvis
```

### 9.5 LDA 结果每次不同

LDA 包含随机初始化过程，应设置：

```python
random_state=1
```

同时尽量保持相同的数据、词典、主题数量和训练参数。

### 9.6 主题关键词中存在无意义词语

可以通过以下方式改善：

* 扩充停用词表；
* 删除过短或过长的词；
* 增加领域自定义词典；
* 优化词性筛选范围；
* 合并同义词；
* 删除低频词和极高频词；
* 检查分词语料是否混入日期、表头或其他字段。

---

## 10. 使用注意事项

1. 当前代码属于教学和研究示例，部分路径、字段名称和输出文件名需要手动修改。
2. 示例脚本主要针对中文评论数据，应用于其他数据时需要调整清洗规则。
3. LDA 是无监督概率主题模型，输出主题需要研究者进行解释和命名。
4. Coherence 和 Perplexity 只能辅助选择主题数量，不能替代人工判断。
5. 数据预处理方式会显著影响最终主题结果。
6. 使用网络评论数据开展研究时，应注意数据来源、隐私保护和平台使用规范。

---

## 11. 后续优化方向

欢迎通过 Issue 或 Pull Request 改进本项目。

计划优化方向包括：

* [ ] 增加 `requirements.txt`
* [ ] 将本地路径统一改为配置文件
* [ ] 增加命令行参数
* [ ] 将数据清洗、分词和建模封装为函数
* [ ] 增加低频词与高频词过滤
* [ ] 增加文档—主题分布导出
* [ ] 增加代表性评论提取
* [ ] 增加 Jupyter Notebook 教程
* [ ] 增加完整的示例运行结果
* [ ] 增加模型保存与重新加载功能

---

## 12. 参考资料

* [Gensim Documentation](https://radimrehurek.com/gensim/)
* [Jieba 中文分词](https://github.com/fxsjy/jieba)
* [pyLDAvis](https://github.com/bmabey/pyLDAvis)
* [scikit-learn：Latent Dirichlet Allocation](https://scikit-learn.org/stable/modules/decomposition.html#latentdirichletallocation)

---

## 13. License

当前仓库暂未添加开源许可证。

如计划允许他人复制、修改或分发本项目，建议在仓库中补充适当的 `LICENSE` 文件。
