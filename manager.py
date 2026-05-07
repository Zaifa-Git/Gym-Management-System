import json
import os
from datetime import date
from typing import List, Optional

from .member import Member

DATA_FILE = os.path.join(os.path.dirname(__file__), "gym_members.json")


class GymManager:
    def __init__(self, data_file: Optional[str] = None):
        self.data_file = data_file or DATA_FILE
        self.members: List[Member] = []
        self.load_members()

    def load_members(self) -> None:
        if not os.path.exists(self.data_file):
            self.members = []
            return

        with open(self.data_file, "r", encoding="utf-8") as handle:
            raw = json.load(handle)
            self.members = [Member.from_dict(item) for item in raw]

    def save_members(self) -> None:
        with open(self.data_file, "w", encoding="utf-8") as handle:
            json.dump([member.to_dict() for member in self.members], handle, indent=2)

    def get_next_id(self) -> int:
        if not self.members:
            return 1
        return max(member.member_id for member in self.members) + 1

    def add_member(self, name: str, age: int, membership_type: str) -> Member:
        new_member = Member(
            member_id=self.get_next_id(),
            name=name,
            age=age,
            membership_type=membership_type,
            join_date=date.today().isoformat(),
        )
        self.members.append(new_member)
        self.save_members()
        return new_member

    def remove_member(self, member_id: int) -> bool:
        before_count = len(self.members)
        self.members = [member for member in self.members if member.member_id != member_id]
        removed = len(self.members) < before_count
        if removed:
            self.save_members()
        return removed

    def update_member(self, member_id: int, name: Optional[str] = None, age: Optional[int] = None, membership_type: Optional[str] = None) -> bool:
        member = self.find_member(member_id)
        if not member:
            return False

        if name:
            member.name = name
        if age is not None:
            member.age = age
        if membership_type:
            member.membership_type = membership_type

        self.save_members()
        return True

    def find_member(self, member_id: int) -> Optional[Member]:
        return next((member for member in self.members if member.member_id == member_id), None)

    def list_members(self) -> List[Member]:
        return list(self.members)

    def membership_summary(self) -> dict:
        summary = {}
        for member in self.members:
            summary[member.membership_type] = summary.get(member.membership_type, 0) + 1
        return summary
