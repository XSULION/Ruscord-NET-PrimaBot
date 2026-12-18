import moderation_dicts
import tokens_value
import requests
import groups
import messages

def moderation_check():                  
    message = messages.message_content
    if not message: 
        return False

    for ch in ".,!?:;—":                                                                        
        message.replace(ch, "")                                               
    message_words = message.lower().split()                                                             
    for word in message_words:                                                                  
        if word in moderation_dicts.spam_words or word in moderation_dicts.toxic_words or word in moderation_dicts.admin_impersonation_words:  
            print(f"[!] Обнаружено сообщение, нарушающее правила!\n {messages.message_content}")                
            return True                                                                         
                                                                                                
                                                                                                
def moderation_resp():
    url = f"https://apib.ruscord.net/groups/{groups.group_id}/channels/{groups.channel_id}/deleteMessage"     
    headers = {                                                                                 
        "Authorization": f"Bearer {tokens_value.JWT_Token}",                                                
        "Content-Type": "application/json"                                                      
    }                                                                                           
    payload = {                                                                                 
        "created_at": messages.create_time,                                                              
        "message_id": messages.message_id                                                                
    }                                                                                           
                                                                                                
                                                                                                
    response = requests.delete(url, headers=headers, json=payload)                              
    if response.status_code in [200, 201, 204]:                                                 
        print(f"✅ Сообщение {messages.message_id} удалено: {messages.message_content}")                          
    else:                                                                                       
        print(f"❌ Ошибка удаления сообщения: {response.status_code} - {response.text}")        
                                                                                                
                                                                                                