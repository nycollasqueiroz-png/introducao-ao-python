nome = ""
idade = 0

nome = input("digite seu nome: ")
idade = int(input("dagite sua idade: "))

if idade >= 18:
    print ("seu nome é: ",nome," e você é maior de idade ")
elif idade < 10:
    print ("seu nome é: ",nome," e você é maior de criança ")
else:
       print ("seu nome é: ",nome," e você é adolescente  ")