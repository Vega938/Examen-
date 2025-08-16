#Alan Humberto Vega Millan 250169

    #Se realizarán votaciones en un grupo de 15 alumnos Hugo, Paco y Luis son candidatos para: Jefe de grupo, 
    #tesorero, el tercer lugar se le darán las gracias por participar. 
    #Todos los alumnos deben de votar por algún candidato 
    #Al final debe mostrar los ganadores su puesto, cuantos votos y porcentajes 



votos_hugo = 0
votos_luis = 0 
votos_paco = 0 
votosvalidos=0

print ("_______________________________________________________________________________________________________________________________________")

for i in range (15): 
     

    voto = input(f"Ingrese el voto {i+1} (Paco, Luis, Hugo)\n").strip ().capitalize()
    

    if voto == "Hugo":
        votos_hugo += 1
        votosvalidos+=1
    elif voto == "Paco":
        votos_paco += 1
        votosvalidos+=1
    elif voto == "Luis":
        votos_luis +=1
        votosvalidos+=1
    else:
        print("Voto invalidado")

    

porcenhugo= (votos_hugo / votosvalidos) * 100
porcenluis=(votos_paco / votosvalidos) * 100
porcenpaco =(votos_luis / votosvalidos) * 100





print("_______________________________________________________________________________________________________________________________________________")
print("Los resultados son:")
print (f"Hugo tiene {votos_hugo}, su porcentaje es {porcenhugo} ")
print(f"Paco tiene {votos_paco}, su porcentaje es {porcenpaco}")
print(f"Luis tiene {votos_luis}, su porcentaje es {porcenluis} ")
print("_______________________________________________________________________________________________________________________________________________")


#Escenario 1 hugojefe
if votos_hugo >= votos_paco and votos_hugo >= votos_luis:
    jefe, jefe_votos = "Hugo", votos_hugo
    if votos_paco >= votos_luis:
        tesorero, tesorero_votos, fuera = "Paco", votos_paco, "Luis"
    else:
        tesorero, tesorero_votos, fuera = "Luis", votos_luis, "Paco"

#Escenario 2 pacojefe
elif votos_paco >= votos_hugo and votos_paco >= votos_luis:
    jefe, jefe_votos = "Paco", votos_paco
    if votos_hugo >= votos_luis:
        tesorero, tesorero_votos, fuera = "Hugo", votos_hugo, "Luis"
    else:
        tesorero, tesorero_votos, fuera = "Luis", votos_luis, "Hugo"

#Escenario 3 luisjefe
else:
    jefe, jefe_votos = "Luis", votos_luis
    if votos_hugo >= votos_paco:
        tesorero, tesorero_votos, fuera = "Hugo", votos_hugo, "Paco"
    else:
        tesorero, tesorero_votos, fuera = "Paco", votos_paco, "Hugo"

print("_______________________________________________________________________________________________________________________________________________")
print("\nPuestos:")
print(f"Jefe de grupo: {jefe} con {jefe_votos} votos")
print(f"Tesorero: {tesorero} con {tesorero_votos} votos")
print(f"{fuera}: Gracias por participar")
print("_______________________________________________________________________________________________________________________________________________")
