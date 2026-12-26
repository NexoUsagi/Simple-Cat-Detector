from app.dependencies.database import user_accounts

def get_public_biodatas():
    return user_accounts.get_public_bio()