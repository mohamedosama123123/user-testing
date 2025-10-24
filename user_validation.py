import re
from datetime import datetime

class UserValidation:

    @staticmethod
    def validate_email(email: str) -> bool:
        if email is None or email == "":
            return False

        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[A-Za-z]{2,}$"
        return re.match(pattern, email) is not None

    @staticmethod
    def validate_username(username: str) -> bool:
        if username is None or username == "":
            return False

        pattern = r"^[A-Za-z0-9_]{3,20}$"
        return re.match(pattern, username) is not None

    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        if phone is None or phone == "":
            return False
        if not phone.isdigit():
            return False

        pattern_local = r"^(010|011|012|015)\d{8}$"  # 11 digits
        pattern_country = r"^20(10|11|12|15)\d{8}$"  # 12 digits

        return re.match(pattern_local, phone) or re.match(pattern_country, phone)

    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        if national_id is None or national_id == "":
            return False
        if not national_id.isdigit() or len(national_id) != 14:
            return False

        # Century: 2 or 3
        if national_id[0] not in ["2", "3"]:
            return False

        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])
        governorate = int(national_id[7:9])

        if month < 1 or month > 12:
            return False
        if day < 1 or day > 31:
            return False
        if governorate < 1 or governorate > 88:
            return False

        # Optional: validate real date
        try:
            datetime.strptime(f"{year:02d}-{month:02d}-{day:02d}", "%y-%m-%d")
        except ValueError:
            return False

        return True
