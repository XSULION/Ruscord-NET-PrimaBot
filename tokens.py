import asyncio
import requests
import tokens_value

refresh_response = None

async def websocket_token():
    url = "https://apib.ruscord.net/auth/realtime-token"
    headers = {
        "accept": "application/json, text/plain, */*",                                                                                  
        "authorization": f"Bearer {tokens_value.JWT_Token}",                                                                                        
        "origin": "https://ruscord.net",                                                                                                
        "referer": "https://ruscord.net/",                                                                                              
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36",
    }

    response = await asyncio.to_thread(requests.get, url, headers=headers)
    if response.status_code in [200, 201, 204]:
        tokens_value.Websocket_Token = response.json()["token"]
        print("✅ Websocket токен получен")
        print(f"Токен:\n {tokens_value.Websocket_Token}")
        return True
    else:
        print(f"❌ Ошибка получения токена: {response.status_code} - {response.text}")
        return False

async def refresh_tokens():
    global refresh_response
    url = "https://apib.ruscord.net/auth/refresh"

    headers = {
        "accept": "application/json, text/plain, */*",                                                                                                      
        "origin": "https://ruscord.net",                                                                                                                    
        "referer": "https://ruscord.net/",                                                                                                                  
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 YaBrowser/26.11.0.0 Safari/537.36"
    }

    await asyncio.sleep(840)
    while True:
        payload = {                       
            "refresh_token": tokens_value.Refresh_Token
        }                                 

        response = await asyncio.to_thread(requests.post, url, headers=headers, json=payload)
    
        if response.status_code in [200, 201, 204]:
            tokens_value.JWT_Token = response.json()["access_token"]
            tokens_value.Refresh_Token = response.json()["refresh_token"]
            print("✅ Токены обновлены!")
            print(f"Токены:\n JWT: {tokens_value.JWT_Token},\n Refresh: {tokens_value.Refresh_Token}")
            refresh_response = True
        else:                                                                        
            print(f"❌ Ошибка обновления токенов: {response.status_code} - {response.text}")
            print(f"Токены:\n JWT: {tokens_value.JWT_Token},\n Refresh: {tokens_value.Refresh_Token}")
            await asyncio.sleep(30)
            continue
        await asyncio.sleep(840)