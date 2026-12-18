import asyncio
import websockets
import json
import time
import messages
import tokens_value
import groups
import roles
import moderation
import commands

WS_URL = "wss://apis.ruscord.net/connection/websocket"              

async def listen_websocket():
    async with websockets.connect(WS_URL, ping_interval=25, ping_timeout=25) as websocket:
        print("Connected to RUSCORD API")

        auth = {
            "connect": {"data": {"token": tokens_value.Websocket_Token}, "name": "js"},
            "id": 1
        }

        await websocket.send(json.dumps(auth))
        print("Sent auth")

        sub = {
            "subscribe": {"channel": f"group:{groups.group_id}", "flag": 1},
            "id": 2
        }

        await websocket.send(json.dumps(sub))
        print(f"Sent sub on {groups.group_id}")

        while True:
            try:
                massage = await websocket.recv()

                if massage == "{}":
                    await websocket.send("{}")
                    continue

                data = json.loads(massage)

                if "push" in data:
                    pub =  data["push"].get("pub", {})

                    wrapper = pub.get("data", {})

                    event_type = wrapper.get("type")
                #ЛОГИКА ВЫДАЧИ/УДАЛЕНИЯ РОЛЕЙ
                    if event_type == "message_reaction_update":
                        event_wrapper = wrapper.get("data", {})

                        event_operation = event_wrapper.get("operation")
                        messages.message_id = event_wrapper.get("message_id")

                        if event_operation == "add" and messages.message_id == messages.target_message:
                            actor_id = event_wrapper.get("actor_id")

                            react = event_wrapper.get("emoji", {}).get("id")

                            if react in roles.role_react_dict:

                                role_id = roles.role_react_dict[react]

                                await asyncio.to_thread(
                                    roles.assign_role,
                                    actor_id,
                                    role_id
                                )

                            else:
                                print(f"❌ Неизвестная реакция: {react}")

                        elif event_operation == "remove" and messages.message_id == messages.target_message:
                            actor_id = event_wrapper.get("actor_id")

                            react = event_wrapper.get("emoji", {}).get("id")

                            if react in roles.role_react_dict:

                                role_id = roles.role_react_dict[react]
                                await asyncio.to_thread(
                                    roles.unassign_role,
                                    actor_id,
                                    role_id
                                )

                            else:
                                print(f"❌ Неизвестная реакция: {react}")
                #МОДЕРАЦИЯ
                    elif event_type == "new_message":
                        message_wrapper = wrapper.get("data", {})

                        messages.message_content = message_wrapper.get("content")

                        messages.create_time = message_wrapper.get("created_at")

                        messages.message_id = message_wrapper.get("message_id")

                        groups.channel_id = message_wrapper.get("channelID")

                        if messages.message_content in commands.commandList:
                            for key in commands.commandsDict:
                                if messages.message_content != key:
                                    continue
                                else:
                                    commands.commandsDict[key]()      
                                    print(f'команда {key} выполнена.')
                        
                        else:
                            bot_moderated = moderation.moderation_check()

                            if bot_moderated == True:
                                await asyncio.to_thread(
                                    moderation.moderation_resp
                                )
                            else:
                                print(f"✅ Сообщение {messages.message_id} прошло модерацию: {messages.message_content}")

            except websockets.exceptions.ConnectionClosed as e:
                print(f"[-] Соединение разорвано. Код: {e.code}, Причина: {e.reason}")
                print("[-] Переподключение...")
                break

            except Exception as e:
                print(f"[-] Ошибка в цикле: {e}")