def dec_8bits(n):
  b = bin(int(n))[2:]
  while len(b) < 8:
    b = "0" + b
  return b

def bin_dec(b):
  return int(str(b), 2)

def ip_dec_bin(ip):
  octets = ip.split(".")
  if len(octets) != 4:
    return "Fout: 4 octetten vereist"
  return ".".join([dec_8bits(o) for o in octets])

def ip_bin_dec(ip_b):
  p = ip_b.replace(".", "")
  if len(p) != 32:
    return "Fout: 32 bits vereist"
  return ".".join([str(bin_dec(p[i:i+8])) for i in range(0, 32, 8)])

def cidr_masque(c):
  c = int(str(c).replace("/", ""))
  if c < 0 or c > 32:
    return "CIDR-fout", ""
  m_bin = ("1" * c) + ("0" * (32 - c))
  m_fmt = ".".join([m_bin[i:i+8] for i in range(0, 32, 8)])
  return ip_bin_dec(m_bin), m_fmt

def masque_cidr(m_dec):
  m_bin = ip_dec_bin(m_dec).replace(".", "")
  if "01" in m_bin or "Err" in m_bin:
    return "Ongeldig subnetmasker"
  return "/" + str(m_bin.count("1"))

def est_privee(o):
  if o[0] == 10:
    return True
  if o[0] == 172 and 16 <= o[1] <= 31:
    return True
  if o[0] == 192 and o[1] == 168:
    return True
  return False

def cidr_par_defaut(ip):
  premier_octet = int(ip.split(".")[0])
  if 1 <= premier_octet <= 126:
    return 8
  elif 128 <= premier_octet <= 191:
    return 16
  elif 192 <= premier_octet <= 223:
    return 24
  else:
    raise ValueError("Ongeldige klasse")

def analyser(ip_cidr):
  try:
    ip_cidr = ip_cidr.strip()
    if "/" in ip_cidr:
      ip, c = ip_cidr.split("/")
      c = int(c)
    else:
      ip = ip_cidr
      c = cidr_par_defaut(ip)
      print("Auto-CIDR:", "/" + str(c))
      
    m_dec, m_bin = cidr_masque(c)
    ip_o = [int(x) for x in ip.split(".")]
    m_o = [int(x) for x in m_dec.split(".")]
    
    res_o = [ip_o[i] & m_o[i] for i in range(4)]
    brd_o = [res_o[i] | (255 - m_o[i]) for i in range(4)]
    
    p_min = list(res_o)
    p_max = list(brd_o)
    if c < 31:
      p_min[3] += 1
      p_max[3] -= 1
      
    n_hotes = max(0, (2 ** (32 - c)) - 2)
    puiss = 32 - c
    type_ip = "PRIVÉ" if est_privee(ip_o) else "OPENBAAR"
    
    print("\n--- IP-ANALYSE ---")
    print("Type     :", type_ip)
    print("IP binair :", ip_dec_bin(ip))
    print("Subnetmask:", m_dec)
    print("Netwerk  :", ".".join([str(x) for x in res_o]))
    print("Broadcast:", ".".join([str(x) for x in brd_o]))
    print("Bereik   :", ".".join([str(x) for x in p_min]))
    print("    tot  :", ".".join([str(x) for x in p_max]))
    print("Hosts    : 2^" + str(puiss) + "-2 = " + str(n_hotes))
  except:
    print("Ongeldig formaat")

def fiche_classes():
  print("\n--- IP-KLASSEN ---")
  print("A: 1.0.0.0 - 126.255.255.255")
  print("   Privé: 10.0.0.0/8")
  print("   Hosts: 2^24-2 (16 777 214)")
  print("B: 128.0.0.0 - 191.255.255.255")
  print("   Privé: 172.16.0.0 - 172.31.255.255")
  print("   Hosts: 2^16-2 (65 534)")
  print("C: 192.0.0.0 - 223.255.255.255")
  print("   Privé: 192.168.0.0/16")
  print("   Hosts: 2^8-2 (254)")
  print("D: 224.0.0.0 - 239.255.255.255 (Multicast)")
  print("E: 240.0.0.0 - 255.255.255.255 (Experimenteel)")

def int_vers_ip(n):
  return ".".join([str((n >> (24 - 8 * i)) & 255) for i in range(4)])

def ip_vers_int(ip):
  o = [int(x) for x in ip.split(".")]
  return (o[0] << 24) + (o[1] << 16) + (o[2] << 8) + o[3]

def subnetting():
  try:
    ent = input("Netwerk/CIDR: ").strip()
    nb_sr = int(input("Aantal subnetten: "))
    
    if "/" in ent:
      ip, c = ent.split("/")
      c = int(c)
    else:
      ip = ent
      c = cidr_par_defaut(ip)
      print("Auto-CIDR      : /" + str(c))
    
    bits = 0
    while (2 ** bits) < nb_sr:
      bits += 1
      
    new_c = c + bits
    if new_c > 30:
      print("Fout: te veel subnetten")
      return
      
    m_dec, _ = cidr_masque(new_c)
    taille_bloc = 2 ** (32 - new_c)
    hotes = taille_bloc - 2
    
    m_init, _ = cidr_masque(c)
    base_int = ip_vers_int(ip) & ip_vers_int(m_init)
    
    print("\n--- SUBNETTEN ---")
    print("Geleende bits:", bits, "(2^" + str(bits) + "=" + str(2**bits) + " Subnet)")
    print("Nieuwe CIDR    : /" + str(new_c))
    print("Nieuw masker   :", m_dec)
    print("Hosts / subnet : 2^" + str(32 - new_c) + "-2 = " + str(hotes))
    
    for i in range(2 ** bits):
      if i > 0 and i % 3 == 0:
        input("[OK om door te gaan...]")
      res_i = base_int + (i * taille_bloc)
      brd_i = res_i + taille_bloc - 1
      print("\nSubnet" + str(i + 1) + ": " + int_vers_ip(res_i) + "/" + str(new_c))
      print("Bereik: " + int_vers_ip(res_i + 1) + " -> " + int_vers_ip(brd_i - 1))
      print("Broadcast: " + int_vers_ip(brd_i))
  except:
    print("Invoerfout")

def menu():
  while True:
    print("\n=== NumBit ===")
    print("1. Getal / IP / Masker")
    print("2. CIDR <-> Masker")
    print("3. IP/CIDR analyseren")
    print("4. IP-klassen A-E")
    print("5. Subnetcalculator")
    print("0. Afsluiten")
    
    ch = input("Keuze: ")
    
    if ch == "1":
      val = input("Getal / IP / Masker: ")
      propre = val.replace(".", "")
      est_bin = set(propre) <= {"0", "1"}
      
      if "." in val or (est_bin and len(propre) == 32):
        if est_bin and len(propre) == 32:
          print("Dec:", ip_bin_dec(val))
        else:
          print("Bin:", ip_dec_bin(val))
      else:
        if est_bin and len(val) > 3:
          print("Dec:", bin_dec(val))
        else:
          print("Bin:", bin(int(val))[2:])
          print("8-bit:", dec_8bits(val))
          
    elif ch == "2":
      val = input("CIDR / Subnetmask: ")
      if "." in val:
        print("CIDR :", masque_cidr(val))
      else:
        md, mb = cidr_masque(val)
        print("Dec:", md)
        print("Bin:", mb)
        
    elif ch == "3":
      ent = input("IP/CIDR: ")
      analyser(ent)
      
    elif ch == "4":
      fiche_classes()
      
    elif ch == "5":
      subnetting()
      
    elif ch == "0":
      break
    else:
      continue
      
    input("\n[Druk op OK] ")

menu()
