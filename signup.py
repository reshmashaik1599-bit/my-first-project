def signup(username, password):
    if not username:
        return "Username required"
    if len(password) < 6:
        return "Password must contain at least 6 characters"
    return "Signup successful"

print(signup("reshma", "abc123"))
