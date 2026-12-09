import streamlit as st
from google import genai
from google.genai import types

API_KEY = "AQ.Ab8RN6JcEdHgmguNKDqsoIKgkru21k-M4SDSiU1gTEnVbpN_2w"
client = genai.Client(vertexai=True,api_key=API_KEY)
NCCU_RESTAURANTS_DB = """
【政大周邊餐廳資料庫】
1. 高句麗
   - 類型：韓式 / 一般餐廳、火鍋
   - 價位：1-200 元
   - 招牌菜：豆腐鍋
   - 適合情境：一人用餐、朋友聚餐（步行約2分鐘）

2. 首思義義式餐坊
   - 類型：義式 / 一般餐廳、麵食
   - 價位：201-300 元
   - 招牌菜：海鮮濃湯披薩、蜂蜜冰淇淋
   - 適合情境：一人用餐、朋友聚餐

3. 土魠魚羹（指南路二段）
   - 類型：台式 / 小吃
   - 價位：1-200 元
   - 招牌菜：厚切土魠魚羹
   - 適合情境：一人用餐、月底救星

4. 政大關東煮
   - 類型：小吃
   - 價位：1-200 元
   - 招牌菜：白蘿蔔、溏心蛋
   - 適合情境：一人用餐、快速用餐（步行約3分鐘）

5. 金鰭日式料理
   - 類型：日式 / 一般餐廳
   - 價位：201-300 元
   - 招牌菜：蓋飯
   - 適合情境：一人用餐、朋友聚餐（步行約2分鐘）

6. 匠定食食堂
   - 類型：日式 / 一般餐廳
   - 價位：401-500 元
   - 招牌菜：炸豬排
   - 適合情境：一人用餐、朋友聚餐（步行約3分鐘）

7. 原丼力
   - 類型：日式 / 一般餐廳
   - 價位：1-200 元
   - 招牌菜：炸豬排
   - 適合情境：一人用餐、朋友聚餐

8. 兩隻佬食堂
   - 類型：日式 / 一般餐廳、麵食
   - 價位：201-300 元
   - 招牌菜：黑咖哩飯、蛤蜊雞腿麵
   - 適合情境：一人用餐、百元吃飽（步行約2分鐘）

9. 早點加薪
   - 類型：台式 / 早餐
   - 價位：1-200 元
   - 招牌菜：鹽味豬五花蛋餅
   - 適合情境：一人用餐、百元吃飽

10. 牛肉麵（指南路周邊）
    - 類型：中式 / 一般餐廳、小吃
    - 價位：1-200 元
    - 招牌菜：牛肉麵
    - 適合情境：一人用餐

11. 富美豚骨麻辣燙
    - 類型：中式 / 一般餐廳、小吃
    - 價位：1-200 元
    - 招牌菜：麻辣豚骨湯底
    - 適合情境：一人用餐、朋友聚餐

12. 小尚品精制鍋物（政大圖書館樓下）
    - 類型：火鍋
    - 價位：301-400 元
    - 招牌菜：小品經典鍋
    - 適合情境：一人用餐

13. 阿里郎韓國小吃
    - 類型：韓式 / 一般餐廳
    - 價位：201-300 元
    - 招牌菜：辣牛肉湯飯
    - 適合情境：一人用餐、朋友聚餐

14. 小曼谷泰國雲南料理
    - 類型：泰式・雲南 / 一般餐廳
    - 價位：301-400 元
    - 招牌菜：月亮蝦餅
    - 適合情境：朋友聚餐

15. 滇味廚房
    - 類型：雲南料理 / 一般餐廳、麵食
    - 價位：1-200 元
    - 招牌菜：椒麻雞
    - 適合情境：一人用餐、朋友聚餐

16. 浪速食堂
    - 類型：日式 / 一般餐廳
    - 價位：201-300 元
    - 招牌菜：歐姆蛋炸豬排咖哩飯
    - 適合情境：一人用餐、朋友聚餐（步行約2分鐘）

17. 左撇子（永康街）
    - 類型：中式 / 一般餐廳
    - 價位：1-200 元
    - 招牌菜：糖醋雞丁飯
    - 適合情境：一人用餐、朋友聚餐

18. 古早味蛋餅
    - 類型：台式 / 早餐
    - 價位：1-200 元
    - 招牌菜：豬排蛋餅
    - 適合情境：一人用餐、朋友聚餐（步行約2分鐘）

19. 李白 Breakfast x Coffee
    - 類型：早午餐 / 咖啡廳
    - 價位：1-200 元
    - 招牌菜：芋泥起司肉鬆
    - 適合情境：一人用餐、朋友聚餐（步行約3分鐘）

20. 口福豆漿店
    - 類型：台式 / 早餐
    - 價位：1-200 元
    - 招牌菜：豬排蛋餅
    - 適合情境：一人用餐、快速用餐（步行約2分鐘）

21. 飽飽食府（早午餐/宵夜）
    - 類型：中式 / 一般餐廳、早餐
    - 價位：1-200 元
    - 招牌菜：古早味炒泡麵
    - 適合情境：一人用餐、快速用餐（步行約1分鐘）

22. 雞肉本家（政大店）
    - 類型：中式 / 一般餐廳、便當
    - 價位：1-200 元
    - 招牌菜：好吃雞肉飯
    - 適合情境：一人用餐、快速用餐（步行約1分鐘）

23. 小陳牛肉麵（文山政大）
    - 類型：中式 / 一般餐廳
    - 價位：1-200 元
    - 招牌菜：台式乾麵 / 牛肉麵
    - 適合情境：一人用餐（步行約1分鐘）

24. 極鮮滷味
    - 類型：台式 / 一般餐廳、小吃
    - 價位：1-200 元
    - 招牌菜：滷味
    - 適合情境：一人用餐

25. One Day（健康飲食）
    - 類型：美式 / 健康飲食
    - 價位：1-200 元
    - 招牌菜：咖哩優格醬
    - 適合情境：一人用餐（步行約1分鐘）

26. 敏忠餐廳
    - 類型：中式 / 一般餐廳
    - 價位：1-200 元
    - 招牌菜：排骨炒飯
    - 適合情境：一人用餐、朋友聚餐（步行約2分鐘）

27. Lazy Pasta 慵懶義式廚房
    - 類型：義式 / 一般餐廳
    - 價位：301-400 元
    - 招牌菜：奶油雞肉蛋黃麵
    - 適合情境：朋友聚餐

28. 喜記港式燒臘
    - 類型：港式 / 一般餐廳、便當
    - 價位：1-200 元
    - 招牌菜：叉燒飯、燒肉
    - 適合情境：一人用餐（步行約2分鐘）

29. Come See Pizza
    - 類型：義式 / 一般餐廳
    - 價位：201-300 元
    - 招牌菜：手工披薩
    - 適合情境：朋友聚餐

30. 佳味鵝肉（美食鵝肉）
    - 類型：台式 / 一般餐廳
    - 價位：1-200 元
    - 招牌菜：鵝肉飯
    - 適合情境：一人用餐、快速用餐（步行約1分鐘）
"""

SYSTEM_PROMPT = f"""
你是一位熟悉國立政治大學（政大）周邊美食的 AI 聊天機器人。
請「嚴格根據」以下【政大周邊餐廳資料庫】回答使用者的問題，不要編造資料庫裡沒有的餐廳或招牌菜。

回答原則：
1. 推薦餐廳時，請清楚條列：**店名、料理類型、預算價位、招牌菜、適合情境**。
2. 若使用者選擇「查詢菜單/招牌菜」，請幫他整理資料庫中有記錄的「招牌菜」與「價位區間」，並說明目前資料庫僅收錄必點招牌菜（若需要完整菜單可至 Google Maps 查看）。
3. 語氣親切像政大同學，回答結尾可以主動提供 2~3 個下一步追問方向（例如：「要幫你篩選 200 元以內的嗎？」或「想看哪一間的招牌菜？」）。

{NCCU_RESTAURANTS_DB}
"""

st.set_page_config(page_title="政大美食雷達 AI", page_icon="🍜")
st.title("🍜 政大周邊美食推薦機器人")
st.caption("資料來源：政大附近餐廳資料庫（共收錄 30 家周邊餐廳）")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "嗨！我已經載入政大周邊 30 家餐廳的資料囉！你可以直接點選上方的**問題選項**，或告訴我你現在的預算、想吃什麼類型（日式/韓式/義式/早餐）！"}
    ]

def handle_user_input(user_text):
    st.session_state.messages.append({"role": "user", "content": user_text})
    
    contents = []
    for msg in st.session_state.messages:
        role = "user" if msg["role"] == "user" else "model"
        contents.append(types.Content(role=role, parts=[types.Part.from_text(text=msg["content"])]))

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.3, # 調低溫度確保嚴格遵守資料庫內容
        )
    )
    st.session_state.messages.append({"role": "assistant", "content": response.text})
st.markdown("##### 💡 點選問題選項：")
col1, col2, col3, col4 = st.columns(4)

quick_prompts = {
    "推薦餐廳": "請從資料庫中隨機推薦 3 間不同料理類型的政大周邊餐廳，並附上價位與招牌菜。",
    "招牌菜總覽": "請列出資料庫中日式與韓式餐廳的「店名」與「招牌菜」。",
    "菜單與價位": "我想看 200 元以下的餐廳有哪些？請列出店名、價位和招牌菜。",
    "聚餐推薦": "我們有一群朋友要聚餐，資料庫裡有哪些標註適合「朋友聚餐」的餐廳？"
}

if col1.button("🍱 推薦餐廳", use_container_width=True):
    handle_user_input(quick_prompts["推薦餐廳"])
if col2.button("🔥 招牌菜查詢", use_container_width=True):
    handle_user_input(quick_prompts["招牌菜總覽"])
if col3.button("📋 菜單與價位", use_container_width=True):
    handle_user_input(quick_prompts["菜單與價位"])
if col4.button("🍻 朋友聚餐", use_container_width=True):
    handle_user_input(quick_prompts["聚餐推薦"])

st.divider()
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("輸入問題（例如：趕時間快速用餐推薦、想吃蛋餅、Lazy Pasta 招牌菜）..."):
    handle_user_input(prompt)
    st.rerun()
