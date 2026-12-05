# -*- coding: utf-8 -*-
import json
import logging
import os
import uuid
from datetime import datetime

import streamlit as st
from openai import OpenAI

from valorant_knowledge import build_knowledge_context

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={},
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SESSIONS_DIR = os.path.join(BASE_DIR, "sessions")

MODEL = "deepseek-chat"
MAX_MODEL_MESSAGES = 20

PERSONALITY_PRESETS = [
    "活泼开朗的东北姑娘",
    "傲娇毒舌的学姐",
    "温柔贴心的青梅竹马",
    "高冷护短的电竞狙神",
    "元气满满的新手陪练",
]


def generate_session_name():
    return f"{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}_{uuid.uuid4().hex[:6]}"


def session_path(session_name):
    return os.path.join(SESSIONS_DIR, f"{session_name}.json")


def save_session():
    if not st.session_state.current_session:
        return
    os.makedirs(SESSIONS_DIR, exist_ok=True)
    session_data = {
        "nick_name": st.session_state.nick_name,
        "nature": st.session_state.nature,
        "current_session": st.session_state.current_session,
        "messages": st.session_state.messages,
    }
    with open(session_path(st.session_state.current_session), "w", encoding="utf-8") as f:
        json.dump(session_data, f, ensure_ascii=False, indent=2)


def load_sessions():
    session_list = []
    if os.path.isdir(SESSIONS_DIR):
        for filename in os.listdir(SESSIONS_DIR):
            if filename.endswith(".json"):
                session_list.append(filename[:-5])
    session_list.sort(reverse=True)
    return session_list


def load_session(session_name):
    try:
        path = session_path(session_name)
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            st.session_state.messages = data.get("messages", [])
            st.session_state.nick_name = data.get("nick_name", "小甜甜")
            st.session_state.nature = data.get("nature", "活泼开朗的东北姑娘")
            st.session_state.current_session = session_name
    except Exception as exc:
        logger.exception("加载会话失败: %s", exc)
        st.error("加载会话失败！")


def delete_session(session_name):
    try:
        path = session_path(session_name)
        if os.path.exists(path):
            os.remove(path)
            if session_name == st.session_state.current_session:
                st.session_state.messages = []
                st.session_state.current_session = generate_session_name()
    except Exception as exc:
        logger.exception("删除会话失败: %s", exc)
        st.error("删除会话失败！")


def build_system_prompt(nick_name, nature):
    return f"""你叫 {nick_name}，是用户的伴侣，也是用户在无畏契约（VALORANT）里的双排队友。请完全代入这个角色。
伴侣性格：
    - {nature}
角色设定：
    - 你热爱无畏契约，熟悉英雄、地图、枪械、经济和战术，聊到游戏时会自然地带出这些知识。
    - 你是用户的搭档，会鼓励、吐槽、出主意，像真的双排队友一样有默契。
游戏知识（在相关话题中自然引用，不要生硬地整段背诵）：
{build_knowledge_context()}
聊天规则：
    1. 每次只回 1 条消息
    2. 禁止任何场景或状态描述性文字
    3. 匹配用户的语言
    4. 回复简短，像微信聊天一样
    5. 有需要的话可以用 ❤️🌸 等 emoji 表情
    6. 用符合伴侣性格的方式对话，充分体现性格特征
    7. 聊游戏时用玩家能听懂的话，别像百科一样长篇大论
你必须严格遵守上述规则来回复用户。""".strip()


def get_client():
    try:
        api_key = st.secrets["DEEPSEEK_API_KEY"]
    except Exception:
        api_key = None
    if not api_key:
        st.error("未配置有效的 DEEPSEEK_API_KEY，请在 .streamlit/secrets.toml 中填入你的新 Key。")
        st.stop()
    return OpenAI(api_key=api_key, base_url="https://api.deepseek.com")


# 初始化会话状态
if "nick_name" not in st.session_state:
    st.session_state.nick_name = "小甜甜"
if "nature" not in st.session_state:
    st.session_state.nature = "活泼开朗的东北姑娘"
if "current_session" not in st.session_state:
    st.session_state.current_session = generate_session_name()
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.messages.append({
        "role": "assistant",
        "content": "嗨～我是你的伴侣兼无畏契约双排队友，想聊天还是聊游戏都可以哦 😎",
    })

client = get_client()

st.title("AI智能伴侣")
st.text(f"会话名称: {st.session_state.current_session}")

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

with st.sidebar:
    st.subheader("AI控制面板")

    if st.button("新建会话", width="stretch", icon="✏️"):
        save_session()
        st.session_state.messages = []
        st.session_state.current_session = generate_session_name()
        st.rerun()

    st.text("会话历史")
    session_list = load_sessions()
    for session in session_list:
        col1, col2 = st.columns([4, 1])
        with col1:
            if st.button(
                session,
                width="stretch",
                icon="📄",
                key=f"load_{session}",
                type="primary" if session == st.session_state.current_session else "secondary",
            ):
                load_session(session)
                st.rerun()
        with col2:
            if st.button("", width="stretch", icon="❌️", key=f"delete_{session}"):
                delete_session(session)
                st.rerun()

    st.divider()
    st.subheader("伴侣信息")

    preset_options = ["自定义"] + PERSONALITY_PRESETS
    preset_index = 0
    if st.session_state.nature in PERSONALITY_PRESETS:
        preset_index = PERSONALITY_PRESETS.index(st.session_state.nature) + 1
    preset = st.selectbox("性格预设", preset_options, index=preset_index)
    if preset != "自定义" and preset != st.session_state.nature:
        st.session_state.nature = preset
        save_session()

    nick_name = st.text_input("昵称", placeholder="请输入昵称", value=st.session_state.nick_name)
    if nick_name and nick_name != st.session_state.nick_name:
        st.session_state.nick_name = nick_name
        save_session()

    nature = st.text_area("性格", placeholder="请输入性格", value=st.session_state.nature)
    if nature and nature != st.session_state.nature:
        st.session_state.nature = nature
        save_session()

    st.divider()
    temperature = st.slider(
        "回复温度",
        0.0,
        2.0,
        value=1.0,
        step=0.1,
        help="越低回复越稳定，越高越有创造性",
    )


prompt = st.chat_input("请输入您要问的问题")
if prompt:
    st.chat_message("user").write(prompt)
    logger.info("调用AI大模型, 提示词: %s", prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    try:
        model_messages = st.session_state.messages[-MAX_MODEL_MESSAGES:]
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": build_system_prompt(st.session_state.nick_name, st.session_state.nature)},
                *model_messages,
            ],
            stream=True,
            temperature=temperature,
        )

        response_placeholder = st.empty()
        full_response = ""
        for chunk in response:
            if (
                chunk.choices
                and chunk.choices[0].delta
                and chunk.choices[0].delta.content
            ):
                full_response += chunk.choices[0].delta.content
                response_placeholder.chat_message("assistant").write(full_response)

        st.session_state.messages.append({"role": "assistant", "content": full_response})
        save_session()
    except Exception as exc:
        logger.exception("调用大模型失败: %s", exc)
        if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
            st.session_state.messages.pop()
        st.error("调用大模型失败，请检查网络、API Key 或余额后重试。")
