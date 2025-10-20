if __name__ == '__main__':
      text="  Python pune accentul pe curățenia și simplitatea codului, iar sintaxa sa le permite dezvoltatorilor să exprime unele idei programatice într-o manieră mai clară și mai concisă decât în alte limbaje de programare ca C. În ceea ce privește paradigma de programare, Python poate servi ca limbaj pentru software de tipul object-oriented, dar permite și programarea imperativă, funcțională sau procedurală. "
      lungime=len(text)
      mijloc=lungime//2
      primaparte=text[:mijloc]
      adouaparte=text[mijloc:]
      primaparte=primaparte.upper()
      primaparte=primaparte.strip()
      adouaparte_inversata=adouaparte[::-1]
      adouaparte_inversata = adouaparte_inversata.strip()
      caractere=[',','.','?','!']
      sir_fara_caractere=adouaparte_inversata
      for caracter in caractere:
           sir_fara_caractere=sir_fara_caractere.replace(caracter,'')
      if sir_fara_caractere:
          sir_fara_caractere = sir_fara_caractere[0].upper() + sir_fara_caractere[1:]
      final=primaparte+ ' ' +sir_fara_caractere
      print(final)