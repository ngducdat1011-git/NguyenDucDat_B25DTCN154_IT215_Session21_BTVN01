import bcrypt

def hash_password(password: str) -> str:
    password_bytes = password.encode("utf-8")
    hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())

    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    plain_password_bytes = plain_password.encode("utf-8")
    hashed_password_bytes = hashed_password.encode("utf-8")
    
    return bcrypt.checkpw(plain_password_bytes, hashed_password_bytes)

password = "Nguyenducdat@123"

hashed_password = hash_password(password)
print(hashed_password)

""" 
1. Không nên lưu trực tiếp mật khẩu vào database vì như thế khi database bị rò rỉ hacker có thể đọc trực tiếp mật khẩu của người dùng
2. do mỗi lần bcrypt.gensalt() tạo ra một Salt ngẫu nhiên khác nhau
3. 

"""