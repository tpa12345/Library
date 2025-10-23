class User:
    def __init__(self, ID_user: str, Name:str, Profession: str, Tel: int):
        self.ID_user = ID_user
        self.Name = Name
        self.Profession = Profession
        self.Tel = Tel

    def __str__(self) -> str:
        return f"ID - {self.ID_user}, Имя - {self.Name} {self.Profession}, Номер Телефона - {self.Tel}"

