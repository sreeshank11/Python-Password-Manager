
import os
import json
import base64

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


class Storage:

    def __init__(self, master_password):
        self.file_name = "passwords.json"

        if os.path.exists(self.file_name):
            with open(self.file_name, "r") as file:
                data = json.load(file)
                self.salt = base64.b64decode(data["salt"])
        else:
            self.salt = os.urandom(16)

        self.key = self.generate_key(master_password)
        self.fernet = Fernet(self.key)

    def generate_key(self, password):
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=self.salt,
            iterations=600000
        )

        key = kdf.derive(password.encode())
        return base64.urlsafe_b64encode(key)

    def save(self, accounts):
        encrypted_data = self.fernet.encrypt(
            json.dumps(accounts).encode()
        )

        data = {
            "salt": base64.b64encode(self.salt).decode(),
            "data": encrypted_data.decode()
        }

        with open(self.file_name, "w") as file:
            json.dump(data, file)

    def load(self):
        if not os.path.exists(self.file_name):
            return []

        try:
            with open(self.file_name, "r") as file:
                data = json.load(file)

            encrypted_data = data["data"].encode()
            decrypted_data = self.fernet.decrypt(encrypted_data)

            return json.loads(decrypted_data.decode())

        except (InvalidToken, ValueError):
            raise ValueError(
                "Incorrect master password or corrupted data!"
            )
          
