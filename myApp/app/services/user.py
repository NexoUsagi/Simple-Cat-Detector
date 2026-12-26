from app.schemas.user import LogIn, SignUp, PrivateBio
from app.core.security import verify_password, hash_password
from app.dependencies.database import user_accounts

def get_profile(credentials: LogIn):
    if credentials.username not in list(user_accounts.id_by_username.keys()):
        return None

    private_bio = user_accounts.get_private_bio(username=credentials.username)
    public_bio = user_accounts.get_public_bio(username=credentials.username)

    if verify_password(credentials.password, private_bio.hashed_pw):
        return public_bio

    return None

def add_user(credentials: SignUp):
    if credentials.username in list(user_accounts.id_by_username.keys()):
        return False
    
    hashed_pw = hash_password(credentials.password)
    biodata = PrivateBio(
        username=credentials.username,
        nickname=credentials.nickname,
        bio=credentials.bio,
        hashed_pw=hashed_pw,
        email=credentials.email
    )
    user_accounts.add_account(biodata)

    return True

def delete_user(credentials: LogIn):
    profile = get_profile(credentials)

    if profile:
        user_accounts.delete_account(credentials.username)

        return True

    return False

def greet(longName: str, nickname: str):
    return {
        "longName": longName,
        "nickname": nickname,
        "greet": f"Hello {longName}! or should i say... {nickname}? 😉"
    }