def greet(longName: str, nickname: str):
    return {
        "longName": longName,
        "nickname": nickname,
        "greet": f"Hello {longName}! or should i say... {nickname}? 😉"
    }

def get_profile(user_info: dict):
    return {
        "status_code": 200,
        "content": user_info
        }