try:#o try e usado para tentar executar um bloco de codigo que pode gerar erro
    idade = int(input("Por favor, digite a idade do aluno:")) #aqui o int e para converter o valor digitado em numero inteiro
    idade_amigo = input("Por favor, digite a idade do amigo") #aqui o input e para receber o valor digitado pelo usuario
    idade_total = idade + idade_amigo #aqui e feita a soma das idades

except ValueError: #esse except e para caso o usuario digite algo que nao seja numero
    print("por favor entre com um valor inteiro para a idade") #mensagem de erro personalizada
except TypeError: #esse except e para caso o usuario digite algo que nao seja numero
    print("por favor entre com um valor inteiro para a idade do amigo") #mensagem de erro personalizada
else: #essa parte do codigo sera executada se nao der erro no try
    print("A idade do aluno é:", idade) #aqui o idade e colocado pois e uma variavel
    print("A idade do amigo é:", idade_amigo) #aqui o idade_amigo e colocado pois e uma variavel
    print("A soma das idades é:", idade_total) #aqui o idade_total e colocado pois e uma variavel   

finally: #essa parte do codigo sempre sera executada, independente se der erro ou nao
    print("Obrigado por usar o nosso programa") #mensagem que sempre sera exibida no final do programa


    