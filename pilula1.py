def validarSenha(s):
    if len(s) < 8:
        return 'Senha curta e fora dos padrões. '
    temNumero = False
    temMaiuscula = False
    simbolos = '!@#$%'
    temSimbolo = False

    for c in s:
        if c  == ' ':
            return 'Senha com espaço e fora dos padrões.'
        if c >= '0' and c <= '9':
            temNumero = True
        if c >= 'A' and c <= 'Z':
            temMaiuscula = True
        if c in simbolos:
            temSimbolo = True
            
    if not temNumero:
        return 'Senha sem número e fora dos padrões.'

    if not temMaiuscula:
        return 'Senha sem letra maiúscula e fora dos padrões'

    if not temSimbolo:
        return 'Senha sem símbolo e fora dos padrões'
        
    return 'Senha válida'

#main (programa principal)
senha = input('Digite a senha: ')
r = validarSenha(senha)
print(r)


