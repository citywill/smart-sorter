# 开发提示词

## 类库

### 分类器

@classifier.py 创建一个函数，对用户输入的内容进行分类。分类的方案如下：读取 prompts 目录下所有子目录下的 classifier.txt ，将子目录名和文件内容组合成一个字典，以子目录名为键，文件内容为值。将这个字典构造称一个用来分类的提示词，要求大模型（使用 @llm_chat）根据文件内容的描述进行分类，返回分类结果，以json输出。

### 筛查器

@detector.py 创建一个函数，对用户输入的内容进行筛查，返回筛查结果。
首先使用 @classifier.py 进行分类，根据返回结果，查找prompts目录下对应的entities_extractor.txt，获得实体抽取提示词，然后使用 @entities_extractor.py ，抽取实体信息。返回检测结果，以json输出：
```json
{
  "data": [
    {
      "classify": "分类名称",
      "reason": "推理过程",
      "entities": 实体抽取结果
    },
    ...
  ],
}
```

### 实体抽取器

@entities_extractor.py 创建一个函数，对用户输入的实体抽取规则作为系统prompt，将用户输入的内容作为用户prompt，要求大模型进行实体抽取。返回结果，以json输出。

### 提示词管理

@prompt_management.py 创建四个函数，分别是
读取提示词、创建提示词、更新提示词、删除提示词

1. 读取提示词，返回一个json列表，包括所有的提示词
2. 创建提示词，输入提示词的名称、分类提示词、实体提取提示词，将提示词写入prompts目录
3. 更新提示词，输入提示词的名称、分类提示词、实体提取提示词，如果同名目录在prompts存在，则更新，否则报错。
4. 删除提示词，输入提示词的名称，删除prompts目录下对应的子目录。

## 界面

### 提示词设计器

@ui.py 在提示词设计器页面，创建两个表单：用户输入表单和提示词创建表单。用户输入表单包括一个用户输入框（多行）和提交按钮。用户提交后，将输入内容调用 @prompt_generator.py 的 @generate_classification_prompt 函数，将返回的json中的title和prompt分别存放到提示词创建表单的分类名称和分类提示词文本框中，其中分类提示词文本框是多行。同时调用 @generate_detection_prompt ，将返回的检测提示词文本存放到检测提示词多行文本框中。三个文本框共用户修改。用户可以点击提交提示词按钮，以将提示词存放到文件中。其中，所有的提示词要存放到prompts/{分类名称}目录下，分别将分类提示词存入clasifier.txt，将检测提示词存放到detector.txt中。

### 线索筛查Demo

@clue_detector.py 

界面设计：

分成左右两列，左边是线索输入表单，用户可以输入线索，并可以点击筛查按钮；右边是筛查结果，使用手风琴效果展示。

流程如下：

当用户提交筛查按钮后，将数据提交给 @detector.py 的 @detect_content 函数，将返回的数据渲染到右侧。

渲染规则：

- 如果分类结果为空，提示用户输入内容不属于任何已知分类
- 如果分类结果不为空，则通过手风琴展示1组或者多组结果，每组的名称为分类名
- 每组展示分类推理过程，以及实体抽取结果。实体抽取结果使用markdown，包含在json代码块中。

## api

使用fastapi开发一个api程序，包括以下api：

- classify：分类检测api，输入文本，返回分类结果。使用 @classifier.py 的 @classify_content 函数
- detector：线索筛查api，输入文本，返回筛查结果。使用 @detector.py 的 @detect_content 函数