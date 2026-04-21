import os
import sys
from openai import OpenAI
from dotenv import load_dotenv


# 加载环境变量
load_dotenv()


def main():
    # 读取 API Key
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        print("❌ 错误：未配置 DEEPSEEK_API_KEY")
        sys.exit(1)


    # DeepSeek 官方接口
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com"
    )


    messages = []
    print("🤖 DeepSeek 终端流式智能对话")
    print("========================================")
    print("输入 exit / quit / q 退出程序\n")


    while True:
        # 用户输入
        user_input = input("👤 你：").strip()


        # 退出
        if user_input.lower() in ["exit", "quit", "q"]:
            print("\n👋 再见！")
            break
        
        if not user_input:
            print("⚠️ 请输入有效内容！")
            continue


        # 加入对话
        messages.append({"role": "user", "content": user_input})


        # 空一行再显示 AI
        print()


        # AI 开始回复
        print("🤖 AI：", end="", flush=True)
        reply = ""


        try:
            # 流式输出
            stream = client.chat.completions.create(
                model="deepseek-chat",
                messages=messages,
                stream=True
            )


            for chunk in stream:
                content = chunk.choices[0].delta.content
                if content:
                    print(content, end="", flush=True)
                    reply += content


            # 空一行 + 分割线 + 空一行
            print("\n")
            print("----------------------------------------")
            print()
            messages.append({"role": "assistant", "content": reply})


        except Exception as e:
            print(f"\n❌ 请求出错：{str(e)}")


if __name__ == "__main__":
    main()
