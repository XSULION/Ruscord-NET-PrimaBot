import asyncio
import requests
import config
import tokens_value

async def login():
    url = "https://apib.ruscord.net/auth/login"
    headers = {
        "accept": "application/json, text/plain, */*",
        "origin": "https://ruscord.net",
        "referer": "https://ruscord.net/",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36", 
    }
    payload = {
                "user": config.username,
                "pass": config.password
            }
    response = await asyncio.to_thread(requests.post, url, headers=headers, json=payload)
    if response.status_code in [200, 201, 204]:
        tokens_value.JWT_Token = response.json()["access_token"]
        tokens_value.Refresh_Token = response.json()["refresh_token"]
        print("✅ Авторизация прошла успешно") 
        print(f"Токены:\n JWT: {tokens_value.JWT_Token},\n Refresh: {tokens_value.Refresh_Token}")
        return True
    else:
        print(f"❌ Ошибка авторизации: {response.status_code} - {response.text}") 
        return False

async def logout():
    url = "https://apib.ruscord.net/auth/logout"
    headers = {
        "accept": "application/json, text/plain, */*",
        "authorization": f"Bearer {tokens_value.JWT_Token}",
        "origin": "https://ruscord.net",
        "referer": "https://ruscord.net/",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36",
    }
    response = await asyncio.to_thread(requests.post, url, headers=headers)
    if response.status_code in [200, 201, 204]:
        print("✅ Выход из аккаунта прошёл успешно") 
        print("Токены очищены")
        tokens_value.JWT_Token = None
        tokens_value.Refresh_Token = None
        tokens_value.Websocket_Token = None
        print(f"Токены:\n JWT: {tokens_value.JWT_Token},\n Refresh: {tokens_value.Refresh_Token},\n Websocket: {tokens_value.Websocket_Token}")
        return True
    else:
        print(f"❌ Ошибка выхода из аккаунта: {response.status_code} - {response.text}") 
        return False