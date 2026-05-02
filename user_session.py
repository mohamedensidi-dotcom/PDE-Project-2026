class UserSession:
    def __init__(self):
        self.current_user = None

    def login(self, username):
        self.current_user = username

    def logout(self):
        self.current_user = None

    def get_user(self):
        return self.current_user