from typing import Literal
from collections import defaultdict

from app.schemas.user import PrivateBio, PublicBio

class UserAccounts:
    def __init__(self):
        self.account_by_id = defaultdict(PrivateBio)

    @property
    def id_by_username(self):
        users = {}
        for user_id, bio in self.account_by_id.items():
            users[bio.username] = user_id

        return users

    def get_user_data(self, key: Literal["nickname", "email"]):
        data = self.account_by_id.values()
        data = list(data)
        to_repr = [getattr(name, key, "-") for name in data]

        return to_repr

    def get_public_bio(self, username: str | None=None):
        if not username:
            data = self.account_by_id.values()
            data = list(data)
            biodatas = [PublicBio(private.nickname, private.bio).get_dict for private in data]

            return biodatas

        ids = self.id_by_username
        user_id = ids[username]

        biodata = self.account_by_id[user_id]
        public_bio = PublicBio(
            nickname=biodata.nickname,
            bio=biodata.bio
        )

        return public_bio.get_dict

    def get_private_bio(self, username: str):
        ids = self.id_by_username
        if username not in ids.keys():
            return None

        return self.account_by_id[ids[username]] 
    
    def add_account(self, biodata: PrivateBio):
        self.account_by_id[biodata.account_id] = biodata

    def delete_account(self, username: str):
        ids = self.id_by_username
        del self.account_by_id[ids[username]]

user_accounts = UserAccounts()