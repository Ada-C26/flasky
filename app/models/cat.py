from ..db import db
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from typing import Optional

class Cat(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str]
    color: Mapped[str]
    pet_count: Mapped[Optional[int]]
    personality: Mapped[str]
    caretaker_id: Mapped[Optional[int]] = mapped_column(ForeignKey("caretaker.id"))
    caretaker: Mapped[Optional["Caretaker"]] = relationship(back_populates="cats")
    
    def to_dict(self):
        return dict(
            id=self.id, 
            name=self.name, 
            color=self.color,
            personality=self.personality,
            pet_count=self.pet_count if self.pet_couunt else 0,
            caretaker=self.caretaker.name if self.caretaker_id else None
        )


    @classmethod
    def from_dict(cls, cat_data):
        name = cat_data["name"]
        color = cat_data["color"]
        personality = cat_data["personality"]

        new_cat = cls(
            name=name, 
            color=color, 
            personality=personality,
            pet_count=cat_data.get("pet_count", None),
            caretaker_id=cat_data.get("caretaker_id", None)
        )

        return new_cat