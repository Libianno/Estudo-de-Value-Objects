import re
import logging

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')

class FormatError(Exception):
    def __init__(self, message = 'Invalid format'):
        self.message = message
        super().__init__(self.message)

class InvalidCPFError(Exception):
    def __init__(self, message = 'Invalid CPF'):
        self.message = message
        super().__init__(self.message)

class CPF:
    def __init__(self, cpf:str):
        self.cpf = self.validate_cpf(cpf)
    
    def __str__(self):
        return self.cpf

    @property
    def formated_string(self):
        return f'{self.cpf[:3]}.{self.cpf[3:6]}.{self.cpf[6:9]}-{self.cpf[9:]}'

    def validate_cpf(self, cpf:str):
        cpf_with_points = re.compile(r'^\d{3}\.\d{3}\.\d{3}\-\d{2}$')
        cpf_without_points = re.compile(r'^(\d{11})$')
        cpf_with_same_digit = re.compile(r'^(\d)\1{10}$')
        cpf_with_same_digit_formated = re.compile(r'^(\d)\1{2}\.\1{3}\.\1{3}-\1{2}$')


        if (not cpf_with_points.match(cpf) and 
            not cpf_without_points.match(cpf) or 
            cpf_with_same_digit.match(cpf) or 
            cpf_with_same_digit_formated.match(cpf)):
            raise FormatError()

        if cpf_with_points.match(cpf):
            cpf = re.sub(r'[^0-9]', '', cpf)
            self.verify_cpf(cpf)

        elif cpf_without_points.match(cpf):
            self.verify_cpf(cpf)
        
        return cpf

    def verify_cpf(self, cpf:str):
        weights = [11, 10, 9, 8, 7, 6, 5, 4, 3, 2]
        total = 0
        for index, digit in enumerate(cpf[:-2], 1):
            total += int(digit) * weights[index]
        rest = total % 11
        check_digit_1 = 11 - rest if rest >= 2 else 0
        logging.debug(f'Check digit 1: {check_digit_1}')

        total = 0
        for index, digit in enumerate(cpf[:-1]):
            total += int(digit) * weights[index]
        rest = total % 11
        check_digit_2 = 11 - rest if rest >= 2 else 0
        logging.debug(f'Check digit 2: {check_digit_2}')

        if not (check_digit_1 == int(cpf[-2]) and check_digit_2 == int(cpf[-1])):
            raise InvalidCPFError()

