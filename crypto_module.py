import os
import hashlib
import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag


class CryptoManager:
    def __init__(self):
        self.nonce_size = 12 
        self.key_size = 32
    def _derive_key(self, password: str, salt: bytes) -> bytes:
        return hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    def encrypt_file(self, file_path: str, password: str, output_path: str = None) -> bool:
        try:
            if not os.path.exists(file_path):
                return False
            salt = secrets.token_bytes(16)
            nonce = secrets.token_bytes(self.nonce_size)
            key = self._derive_key(password, salt)
            with open(file_path, 'rb') as f:
                data = f.read()
            aesgcm = AESGCM(key)
            encrypted_data = aesgcm.encrypt(nonce, data, None)
            if output_path is None:
                output_path = file_path + '.encrypted'
            with open(output_path, 'wb') as f:
                f.write(salt + nonce + encrypted_data)
            return True
        except Exception as e:
            print(f"Erro na criptografia: {e}")
            return False
    def decrypt_file(self, file_path: str, password: str, output_path: str = None) -> bool:
        try:
            if not os.path.exists(file_path):
                return False
            with open(file_path, 'rb') as f:
                encrypted_file = f.read()          
            if len(encrypted_file) < 28:
                return False
            salt = encrypted_file[:16]
            nonce = encrypted_file[16:28]
            encrypted_data = encrypted_file[28:]
            key = self._derive_key(password, salt)
            aesgcm = AESGCM(key)
            decrypted_data = aesgcm.decrypt(nonce, encrypted_data, None)
            if output_path is None:
                if file_path.endswith('.encrypted'):
                    output_path = file_path[:-10]
                else:
                    output_path = file_path + '_decrypted'
            with open(output_path, 'wb') as f:
                f.write(decrypted_data)
            return True
        except InvalidTag:
            self._corrupt_file(file_path)
            return False
        except Exception as e:
            print(f"Erro na descriptografia: {e}")
            return False
    def _corrupt_file(self, file_path: str):
        try:
            original_size = os.path.getsize(file_path)
            corrupted_data = secrets.token_bytes(original_size)
            with open(file_path, 'wb') as f:
                f.write(corrupted_data)
            print(f"Arquivo {file_path} foi corrompido devido à senha incorreta!")
        except Exception as e:
            print(f"Erro ao corromper arquivo: {e}")
    def is_encrypted_file(self, file_path: str) -> bool:
        try:
            if not os.path.exists(file_path):
                return False
            return os.path.getsize(file_path) >= 28
        except:
            return False
    def get_output_path(self, file_path: str, mode: str) -> str:
        if mode == 'encrypt':
            return file_path + '.encrypted'
        else:
            if file_path.endswith('.encrypted'):
                return file_path[:-10]
            else:
                return file_path + '_decrypted'