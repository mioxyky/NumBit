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
    return "Errore: sono richiesti 4 ottetti"
  return ".".join([dec_8bits(o) for o in octets])

def ip_bin_dec(ip_b):
  p = ip_b.replace(".", "")
  if len(p) != 32:
    return "Errore: sono richiesti 32 bit"
  return ".".join([str(bin_dec(p[i:i+8])) for i in range(0, 32, 8)])

def cidr_masque(c):
  c = int(str(c).replace("/", ""))
  if c < 0 or c > 32:
    return "Errore CIDR", ""
  m_bin = ("1" * c) + ("0" * (32 - c))
  m_fmt = ".".join([m_bin[i:i+8] for i in range(0, 32, 8)])
  return ip_bin_dec(m_bin), m_fmt

def masque_cidr(m_dec):
  m_bin = ip_dec_bin(m_dec).replace(".", "")
  if "01" in m_bin or "Err" in m_bin:
    return "Maschera di sottorete non valida"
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
    raise ValueError("Classe non valida")

def analyser(ip_cidr):
  try:
    ip_cidr = ip_cidr.strip()
    if "/" in ip_cidr:
      ip, c = ip_cidr.split("/")
      c = int(c)
    else:
      ip = ip_cidr
      c = cidr_par_defaut(ip)
      print("CIDR auto:", "/" + str(c))
      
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
    type_ip = "PRIVATA" if est_privee(ip_o) else "PUBBLICA"
    
    print("\n--- ANALISI IP ---")
    print("Tipo     :", type_ip)
    print("IP binario:", ip_dec_bin(ip))
    print("Maschera :", m_dec)
    print("Rete     :", ".".join([str(x) for x in res_o]))
    print("Broadcast:", ".".join([str(x) for x in brd_o]))
    print("Intervallo:", ".".join([str(x) for x in p_min]))
    print("    a    :", ".".join([str(x) for x in p_max]))
    print("Host     : 2^" + str(puiss) + "-2 = " + str(n_hotes))
  except:
    print("Formato non valido")

def fiche_classes():
  print("\n--- CLASSI IP ---")
  print("A: 1.0.0.0 - 126.255.255.255")
  print("   Privata: 10.0.0.0/8")
  print("   Host: 2^24-2 (16 777 214)")
  print("B: 128.0.0.0 - 191.255.255.255")
  print("   Privata: 172.16.0.0 - 172.31.255.255")
  print("   Host: 2^16-2 (65 534)")
  print("C: 192.0.0.0 - 223.255.255.255")
  print("   Privata: 192.168.0.0/16")
  print("   Host: 2^8-2 (254)")
  print("D: 224.0.0.0 - 239.255.255.255 (Multicast)")
  print("E: 240.0.0.0 - 255.255.255.255 (Sperimentale)")

def int_vers_ip(n):
  return ".".join([str((n >> (24 - 8 * i)) & 255) for i in range(4)])

def ip_vers_int(ip):
  o = [int(x) for x in ip.split(".")]
  return (o[0] << 24) + (o[1] << 16) + (o[2] << 8) + o[3]

def subnetting():
  try:
    ent = input("Rete/CIDR: ").strip()
    nb_sr = int(input("Numero di sottoreti: "))
    
    if "/" in ent:
      ip, c = ent.split("/")
      c = int(c)
    else:
      ip = ent
      c = cidr_par_defaut(ip)
      print("CIDR auto       : /" + str(c))
    
    bits = 0
    while (2 ** bits) < nb_sr:
      bits += 1
      
    new_c = c + bits
    if new_c > 30:
      print("Errore: troppe sottoreti")
      return
      
    m_dec, _ = cidr_masque(new_c)
    taille_bloc = 2 ** (32 - new_c)
    hotes = taille_bloc - 2
    
    m_init, _ = cidr_masque(c)
    base_int = ip_vers_int(ip) & ip_vers_int(m_init)
    
    print("\n--- SUBNETTING ---")
    print("Bit presi in prestito:", bits, "(2^" + str(bits) + "=" + str(2**bits) + " Sottorete)")
    print("Nuovo CIDR      : /" + str(new_c))
    print("Nuova maschera  :", m_dec)
    print("Host / sottorete: 2^" + str(32 - new_c) + "-2 = " + str(hotes))
    
    for i in range(2 ** bits):
      if i > 0 and i % 3 == 0:
        input("[OK per continuare...]")
      res_i = base_int + (i * taille_bloc)
      brd_i = res_i + taille_bloc - 1
      print("\nSottorete" + str(i + 1) + ": " + int_vers_ip(res_i) + "/" + str(new_c))
      print("Intervallo: " + int_vers_ip(res_i + 1) + " -> " + int_vers_ip(brd_i - 1))
      print("Broadcast: " + int_vers_ip(brd_i))
  except:
    print("Errore di inserimento")

def menu():
  while True:
    print("\n=== NumBit ===")
    print("1. Num. / IP / Masch.")
    print("2. CIDR <-> Maschera")
    print("3. Analizza IP/CIDR")
    print("4. Classi IP A-E")
    print("5. Calcolo sottoreti")
    print("0. Esci")
    
    ch = input("Scelta: ")
    
    if ch == "1":
      val = input("Num. / IP / Maschera: ")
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
          print("8 bit:", dec_8bits(val))
          
    elif ch == "2":
      val = input("CIDR / Maschera : ")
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
      
    input("\n[Premi OK] ")

menu()
