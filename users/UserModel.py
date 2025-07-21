class UserModel:
    def __init__(self):
        self._group = None
        self._leverage = None
        self._first_name = None
        self._last_name = None
        self._email = None
        self._phone = None
        self._balance = None
        self._country = None

    # Setters
    def set_group(self, group):
        self._group = group

    def set_leverage(self, leverage):
        self._leverage = leverage

    def set_first_name(self, first_name):
        self._first_name = first_name

    def set_last_name(self, last_name):
        self._last_name = last_name

    def set_email(self, email):
        self._email = email

    def set_phone(self, phone):
        self._phone = phone

    def set_balance(self, balance):
        self._balance = balance

    def set_country(self, country):
        self._country = country

    # Getters
    def get_group(self):
        return self._group
    
    def get_country(self):
        return self._country

    def get_leverage(self):
        return self._leverage

    def get_first_name(self):
        return self._first_name

    def get_last_name(self):
        return self._last_name

    def get_email(self):
        return self._email

    def get_phone(self):
        return self._phone

    def get_balance(self):
        return self._balance

    def __repr__(self):
        return (f"UserModel(group={self._group}, leverage={self._leverage}, "
                f"first_name={self._first_name}, last_name={self._last_name}, "
                f"email={self._email}, phone={self._phone}, balance={self._balance})")
