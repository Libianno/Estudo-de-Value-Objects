import pytest

from cpf import CPF, FormatError, InvalidCPFError

cpfs_with_points = [
    '189.353.558-44',
    '121.874.250-02',
    '471.666.991-24',
    '896.980.955-43',
    '339.684.769-56',
    '215.354.954-05',
    '769.804.269-31',
    '099.997.419-08',
    '075.167.535-05',
    '397.153.477-54',
]

cpfs_without_points = [
    '68642000945',
    '16211629311',
    '71876474769',
    '66081654125',
    '38996856363',
    '64938038021',
    '90740804995',
    '34888060819',
    '90038388103',
    '00919611060',
]

cpfs_invalid_digit = [
    '123.456.789-00',
    '111.222.333-44',
    '529.982.247-26',
    '987.654.321-99',
    '012.345.678-91',
    '153.509.460-12',
    '390.533.447-00',
    '745.823.190-45',
    '876.543.210-11',
    '222.333.444-10',
]

cpfs_invalid_format = [
    '123456789-00',
    '12.3456.789-0',
    '123.456.78-900',
    '123.4567.890-1',
    '12a.456.789-09',
    '123.456.789.09',
    '123_456_789_09',
    '123.456.789-0',
    '123.456.789-000',
    '000.000.000-00',
]

@pytest.mark.parametrize("cpf", cpfs_with_points + cpfs_without_points)
def test_cpf_creation_valid(cpf):
    """Testa se CPFs válidos (com e sem pontos) criam o objeto sem erro."""
    try:
        obj = CPF(cpf)
        assert isinstance(obj, CPF)
    except Exception as e:
        pytest.fail(f"CPF válido '{cpf}' gerou exceção: {e}")

@pytest.mark.parametrize("cpf", cpfs_invalid_digit)
def test_cpf_creation_invalid_digits(cpf):
    """Testa se CPFs com dígitos verificadores inválidos geram erro."""
    with pytest.raises(InvalidCPFError):
        CPF(cpf)

@pytest.mark.parametrize("cpf", cpfs_invalid_format)
def test_cpf_creation_invalid_format(cpf):
    """Testa se CPFs com formatação inválida geram erro."""
    with pytest.raises(FormatError):
        CPF(cpf)