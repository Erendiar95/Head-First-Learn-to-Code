def saludo(emoticono, apellidos, nombre = 'Paco', mensaje = 'Molas mucho!'):
    print('Hola', nombre, apellidos + '.', mensaje, emoticono)

saludo('','')
saludo('','','Pepito')
saludo('','','Pedrito', 'tú no molas')
saludo(emoticono = ':0',mensaje = 'Perro Zanxe!', nombre = 'Pedro I', apellidos = 'El Prometedor')
saludo(';D', 'de los palotes')
saludo(apellidos = 'El Justiciero', emoticono = '8===D')
