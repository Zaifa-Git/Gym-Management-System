from dataclasses import dataclass

@dataclass
class Member:
    member_id: int
    name: str
    age: int
    membership_type: str
    join_date: str

    def to_dict(self) -> dict:
        return {
            "member_id": self.member_id,
            "name": self.name,
            "age": self.age,
            "membership_type": self.membership_type,
            "join_date": self.join_date,
        }

    @staticmethod
    def from_dict(data: dict) -> "Member":
        return Member(
            member_id=data["member_id"],
            name=data["name"],
            age=data["age"],
            membership_type=data["membership_type"],
            join_date=data["join_date"],
        )
