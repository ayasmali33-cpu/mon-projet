 #suite_de_fibonnacci

def F7(n):
  
  if n==0:
    return 0
  elif n==1:
     return 1
  else:
     return F7(n-1)+F7(n-2)
  
#activite_20

adresses_ip=[
             "192.168.0.1",
             "10.0.0.1",
             "172.16.0.1",
             "200.100.50.1",
             "169.254.0.1"
             ]
#premier_element
print(adresses_ip[0])
#dernier_element
print(adresses_ip[4])
#troisieme_element
print(adresses_ip[2])
#ajout_element
adresses_ip.append("172.31.0.1")
#supression_element
adresses_ip.remove("200.100.50.1")
print(adresses_ip)
#nombre_element_apres_supression
print(len(adresses_ip))
#verfication_presence_adresse
if "192.168.0.1" in adresses_ip:
     print("true")
else:
    print("false")
premier_octet=int("10.0.0.1".split(".")[0])
if 1<=premier_octet<=126:
     print("classe A")
elif 128<=premier_octet<=172:
     print("classe B")
elif 192<=premier_octet<=199:
     print("classe C")
elif 200<=premier_octet<=239:
     print("adresse IP publique")
adresses_ip.sort()
print(adresses_ip)
#est_ce_que_tout_adresse_est_de_classe_C_?

res=all(192<=int(ip.split(".")[0])<=192 for ip in adresses_ip)
print("Toutes les adresses sont en classe C ?", res)
#Nombre_d'adresses_publique
import ipaddress
s=0
for i in adresses_ip:
    ip = ipaddress.ip_address(i)   
    if not ip.is_private:          
        s += 1   
print("le nombre d'adresses publiques est :",s)