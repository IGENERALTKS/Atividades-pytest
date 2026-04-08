from usuarios import ver_pessoas,ver_senhas,ver_cpf
import pytest

def main():
    test_nome()
    test_senha()
    test_cpf()

def test_nome ():
    try:
            resultado = ver_pessoas("Pedro")
            assert resultado == "usuário correto"
            print("✅ Pedro: passou")
    except AssertionError:
        print(f"❌ Pedro: esperava 'usuário correto', recebeu '{resultado}'")

    try:
            resultado2 = ver_pessoas("Marquin")
            assert resultado2 == "usuário correto"
            print("✅ Marquin: passou")
    except AssertionError:
        print(f"❌ Marquin: esperava 'usuário correto', recebeu '{resultado2}'")


def test_senha():
    try:
        resultado = ver_senhas(1111)
        assert resultado == "senha correta"
        print("✅ Senha 1111: passou")
    except AssertionError:
        print(f"❌ Senha 1111: esperava 'senha correta', recebeu '{resultado}'")

    try:
        resultado2 = ver_senhas(6556)
        assert resultado2 == "senha correta"
        print("✅ Senha 6556: passou")
    except AssertionError:
        print(f"❌ Senha 6556: esperava 'senha correta', recebeu '{resultado2}'")

def test_cpf():
    try:
        resultado = ver_cpf(1111)
        assert resultado == "cpf correto"
        print("✅ cpf 1111: passou")
    except AssertionError:
        print(f"❌ cpf 1111: esperava 'cpf correto', recebeu '{resultado}'")

    try:
        resultado2 = ver_cpf(6556)
        assert resultado2 == "cpf correto"
        print("✅ cpf 6556: passou")
    except AssertionError:
        print(f"❌ cpf 6556: esperava 'cpf correto', recebeu '{resultado2}'")


if __name__ == "__main__":
    main()

