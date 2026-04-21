# 项目名称

基于 Python 调用 DeepSeek API 的终端流式对话程序

## 项目简介

这是一个使用 Python 调用 DeepSeek API 实现的终端流式对话程序，支持终端输入输出、流式输出效果，可通过退出命令终止程序，同时兼顾 API Key 的安全配置方式。

## 我完成的内容

- 使用 venv 创建虚拟环境
- 安装项目所需依赖
- 通过环境变量读取 API Key（也支持 .env 文件配置）
- 调用 DeepSeek API 实现对话能力
- 实现终端输入输出交互逻辑
- 实现 API 返回结果的流式输出
- 支持自定义退出命令终止程序

## 运行方式

### 1. 创建虚拟环境

首先创建并激活名为` .venv `的虚拟环境：
 
```bash

# 创建虚拟环境
python -m venv .venv

# Windows 激活虚拟环境
.venv\Scripts\activate
```

### 2. 安装依赖

激活虚拟环境后，安装` requirements.txt `中的依赖：

```bash

pip install -r requirements.txt
```

### 3. 配置 API Key

配置 `DEEPSEEK_API_KEY` 环境变量

```bash

# Windows
set DEEPSEEK_API_KEY=你的API密钥
```

创建` .env `文件

在项目根目录创建 .env 文件，写入以下内容：

```plaintext

DEEPSEEK_API_KEY=你的API密钥
```

### 4. 运行程序

运行 `python main.py`。

```bash

python main.py
```

### 5. 退出对话

程序运行中，输入以下任意内容即可退出对话：

- exit
- quit
- q

### 6. 效果截图

![页面截图](./屏幕截图%202026-04-21%20224625.png)

## 实现思路

通过读取环境变量（或 .env 文件）中的 DeepSeek API Key 完成接口鉴权，调用 DeepSeek 对话 API 后，将返回的结果以流式方式输出到终端，同时监听终端输入，实现用户与 AI 的实时交互，并支持退出命令终止程序运行。
