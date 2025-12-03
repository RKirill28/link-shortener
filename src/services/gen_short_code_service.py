import string


class GeneratorCodeService:
    BASE62_ALPHABET = string.digits + string.ascii_lowercase + string.ascii_uppercase

    @classmethod
    def generate_code(cls, link_id: int) -> str:
        res = []
        n = link_id
        while n > 0:
            n, b = n // 62, n % 62
            res.append(cls.BASE62_ALPHABET[b])
        return "".join(reversed(res))
