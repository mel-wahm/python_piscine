from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from enum import Enum
from typing import Any, Optional


class ContactType(str, Enum):
    RADIO = "RADIO"
    VISUAL = "VISUAL"
    PHYSICAL = "PHYSICAL"
    TELEPATHIC = "TELEPATHIC"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def validate_contact(self) -> 'AlienContact':
        if not self.contact_id.startswith('AC'):
            raise ValueError('The contact id should start with AC')

        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError('PHYSICAL contact reports must be verified')

        if (self.contact_type == ContactType.TELEPATHIC
                and self.witness_count < 3):
            raise ValueError('TELEPATHIC contact requires '
                             'at least 3 witnesses')

        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError('Strong signals (> 7.0) should include '
                             'received messages')

        return self


def main() -> None:
    valid_data: list[dict[str, Any]] = [
        {
            "contact_id": "AC_2024_001",
            "timestamp": "2024-01-20T00:00:00",
            "location": "Atacama Desert, Chile",
            "contact_type": "VISUAL",
            "signal_strength": 9.6,
            "duration_minutes": 99,
            "witness_count": 11,
            "message_received": "Greetings from Zeta Reticuli",
            "is_verified": False
        },
        {
            "contact_id": "AC_2024_002",
            "timestamp": "2024-08-20T00:00:00",
            "location": "Mauna Kea Observatory, Hawaii",
            "contact_type": "RADIO",
            "signal_strength": 5.6,
            "duration_minutes": 152,
            "witness_count": 6,
            "message_received": "You are not alone in the universe",
            "is_verified": False
        },
        {
            "contact_id": "AC_2024_003",
            "timestamp": "2024-11-15T00:00:00",
            "location": "Very Large Array, New Mexico",
            "contact_type": "TELEPATHIC",
            "signal_strength": 4.5,
            "duration_minutes": 19,
            "witness_count": 14,
            "message_received": 'Sleep with one eye open',
            "is_verified": False
        }
    ]

    invalid_data: list[dict[str, Any]] = [
        {
            "contact_id": "XX_2024_009",
            "timestamp": "2024-09-27T00:00:00",
            "location": "Mauna Kea Observatory, Hawaii",
            "contact_type": "VISUAL",
            "signal_strength": 2.1,
            "duration_minutes": 25,
            "witness_count": 13,
            "message_received": None,
            "is_verified": False
        },
        {
            "contact_id": "AC_2024_010",
            "timestamp": "2024-06-12T00:00:00",
            "location": "Area 51, Nevada",
            "contact_type": "PHYSICAL",
            "signal_strength": 4.3,
            "duration_minutes": 52,
            "witness_count": 11,
            "message_received": None,
            "is_verified": False
        },
        {
            "contact_id": "AC_2024_011",
            "timestamp": "2024-11-05T00:00:00",
            "location": "Roswell, New Mexico",
            "contact_type": "RADIO",
            "signal_strength": 9.0,
            "duration_minutes": 235,
            "witness_count": 13,
            "message_received": None,
            "is_verified": False
        }
    ]

    print('Alien Contact Log Validation',)
    print('=' * 40)

    print('Valid contact report:\n')

    for alien in valid_data:
        try:
            contact = AlienContact(**alien)
            print(f"ID: {contact.contact_id} \n"
                  f"      Type: {contact.contact_type} \n"
                  f"      Location: {contact.location} \n"
                  f'      Signal Strength: {contact.signal_strength}/10 \n'
                  f'      Duration: {contact.duration_minutes} minutes \n'
                  f'      Witnesses: {contact.witness_count} \n'
                  f'      Message: {contact.message_received}')
            print()
            print()
        except ValidationError as e:
            print(f"ID: {alien['contact_id']} - Invalid: {e}")

    print('=' * 40)
    print('Expected validation error:')
    print()

    for alien in invalid_data:
        try:
            contact = AlienContact(**alien)
        except ValidationError as e:
            for error in e.errors():
                print(error['msg'])


if __name__ == "__main__":
    main()
