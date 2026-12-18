import asyncio
import requests
import tokens_value

async def in_live():
    url = "https://apib.ruscord.net/users/myprofile"
    headers = {
        "accept": "application/json, text/plain, */*",
        "authorization": f"Bearer {tokens_value.JWT_Token}",
        "origin": "https://ruscord.net",
        "referer": "https://ruscord.net/",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36",
    }

    response = await asyncio.to_thread(requests.get, url, headers = headers)
    if response.status_code in [200, 201, 204]:
        status = response.json()["presence_status"]
        bot_uid = response.json()["uid"]           
        bot_username = response.json()["username"] 
        print(f"✅ Теперь нас видят\n Ник: {bot_username}\n UID: {bot_uid}\n Стату: {status}")
    else:
        print(f"❌ Ошибка онлайн-отображения: {response.status_code} - {response.text}")