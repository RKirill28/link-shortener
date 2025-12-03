from src.domain.generator_code_service import GeneratorCodeService


def test():
    test_id = 10000000000000000000
    code = GeneratorCodeService.generate_code(test_id)
    print(code)


if __name__ == "__main__":
    test()
