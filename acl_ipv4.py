acl = int(input("Ingrese el número de la ACL IPv4: "))

if (1 <= acl <= 99) or (1300 <= acl <= 1999):
    print("La ACL es Estándar.")
elif (100 <= acl <= 199) or (2000 <= acl <= 2699):
    print("La ACL es Extendida.")
else:
    print("El número ingresado no corresponde a una ACL IPv4.")
