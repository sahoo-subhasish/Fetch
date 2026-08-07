from caspian_sdk import CommClient
from db.freelancers import get_freelancer
from db.freelancers import create_freelancer
from db.hirers import get_hirer
from db.hirers import create_hirer
from agent.agent_runner import agent, role_model

client = CommClient()                        

tg = client.connect_telegram(bot_token="8821662753:AAGzSZeM_DBPGPPBnJuo-8ciZZGvlUDzimU")

print("Telegram bot:", tg["address"])        

@client.on_message
def handle(message):
    tg_id = str(message.sender["address"])
    print(tg_id)
    freelancer = get_freelancer(tg_id)
    hirer = get_hirer(tg_id)

    if not freelancer and not hirer:
        role = role_model.invoke(f"Classify user role intent from message: '{message.text}'")
        print(f"Detected role for '{message.text}': {role.role}")

        if role.role == "freelancer":
            create_freelancer(tg_id, {"name": message.sender.get("name", "User")})
            message.reply("Hey 👋, Welcome to Fetch! You're registered as a Freelancer.\nLet's get your profile set up. What are your core skills?")
        elif role.role == "hirer":
            create_hirer(tg_id, {"name": message.sender.get("name", "User")})
            message.reply("Hey 👋, Welcome to Fetch! You're registered as a Hirer.\nWhat skills or scope are you looking to hire for?")
        else:
            message.reply("Hey there! I'm Fetch, an AI agent connecting job seekers & hirers worldwide.\n\nAre you looking to hire someone, or are you a freelancer/job seeker?")
    else: 
        user_prompt = f"user_id : {tg_id}, hirer_info : {hirer}, freelancer_info : {freelancer}, message : {message.text}"
        response = agent.invoke({"messages" : [{"role": "user", "content": user_prompt}]})
        res = response["messages"][-1].content
        reply_text = res[0]["text"] if isinstance(res, list) else res
        message.reply(str(reply_text))


client.listen()                              