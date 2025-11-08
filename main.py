from cpf import CPF

def main():
    cpf = input('Digite seu CPF: ')
    cpf = CPF(cpf)
    print(cpf)
    print(cpf.formated_string)

if __name__ == '__main__':
    main()
