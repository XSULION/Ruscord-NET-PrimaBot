import requests
import tokens_value
import groups

actors_dict = {}

name_role_dict = {}

role_react_dict = {             
    #"emodji реакции": "id роли"
}                               

def get_roles():
    global name_role_dict                                                                                                    
    url = f"https://apib.ruscord.net/groups/{groups.group_id}/roles/list"                                                                      
    headers = {                                                                                                                         
        "accept": "application/json, text/plain, */*",                                                                                  
        "authorization": f"Bearer {tokens_value.JWT_Token}",                                                                                        
        "origin": "https://ruscord.net",                                                                                                
        "referer": "https://ruscord.net/",                                                                                              
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/154.0.0.0 Safari/537.36",
    }                                                                                                                                   

    response = requests.get(url, headers=headers, timeout=10)                                                                           
    response.raise_for_status()                                                                                                         
    dict_roles = response.json()                                                                                                        
    print(f"Список ролей: {dict_roles}")                                                                                                

    for role in dict_roles:                                                                                                             
        role_id = role.get("role_id")                                                                                                   
        role_name = role.get("name")                                                                                                    
        name_role_dict[f"{role_id}"] = role_name        



def assign_role(actor_id, role_id):                                                                               
    url = f"https://apib.ruscord.net/groups/{groups.group_id}/roles/assign"                                                                    
    headers = {                                                                                                                         
        "Authorization": f"Bearer {tokens_value.JWT_Token}",                                                                                        
        "Content-Type": "application/json"                                                                                              
    }                                                                                                                                   
    payload = {                                                                                                                         
        "uid": actor_id,                                                                                                                
        "role_id": int(role_id)                                                                                                         
    }                                                                                                                                   

    response = requests.post(url, headers=headers, json=payload)                                                                        
    if response.status_code in [200, 201, 204]:                                                                                         
        print(f"✅ Роль {role_id}выдана пользователю {actor_id}: {name_role_dict[role_id]}")                                            
    else:                                                                                                                               
        print(f"❌ Ошибка выдачи роли: {response.status_code} - {response.text}")                                                       



def unassign_role(actor_id, role_id):                                                                             
    url = f"https://apib.ruscord.net/groups/{groups.group_id}/roles/unassign"                                                                  
    headers = {                                                                                                                         
        "Authorization": f"Bearer {tokens_value.JWT_Token}",                                                                                        
        "Content-Type": "application/json"                                                                                              
    }                                                                                                                                   
    payload = {                                                                                                                         
        "uid": actor_id,                                                                                                                
        "role_id": int(role_id)                                                                                                         
    }                                                                                                                                   

    response = requests.post(url, headers=headers, json=payload)                                                                        
    if response.status_code in [200, 201, 204]:                                                                                         
        print(f"✅ Роль {role_id} удалена у пользователя {actor_id}: {name_role_dict[role_id]}")                                        
    else:                                                                                                                               
        print(f"❌ Ошибка удаления роли: {response.status_code} - {response.text}")                                                     