from ursina import *
from ursina import held_keys
import time
from ursina.prefabs.platformer_controller_2d import PlatformerController2d
app=Ursina()

derechoParado=load_texture('jugador_derecha.png')
derechoCamina = load_texture('jugador_derecha_camina.png')
izquierdaParado = load_texture('jugador_izquierda.png')
izquierdaCamina = load_texture('jugador_izquierda_camina.png')

speed=1
tiempoAnimacion = 0
mirandoDerecha = True


botonborrar=None
mapa=None
botoncasa=None
botonborrar=None
botonmapa=None
pantallaMuerto=None
abre2=None
puerta=None
total=None
botonCasa=None
pausa=None
pausaN=None
pantallaPausa=None
botonPlay=None
botonReinicio=None
Zoom=False
muerto=False
mapaRec=False
combinacion=None
botonborrar=None
botonmapa=None
juego=1    
monedasAcum=0
monedasAcum1=0
boton=None
actualizar=None
controlador=None

musica = Audio("Laberinto")
musica.loop = True
musica.volume = 0.8
musica.play()
def Niveles():
    def volver():
        global fondoInicio,botonPlay,botonHistoria, actualizar
        nonlocal fondoN,botonNivel1
        fondoN.enabled=False
        if botonPlay:
            botonPlay.enabled = True
        botonHistoria.enabled = True
        fondoInicio.enabled = True
        botonNivel1.enabled=False
        Volver.enabled=False
        if actualizar:
            destroy(actualizar)
        camera.parent=scene
        camera.x=0
        camera.y=0
        botonPlay.parent=camera.ui
        botonPlay.enabled = True
        botonPlay.position = (0, -0.083, -2)

        print("PLAY:", botonPlay.enabled)
        print("POS:", botonPlay.position)
        print("PARENT:", botonPlay.parent)
        

    Volver=Button(
        text="volver",
        model="circle",
        scale=.1,
        x=-.7,
        y=.4,
        z=-1
    )

    Volver.on_click=volver
    def nivel1():
        global puerta, mapa,actualizar
        class Controlador(Entity):
            def __init__(self):
                super().__init__()
                self.mirandoDerecha=True

            def update(self):
                global juego,monedasAcum, mapaRec, combinacion, muerto, Zoom, total, boton, pantallaMuerto, botoncasa,botonborrar,botonmapa,tiempoAnimacion,mapa, botonborrar


                if juego == 1:

                    moviendo = False

                    if held_keys['a']:
                        jugador.x -= speed * time.dt
                        self.mirandoDerecha = False
                        moviendo = True
                        print("a")

                    if held_keys['d']:
                        jugador.x += speed * time.dt
                        self.mirandoDerecha = True
                        moviendo = True
                        print("d")

                    if moviendo:
                        tiempoAnimacion += time.dt

                        if int(tiempoAnimacion * 6) % 2 == 0:
                            print("mirD ",self.mirandoDerecha)
                            if self.mirandoDerecha:
                                jugador.texture = derechoParado
                            else:
                                jugador.texture = izquierdaParado
                        else:
                            if self.mirandoDerecha:
                                print(derechoCamina)
                                jugador.texture = derechoCamina
                            else:
                                print(izquierdaCamina)
                                jugador.texture = izquierdaCamina

                    else:
                        if self.mirandoDerecha:
                            jugador.texture = derechoParado
                        else:
                            jugador.texture = izquierdaParado


                    if (jugador.x > trampa.x - trampa.scale_x/2 and jugador.x < trampa.x + trampa.scale_x/2) and jugador.y < trampa.y + trampa.scale_y/2:
                        jugador.color = color.red
                        jugador.walk_speed = 0
                        jugador.gravity = 0
                        jugador.enabled = False

                        muerto = True
                        juego = 0
                    if (jugador.x > trampa2.x - trampa2.scale_x/2 and jugador.x < trampa2.x + trampa2.scale_x/2) and jugador.y < trampa2.y + trampa2.scale_y/2:
                        jugador.color = color.red
                        jugador.enabled=False
                        juego = 0
                        muerto=True
                    if (jugador.x > trampa3.x - trampa3.scale_x/2 and jugador.x < trampa3.x + trampa3.scale_x/2) and jugador.y < trampa3.y + trampa3.scale_y/2:
                        jugador.color = color.red
                        jugador.enabled=False
                        juego = 0
                        muerto=True
                    if (jugador.x > trampa4.x - trampa4.scale_x/2 and jugador.x < trampa4.x + trampa4.scale_x/2) and jugador.y < trampa4.y + trampa4.scale_y/2:
                        jugador.color = color.red
                        jugador.enabled=False
                        juego = 0
                        muerto=True
                    
                    if (jugador.x > trampa5.x - trampa5.scale_x/2 and jugador.x < trampa5.x + trampa5.scale_x/2) and jugador.y < trampa5.y + trampa5.scale_y/2:
                        jugador.color = color.red
                        jugador.enabled=False
                        juego = 0
                        muerto=True
                    
                    if jugador.y<=-3:
                        jugador.walk_speed=0
                        juego=0
                        muerto=True
                    
                    else:
                        jugador.color = color.white
                        jugador.walk_speed=5

                    if muerto:
                        pantallaMuerto=Entity(model="quad", scale=(9,7),x=camera.x,y=0, texture="11 sin título_20260623203948",z=-1)
                        jugador.ignore_input=True
                        boton = Button(
                            model="circle",
                            color=color.rgba(255,255,255,0),
                            scale=.18,
                            x=.12,
                            y=-.01,
                            z=-2
                        )
                        boton.on_click=reinicio

                        botoncasa = Button(
                            model="circle",
                            color=color.rgba(255,255,255,0),
                            scale=.18,
                            x=-.1,
                            y=-.01,
                            z=-2
                        )
                        botoncasa.on_click=casa
                        return
                        
                
                if moneda1 and jugador.intersects(moneda1).hit:
                    moneda1.agarrada=True
                    moneda1.enabled=False     
                    moneda1.collider=None
                    monedasAcum+=1
                    print(monedasAcum, total)
                    total.text=f"{monedasAcum}"
                    moneda1.enabled=False                
                if moneda2 and jugador.intersects(moneda2).hit:
                    moneda3.agarrada=True
                    moneda2.enabled=False     
                    moneda2.collider=None
                    monedasAcum+=1
                    print(monedasAcum, total)
                    total.text=f"{monedasAcum}"
                               

                if moneda3 and jugador.intersects(moneda3).hit:
                    moneda3.agarrada=True
                    moneda3.enabled=False  
                    moneda3.collider=None   
                    monedasAcum+=1
                    print(monedasAcum, total)
                    total.text=f"{monedasAcum}"           
                
                if not Zoom:
                    camera.x=jugador.x
                    monedas.x=camera.x+7
                    if not mapaRec and mapa and jugador.intersects(mapa).hit:
                            global botonmapa,botonborrar
                            def botonMapa():
                                global combinacion,botonborrar
                                pausa.enabled=False
                                combinacion=Entity(
                                                    model="quad",
                                                    scale=(.315,.315),
                                                    x=0,
                                                    y=0,
                                                    z=0,
                                                    texture="mapa",
                                                    color=color.white,
                                                    parent=camera.ui
                                                )
                                jugador.ignore_input=True
                            
                                def botonBorrar():
                                    jugador.ignore_input=False
                                    jugador.gravity=1
                                    botonmapa.enabled=True
                                    botonborrar.enabled=False
                                    destroy(combinacion)
                                    destroy(botonborrar)

                                botonborrar=Button(
                                                parent=camera.ui,
                                                text="x",
                                                scale=(.05,.03),
                                                y=0.145,
                                                x=0.135,
                                                z=-1,
                                                color=color.red
                                            )
                                

                                jugador.walk_speed=0
                                jugador.gravity=0
                                jugador.ignore_input=True
                                botonborrar.on_click=botonBorrar
                                botonmapa.enabled=False

                            botonmapa=Button(
                                        color=color.white,
                                        texture="mapa",
                                        scale=.1,
                                        position=(0, -0.4)

                                    )

                            botonmapa.on_click=botonMapa
                            mapa.enabled=False
                            mapaRec=True


                


    

        def reinicio():
            global juego, monedasAcum, muerto, pantallaPausa,pausa,botonPlay,botonReinicio,total, boton, pantallaMuerto, mapa, mapaRec
            if mapaRec:
                mapaRec=False
                mapa.enabled=True
            if botonmapa:
                botonmapa.enabled=False
            if botonborrar:
                botonborrar.enabled=False
            if botonmapa:
                botonmapa.enabled=False
            if pantallaMuerto:
                pantallaMuerto.enabled=False
            if boton:
                boton.enabled=False
            if moneda1:
                moneda1.enabled=True
                moneda1.collider="box"
            if moneda2:
                moneda2.enabled=True
                moneda2.collider="box"
            if moneda3:
                moneda3.enabled=True
                moneda3.collider="box"
            monedasAcum=0
            total.text=f"{monedasAcum}"
            jugador.ignore_input=False
            jugador.enabled = False

            jugador.x=-6
            jugador.y=1

            jugador.velocity = 0
            jugador.air_time = 0
            jugador.jumping = False
            jugador.grounded = False

            jugador.walk_speed = 5
            jugador.gravity = 1

            held_keys.clear()

            jugador.enabled = True
            muerto = False
            juego = 1
            if boton:
                boton.y = 1
            monedasAcum = 0
            if pantallaPausa:
                pantallaPausa.enabled=False
            if botonPlay:
                botonPlay.enabled=False
            if botonReinicio:
                botonReinicio.enabled=False
            pausa.enabled=True
        
        def casa():
            global botonCasa, pantallaMuerto,boton,botoncasa,abre2, botonborrar,actualizar, pausa
            if botonborrar:
                botonborrar.enabled=False
            if pantallaMuerto:
                pantallaMuerto.enabled=False
            if boton:
                boton.enabled=False
            if botoncasa:
                botoncasa.enabled=False
            jugador.enabled=False
            fondo.enabled=False
            fondo2.enabled=False
            fondo3.enabled=False
            fondo4.enabled=False
            if boton:
                boton.enabled=False
            puerta.enabled=False
            pared.enabled=False
            pared1.enabled=False
            plataforma.enabled=False
            plataforma2.enabled=False
            plataforma3.enabled=False
            plataforma4.enabled=False
            plataforma5.enabled=False
            nivel.enabled=False
            nivel1.enabled=False
            nivel2.enabled=False
            trampa.enabled=False
            trampa2.enabled=False
            trampa3.enabled=False
            trampa4.enabled=False
            trampa5.enabled=False
            pared.enabled=False
            if abre2:
                abre2.enabled=False
            if moneda1:
                moneda1.enabled=False
            if moneda2:
                moneda2.enabled=False
            if moneda3:
                moneda3.enabled=False
            if monedas:
                monedas.enabled=False
            total.enabled=False
            if botonmapa:
                botonmapa.enabled=False
            if mapa:
                mapa.enabled=False
            if combinacion:
                combinacion.enabled=False
            if pantallaPausa:
                pantallaPausa.enabled=False
            if botonPlay:
                botonPlay.enabled=False
            if botonReinicio:
                botonReinicio.enabled=False
            if botonCasa:
                botonCasa.enabled=False
            if pausa:
                destroy(pausa)
                pausa=None
            
            if actualizar:
                destroy(actualizar)
                actualizar = None
            
            contraseña.enabled=False

            Niveles()

  


        largo=17
        
        fondo=Entity(model="cube", scale=(largo,12), texture="fondo", z=1)
        fondo2=Entity(model="cube",x=largo, scale=(largo,12), texture="fondo2", z=1)
        fondo3=Entity(model="cube",x=largo*2, scale=(largo,12), texture="fondo3", z=1)
        fondo4=Entity(model="cube", x=largo*3, scale=(largo,12), texture="fondo2",z=1)
        global pausa
        def Pausa():
            global botonCasa
            global pantallaPausa,botonReinicio,botonPlay
            jugador.ignore_input=True
            pausa.enabled=False
            pantallaPausa=Entity(model="quad", scale=(1,.8), x=0,y=0,z=-1, texture="pixil-frame-0 (4)", parent=camera.ui)

            def BotonPlay():
                jugador.ignore_input=False
                pantallaPausa.enabled=False
                botonplay.enabled=False

            botonplay=Button(
                model="circle",
                text="",
                color=color.rgba(255,255,255,0) ,
                scale=.25,
                x=0,
                y=0,
                z=-2,
                alpha=0
            )
            botonplay.on_click=BotonPlay

            botonReinicio=Button(
                text="",
                model="circle",
                scale=.15,
                color=color.rgba(255,255,255,0) ,
                x=.25,
                y=0,
                z=-2
            )

            botonReinicio.on_click=reinicio


            botonCasa=Button(
                text="",
                scale=.15,
                model="circle",
                y=0.01,
                x=-.24,
                z=-2,
                color=color.rgba(255,255,255,0)
            )
            botonCasa.on_click=casa

        
        pausa=Button(
            text="||",
            model="circle",
            scale=.09,
            color=color.green,
            parent=camera.ui,
            x=-.8,
            y=.44,
            z=-2
        )
        pausa.on_click=Pausa

        piso=Entity(model="cube", y=-2.8, scale_x=21.5, collider="box", color=color.yellow,alpha=0)
        duplicate(piso, x=largo+12.2, scale_x=31.2)
        duplicate(piso, x=largo+36.5, scale_x=12)
        
        puerta=Entity(model="quad", scale=(4,5), x=57,y=-1, texture="puerta",z=0)

        pared=Entity(model="cube", scale=(7,15), x=-12,collider="box", color=color.black)
        pared1=Entity(model="cube", scale=(7,15), x=63,collider="box", color=color.black)
        nivel=Entity(model="cube", x=.5,y=1, scale=(2.5,1,1), collider="box", texture="plataforma")
        nivel1=Entity(model="cube", x=4,y=2, scale=(2,1,1), collider="box", texture="plataforma")
        nivel2=Entity(model="cube", x=-3.5,y=0, scale=(2,1,1), collider="box", texture="plataforma")

        trampa=Entity(model="quad", scale=(4,1), x=0,y=-2, texture="trampa")
        trampa2=Entity(model="quad", scale=(4,1), x=largo+1,y=-2, texture="trampa")
        trampa3=Entity(model="quad", scale=(2,.5), x=25.5,y=-2.15, texture="trampa")
        trampa4=Entity(model="quad", scale=(3,1), x=35,y=-2, texture="trampa")
        trampa5=Entity(model="quad", scale=(2,.5), x=50,y=-2.15, texture="trampa")
        plataforma=Entity(model="cube", scale=(2.5,1), x=18, y=0, texture="plataforma", collider="box")
        plataforma2=Entity(model="cube", scale=(1.8,1), x=22.5, y=1.5, texture="plataforma", collider="box")
        plataforma3=Entity(model="cube", scale=(1,1), x=28, y=2, texture="plataforma", collider="box")
        plataforma4=Entity(model="cube", scale=(2,1), x=31, y=1, texture="plataforma", collider="box")
        plataforma5=Entity(model="cube", scale=(3,1), x=35, y=-.3, texture="plataforma", collider="box")
        jugador=PlatformerController2d(y=1,x=-6, z=-.01, scale_y=1.5, color=color.white, texture=derechoParado,jump_height=3, jump_duration=0.5, walk_speed=5)


        monedas=Entity(model="quad", x=7, y=4, scale=(1,1), texture="moneda",z=-1) 
        moneda1=Entity(model="quad", scale=(1,1), x=4,y=3, texture="moneda",collider="box")
        moneda1.agarrada=False
        moneda2=Entity(model="quad", scale=(1,1), x=22.5,y=2.5, texture="moneda",collider="box")
        moneda2.agarrada=False
        moneda3=Entity(model="quad", scale=(1,1), x=12.2,y=0, texture="moneda",collider="box")
        moneda3.agarrada=False
        global total
        total = Text(
                    text=f"{monedasAcum}",
                    origin=(-23,-8.4),
                    scale=2,
                    color=color.white
                )

        vida=2

        mapa=Entity(model="quad", scale=(1,1), x=28, y=3, texture="mapa", collider="box")

        codigo=""

        
        def Contraseña():
            contra=""
            jugador.ignore_input=True
            jugador.enabled=False
            pausa.enabled=False


            imagen=Entity(model="quad", scale=(5,5), x=camera.x-5,y=0,texture="contraseña",z=-1)
            texto=Text(
                text=contra,
                x=-.6,
                y=.23,
                scale=1.5,
                color=color.white
            )

            def borrar():
                boton0.enabled=False
                boton1.enabled=False
                boton2.enabled=False
                boton3.enabled=False
                boton4.enabled=False
                boton5.enabled=False
                boton6.enabled=False
                boton7.enabled=False
                boton8.enabled=False
                boton9.enabled=False
                botonBorrar.enabled=False
                botonEnter.enabled=False
                imagen.enabled=False
                texto.enabled=False
                borrarContraseña.enabled=False
                contraseña.enabled=True
                jugador.enabled=True
                jugador.ignore_input=False
                

            borrarContraseña=Button(
                text="x",
                scale=(.05,.03),
                x=-.3,
                y=.26,
                color=color.red
            )
            borrarContraseña.on_click=borrar

            def actualizar():
                texto.text=contra

            def Boton1():
                nonlocal contra
                contra+="1"
                actualizar()
            boton1=Button(
                text="1",
                scale=(.11,.09),
                x=-.69,
                y=.115
            )
            boton1.on_click=Boton1

            def Boton2():
                nonlocal contra
                contra+="2"
                actualizar()
            boton2=Button(
                text="2",
                scale=(.11,.09),
                x=-.55,
                y=.115
            )
            boton2.on_click=Boton2
            def Boton3():
                nonlocal contra
                contra+="3"
                actualizar()
            boton3=Button(
                text="3",
                scale=(.11,.09),
                x=-.42,
                y=.115
            )
            boton3.on_click=Boton3
            def Boton4():
                nonlocal contra
                contra+="4"
                actualizar()
            boton4=Button(
                text="4",
                scale=(.11,.09),
                x=-.69,
                y=0.01
            )
            boton4.on_click=Boton4
            def Boton5():
                nonlocal contra
                contra+="5"
                actualizar()
            boton5=Button(
                text="5",
                scale=(.11,.09),
                x=-.55,
                y=0.01
            )
            boton5.on_click=Boton5
            def Boton6():
                nonlocal contra
                contra+="6"
                actualizar()
            boton6=Button(
                text="6",
                scale=(.11,.09),
                x=-.42,
                y=0.01
            )
            boton6.on_click=Boton6
            def Boton7():
                nonlocal contra
                contra+="7"
                actualizar()
            boton7=Button(
                text="7",
                scale=(.11,.09),
                x=-.69,
                y=-.1
            )
            boton7.on_click=Boton7
            def Boton8():
                nonlocal contra
                contra+="8"
                actualizar()
            boton8=Button(
                text="8",
                scale=(.11,.09),
                x=-.55,
                y=-.1
            )
            boton8.on_click=Boton8
            def Boton9():
                nonlocal contra
                contra+="9"
                actualizar()
            boton9=Button(
                text="9",
                scale=(.11,.09),
                x=-.42,
                y=-.1
            )
            boton9.on_click=Boton9
            def Boton0():
                nonlocal contra
                contra+="0"
                actualizar()
            boton0=Button(
                text="0",
                scale=(.11,.09),
                x=-.42,
                y=-.21
            )
            boton0.on_click=Boton0
            contraseña.enabled=False

            def BotonBorrar():
                nonlocal contra
                if len(contra) > 0:
                    contra = contra[:-1]
                actualizar()
            botonBorrar=Button(
                scale=(.11,.09),
                x=-.69,
                y=-.21,
                alpha=0
            )
            botonBorrar.on_click=BotonBorrar
            
            abre1=None
            def BotonEnter():
                nonlocal contra, abre1
                def Abre1():
                    nonlocal abre1
                    global botonmapa, botonborrar
                    abre1=Entity(model="quad", scale=(4,5), x=57,y=-1, texture="puerta abierta",z=0)
                    if puerta:
                        puerta.enabled=False
                    if boton0:
                        boton0.enabled=False
                    if boton1:
                        boton1.enabled=False
                    if boton2:
                        boton2.enabled=False
                    if boton3:
                        boton3.enabled=False
                    if boton4:
                        boton4.enabled=False
                    if boton5:
                        boton5.enabled=False
                    if boton6:
                        boton6.enabled=False
                    if boton7:
                        boton7.enabled=False
                    if boton8:
                        boton8.enabled=False
                    if boton9:
                        boton9.enabled=False
                    if botonEnter:
                        botonEnter.enabled=False
                    if imagen:
                        imagen.enabled=False
                    if texto:
                        texto.enabled=False
                    if borrarContraseña:
                        borrarContraseña.enabled=False
                    if combinacion:
                        combinacion.enabled=False
                    if botonborrar:
                        botonborrar.enabled=False
                    if botonmapa:
                        botonmapa.enabled=False
                    if total:
                        total.enabled=False
                    if monedas:
                        monedas.enabled=False
                
                
                def Abre2():
                    global abre2
                    abre2=Entity(model="quad", scale=(4,5), x=57,y=-1, texture="pasadizo",z=0)
                    if abre1:
                        destroy(abre1)
                
                def zoom():
                    global Zoom,abre2

                    Zoom=True
                    
                    duracion=1.5
                    final_z=camera.z+22.5

                    wx=camera.world_x
                    wy=camera.world_y
                    wz=camera.world_z
                    

                    camera.parent=scene
                    camera.x=wx
                    camera.y=wy
                    camera.z=wz

                    camera.animate("x",abre2.world_x,duration=duracion*0.5,curve=curve.out_quad)
                    camera.animate("y",abre2.world_y,duration=duracion*0.5,curve=curve.out_quad)

                    invoke(lambda: camera.animate("z", final_z,duration=duracion*.5,curve=curve.in_quad), delay=duracion*.4)


                
                                

                if contra=="2026":
                    texto.color=color.green
                    invoke(Abre1, delay=1.5)
                    invoke(Abre2, delay=3)
                    invoke(zoom, delay=4)
                    invoke(casa, delay=5.5)
                else:
                    texto.color=color.red
                    invoke(reiniciar, delay=1.5)
            botonEnter=Button(
                text="ENTER",
                scale=(.11,.09),
                x=-.55,
                y=-.21,
                color=color.green
            )
            botonEnter.on_click=BotonEnter

            def reiniciar():
                nonlocal contra
                contra = ""
                texto.text = ""
                texto.color = color.white
            




        contraseña = Button(
            texture="contraseña",
            scale=(1,1),
            position=(55.2, -1, 0),
            color=color.white,
            parent=scene
        )
        

        contraseña.on_click = Contraseña

        if actualizar:
            destroy(actualizar)
        actualizar=Controlador()
        botonNivel1.enabled=False
        fondoN.enabled=False
        Volver.enabled=False
    
    def crearPuzzleAntorchas(abrirPuerta, zoomNivel2):

        print("Creando puzzle")
        global progreso

        progreso = 0

        fondoPuzzle = Entity(
            parent=camera.ui,
            model='quad',
            scale=(1.8,.9),
            color=color.black,
            z=-10
        )
        print("Fondo creado")

        textoPuzzle = Text(
            parent=fondoPuzzle,
            text='''La primera ilumina a la tercera

    La tercera ilumina a la segunda

    La segunda ilumina a la cuarta''',
             y=0.3,
            scale=1.2,
            color=color.white,
            origin=(0,0),
            z=-1
        )

        orden_correcto = [1,3,2,4]

        antorchas = []

        class Antorcha(Button):

            def __init__(self, numero, posicion):

                super().__init__(
                    parent=fondoPuzzle,
                    model='quad',
                    texture='antorcha_apagada.png',
                    scale=.15,
                    position=posicion,
                    z=-1,
                    color=color.white,
                    highlight_color=color.white,
                    pressed_color=color.white
                )

                self.numero = numero

                Text(
                    parent=self,
                    text=str(numero),
                    y=-.8,
                    scale=5,
                    origin=(0,0)
                )

            def on_click(self):

                global progreso

                if self.numero == orden_correcto[progreso]:

                    self.texture = "antorcha_encendida"

                    progreso += 1

                    textoPuzzle.text = f"Antorcha {self.numero} activada"

                    if progreso == len(orden_correcto):

                        textoPuzzle.text = "¡PUERTA ABIERTA!"

                        invoke(destroy, fondoPuzzle, delay=2)
                        invoke(abrirPuerta, delay=2)
                        invoke(zoomNivel2, delay=3)

                        invoke(setattr, jugador, 'enabled', True, delay=4.5)
                else:

                    textoPuzzle.text = "Orden incorrecto"

                    progreso = 0

                    for a in antorchas:
                        a.texture = "antorcha_apagada"
                    
        antorchas.append(Antorcha(1,(-.3,.05)))
        antorchas.append(Antorcha(2,( .3,.05)))
        antorchas.append(Antorcha(3,(-.3,-.25)))
        antorchas.append(Antorcha(4,( .3,-.25)))


    def nivel2():
        global pantallaMuerto
        global pantallaPausa
        global botonReinicio
        global botonCasa
        global botonPlay
        global pausa
        global juego
        global muerto
        global monedasAcum1
        global muriendo

        fondoN.enabled=False
        botonNivel1.enabled=False
        botonNivel2.enabled=False
        Volver.enabled=False


        pantallaMuerto = None
        pantallaPausa = None
        botonReinicio = None
        botonCasa = None
        botonPlay = None
        pausa = None
        juego = 1
        muerto = False

        monedasAcum1 = 0
        muriendo = False
        class ControladorNivel2(Entity):
            
            def update(self):

                if jugador and jugador.enabled:
                    camera.x = jugador.x
                    monedas.x=camera.x+7


                global monedasAcum1
                global muriendo
                global tiempoAnimacion
                global mirandoDerecha
                global muerto
                global pantallaMuerto
                global botonReinicio
                global botonCasa
                global juego

                moviendo = False

                if held_keys['a']:
                    mirandoDerecha = False
                    moviendo = True

                if held_keys['d']:
                    mirandoDerecha = True
                    moviendo = True

                if moviendo:
                    tiempoAnimacion += time.dt

                    if int(tiempoAnimacion * 6) % 2 == 0:
                        if mirandoDerecha:
                            jugador.texture = derechoParado
                        else:
                            jugador.texture = izquierdaParado
                    else:
                        if mirandoDerecha:
                            jugador.texture = derechoCamina
                        else:
                            jugador.texture = izquierdaCamina

                else:
                    if mirandoDerecha:
                        jugador.texture = derechoParado
                    else:
                        jugador.texture = izquierdaParado

                distanciaPuerta = abs(jugador.x - puerta.x)

                if cartelAcertijo.enabled: 
                    if distanciaPuerta < 3:
                        cartelAcertijo.visible = True
                    else:
                        cartelAcertijo.visible = False

                if jugador.y <= -7:
                    muerto = True
                    juego = 0

                    jugador.color = color.red
                    jugador.walk_speed = 0
                    jugador.gravity = 0
                    jugador.ignore_input = True

                if muerto and not pantallaMuerto:

                    pantallaMuerto = Entity(
                        parent=camera.ui,
                        model="quad",
                        scale=(1,.8),
                        texture="11 sin título_20260623203948",
                        z=-1
                    )

                    botonReinicio = Button(
                        model="circle",
                        color=color.rgba(255,255,255,0),
                        scale=.18,
                        x=.12,
                        y=-.01,
                        z=-2
                    )

                    botonReinicio.on_click = reinicio

                    botonCasa = Button(
                        model="circle",
                        color=color.rgba(255,255,255,0),
                        scale=.18,
                        x=-.1,
                        y=-.01,
                        z=-2
                    )

                    botonCasa.on_click = casa

                    return


                if moneda1.enabled and not moneda1.agarrada and jugador.intersects(moneda1).hit:
                    moneda1.agarrada = True
                    moneda1.enabled = False
                    moneda1.collider = None
                    monedasAcum1 += 1
                    total.text = str(monedasAcum1)
                    print("Moneda tomada. Total:", monedasAcum1)

                if moneda2.enabled and not moneda2.agarrada and jugador.intersects(moneda2).hit:
                    moneda2.agarrada = True
                    moneda2.enabled = False
                    moneda2.collider = None
                    monedasAcum1 += 1
                    total.text = str(monedasAcum1)
                    print("Moneda tomada. Total:", monedasAcum1)

                if moneda3.enabled and not moneda3.agarrada and jugador.intersects(moneda3).hit:
                    moneda3.agarrada = True
                    moneda3.enabled = False
                    moneda3.collider = None
                    monedasAcum1 += 1
                    total.text = str(monedasAcum1)
                    print("Moneda tomada. Total:", monedasAcum1)

                if moneda4.enabled and not moneda4.agarrada and jugador.intersects(moneda4).hit:
                    moneda4.agarrada = True
                    moneda4.enabled = False
                    moneda4.collider = None
                    monedasAcum1 += 1
                    total.text = str(monedasAcum1)
                    print("Moneda tomada. Total:", monedasAcum1)

                if moneda5.enabled and not moneda5.agarrada and jugador.intersects(moneda5).hit:
                    moneda5.agarrada = True
                    moneda5.enabled = False
                    moneda5.collider = None
                    monedasAcum1 += 1
                    total.text = str(monedasAcum1)
                    print("Moneda tomada. Total:", monedasAcum1)

                for trampa in [trampa1, trampa2, trampa3, trampa4, trampa5]:

                    if (
                        jugador.x > trampa.x - trampa.scale_x/2
                        and jugador.x < trampa.x + trampa.scale_x/2
                        and jugador.y < trampa.y + trampa.scale_y/2
                        and not muriendo
                    ):
                        muriendo = True
                        muerto = True
                        juego = 0

                        jugador.color = color.red
                        jugador.walk_speed = 0
                        jugador.gravity = 0
                        jugador.ignore_input = True

                        
        destroy(botonNivel1)
        destroy(botonNivel2)
        destroy(fondoN)

        largo = 17

        # FONDOS
        fondo = Entity(model="cube", scale=(largo,12), texture="fondo", z=1)
        fondo2 = Entity(model="cube", x=largo, scale=(largo,12), texture="fondo2", z=1)
        fondo3 = Entity(model="cube", x=largo*2, scale=(largo,12), texture="fondo3", z=1)
        fondo4 = Entity(model="cube", x=largo*3, scale=(largo,12), texture="fondo2", z=1)
        fondo5 = Entity(model="cube", x=largo*4, scale=(largo,12), texture="fondo3", z=1)

        # PISOS
        piso1 = Entity(
            model="cube",
            x=0,
            y=-2.8,
            scale=(15,1,1),
            collider="box",
            color=color.rgba(255,255,255,0)
        )

        piso2 = Entity(
            model="cube",
            x=29,
            y=-2.8,
            scale=(30,1,1),
            collider="box",
            color=color.rgba(255,255,255,0)
        )

        piso3 = Entity(
            model="cube",
            x=63,
            y=-2.8,
            scale=(31,1,1),
            collider="box",
            color=color.rgba(255,255,255,0)
        )

        # PAREDES
        pared1=Entity(
            model="cube",
            scale=(8,15),
            x=-12,
            collider="box",
            color=color.black
        )

        pared2=Entity(
            model="cube",
            scale=(8,15),
            x=80,
            collider="box",
            color=color.black
        )

        # PLATAFORMAS
        plataforma1=Entity(model="cube", x=5,  y=0,   scale=(3,1,1), collider="box", texture="plataforma")   #plataforma1
        plataforma2=Entity(model="cube", x=10, y=1.5,   scale=(2,1,1), collider="box", texture="plataforma") #pltaforma2
        plataforma3=Entity(model="cube", x=14, y=1.5, scale=(1,1,1), collider="box", texture="plataforma")   #plataforma3
        plataforma4=Entity(model="cube", x=18, y=1,   scale=(2,1,1), collider="box", texture="plataforma")   #plataforma4
        plataforma5=Entity(model="cube", x=23, y=2,   scale=(3,1,1), collider="box", texture="plataforma")   #plataforoma5
        plataforma6=Entity(model="cube", x=35, y=0, scale=(1,1,1), collider="box", texture="plataforma")     #plataforma6
        plataforma7=Entity(model="cube", x=40, y=1.5, scale=(3,1,1), collider="box", texture="plataforma")   #plataforma7
        plataforma8=Entity(model="cube", x=45, y=1.5, scale=(1.5,1,1), collider="box", texture="plataforma")  #plataforma8
        plataforma9=Entity(model="cube", x=50, y=1,   scale=(2,1,1), collider="box", texture="plataforma")   #plataforma9
        plataforma10=Entity(model="cube", x=55, y=0.5,   scale=(3,1,1), collider="box", texture="plataforma")   #plataforma10
        plataforma11=Entity(model="cube", x=64, y=0, scale=(1.5,1,1), collider="box", texture="plataforma")   #plataforma11
        plataforma12=Entity(model="cube", x=68, y=1.5, scale=(2,1,1), collider="box", texture="plataforma")   #plataforma12

        #MONEDAS
        moneda1 = Entity(
            model="quad",
            scale=(1,1),
            x=14,
            y=4,
            texture="moneda",
            collider="box"
           )
        moneda1.agarrada=False

        moneda2 = Entity(
            model="quad",
            scale=(1,1),
            x=23,
            y=4,
            texture="moneda",
            collider="box"
            )
        moneda2.agarrada=False

        moneda3 = Entity(
            model="quad",
            scale=(1,1),
            x=40,
            y=4,
            texture="moneda",
            collider="box"
        )
        moneda3.agarrada=False

        moneda4 = Entity(
            model="quad",
            scale=(1,1),
            x=55,
            y=3,
            texture="moneda",
            collider="box"
        )
        moneda4.agarrada=False

        moneda5 = Entity(
            model="quad",
            scale=(1,1),
            x=68,
            y=4,
            texture="moneda",
            collider="box"
        )
        moneda5.agarrada=False

        monedasNivel2 = [
            moneda1,
            moneda2,
            moneda3,
            moneda4,
            moneda5
        ]


        
        # TRAMPAS
        trampa1 = Entity(model="quad", scale=(3,1), x=8,  y=-2, texture="trampa")
        trampa2 = Entity(model="quad", scale=(4,1), x=21, y=-2, texture="trampa")
        trampa3 = Entity(model="quad", scale=(3,1), x=39, y=-2, texture="trampa")
        trampa4 = Entity(model="quad", scale=(4,1), x=55, y=-2, texture="trampa")
        trampa5 = Entity(model="quad", scale=(3,1), x=68, y=-2, texture="trampa")

     

        # JUGADOR
        global jugador
        jugador = PlatformerController2d(
            x=-6,
            y=1,
            z=-0.01,
            scale_y=1.5,
            texture=derechoParado,
            color=color.white,
            jump_height=3,
            jump_duration=0.5,
            walk_speed=5
        )

        #BOTONES

        def Pausa():
            global pausaN
            global pantallaPausa, botonPlay, botonReinicio, botonCasa

            jugador.ignore_input = True
            pausaN.enabled = False

            pantallaPausa = Entity(
                parent=camera.ui,
                model="quad",
                scale=(1,.8),
                texture="pixil-frame-0 (4)",
                z=-1
            )

            def continuar():
                jugador.ignore_input = False
                pantallaPausa.enabled = False
                botonPlay.enabled = False
                botonReinicio.enabled = False
                botonCasa.enabled = False
                pausa.enabled = True

            botonPlay = Button(
                model="circle",
                color=color.rgba(255,255,255,0),
                scale=.25
            )
            botonPlay.on_click = continuar

            botonReinicio = Button(
                model="circle",
                color=color.rgba(255,255,255,0),
                scale=.15,
                x=.25
            )
            botonReinicio.on_click = reinicio

            botonCasa = Button(
                model="circle",
                color=color.rgba(255,255,255,0),
                scale=.15,
                x=-.24
            )
            botonCasa.on_click = casa

        global pausaN
        pausaN = Button(
            parent=camera.ui,
            text="||",
            model="circle",
            scale=.09,
            color=color.green,
            x=-.8,
            y=.44
        )

        pausaN.on_click = Pausa

        #MONEDAS
        global total

        monedas = Entity(
            model="quad",
            x=7,
            y=4,
            scale=(1,1),
            texture="moneda",
            z=-1,
        )

        try:
            destroy(total)
        except:
            pass


        total = Text(
            text="0",
            origin=(-23,-8.4),
            scale=2,
            color=color.white
        )

        def reinicio():

            global monedasAcum1
            global muriendo
            global total
            global pausaN

            muriendo = False
            global muerto
            global pantallaMuerto
            global botonReinicio
            global botonCasa

            muerto = False

            global juego
            if pantallaPausa:
                pantallaPausa.enabled=False
            
            pausaN.enabled=True

            juego = 1

            if pantallaMuerto:
                pantallaMuerto.enabled=False

            if botonReinicio:
                botonReinicio.enabled=False

            if botonCasa:
                botonCasa.enabled=False

            pantallaMuerto = None
            botonReinicio = None
            botonCasa = None

            jugador.color = color.white
            jugador.walk_speed = 5
            jugador.gravity = 1
            jugador.enabled = True
            jugador.ignore_input = False 

            jugador.x = -6
            jugador.y = 1
            jugador.velocity_x = 0
            jugador.velocity_y = 0

            monedasAcum1 = 0
            total.text = "0"

            total.enabled = False
            total.enabled = True

            for moneda in monedasNivel2:
                moneda.enabled = True
                moneda.agarrada = False
                moneda.collider = "box"

        def casa():

            global pantallaMuerto
            global botonReinicio
            global botonCasa
            global pantallaPausa
            global botonPlay
            global pausaN
            global controlador


            fondo.enabled=False
            fondo2.enabled=False
            fondo3.enabled=False
            fondo4.enabled=False
            fondo5.enabled=False
            trampa1.enabled=False
            trampa2.enabled=False
            trampa3.enabled=False
            trampa4.enabled=False
            trampa5.enabled=False

            piso1.enabled=False
            piso2.enabled=False
            piso3.enabled=False

            pared1.enabled=False
            pared2.enabled=False

            monedas.enabled=False
            puerta.enabled=False
            total.enabled=False

            plataforma1.enabled=False
            plataforma2.enabled=False
            plataforma3.enabled=False
            plataforma4.enabled=False
            plataforma5.enabled=False
            plataforma6.enabled=False
            plataforma7.enabled=False
            plataforma8.enabled=False
            plataforma9.enabled=False
            plataforma10.enabled=False
            plataforma11.enabled=False
            plataforma12.enabled=False

            if pantallaMuerto:
                pantallaMuerto.enabled=False

            if botonReinicio:
                botonReinicio.enabled=False

            if botonCasa:
                botonCasa.enabled=False

            if pantallaPausa:
                pantallaPausa.enabled=False

            if botonPlay:
                botonPlay.enabled=False

            if pausaN:
                destroy(pausaN)
                pausaN=None
            
            if controlador:
                destroy(controlador)
                controlador = None

            jugador.enabled=False

            camera.parent = scene
            camera.x = 0
            camera.y = 0
            camera.z = -23
            camera.rotation = (0, 0, 0)

            Niveles()

        puerta = Entity(
            model="quad",
            scale=(4,5),
            x=75,
            y=-1,
            texture="puerta"
        )

        def abrirPuerta():

            global puertaAbierta
            
            jugador.enabled=False
            jugador.ignore_input=True
            total.enabled=False
            monedas.enabled=False
            pausaN.enabled=False

            puertaAbierta = Entity(
                model="quad",
                scale=(4,5),
                x=puerta.x,
                y=puerta.y,
                texture="pasadizo",
                z=0
            )

            puerta.enabled = False


        def zoomNivel2():

            duracion = 1.5
            final_z = camera.z + 22

            wx = camera.world_x
            wy = camera.world_y
            wz = camera.world_z

            camera.parent = scene

            camera.x = wx
            camera.y = wy
            camera.z = wz

            camera.animate(
                "x",
                puertaAbierta.world_x,
                duration=duracion*0.5,
                curve=curve.out_quad
            )   

            camera.animate(
                "y",
                puertaAbierta.world_y,
                duration=duracion*0.5,
                curve=curve.out_quad
            )

            invoke(
                lambda:
                camera.animate(
                    "z",
                    final_z,
                    duration=duracion*.5,
                    curve=curve.in_quad
                ),
                delay=duracion*.4
            )
            # volver al inicio después del zoom
            invoke(casa, delay=2)

        def volverInicio():
            global controlador
            global botonPlay
            global botonReinicio
            global botonCasa
            global pausaN
            global total


            if controlador:
                destroy(controlador)
                controlador = None


            if jugador:
                destroy(jugador)

            destroy(puerta)

            if puertaAbierta:
                destroy(puertaAbierta)


            destroy(cartelAcertijo)


            if pausaN:
                destroy(pausaN)
                pausaN = None


            if total:
                destroy(total)
                total = None


            # RESTAURAR CÁMARA COMPLETAMENTE
            camera.parent = camera.ui
            camera.position = (0,0,0)
            camera.rotation = (0,0,0)


            botonPlay = None
            botonReinicio = None
            botonCasa = None


            Niveles()

        cartelAcertijo = Button(
            parent=camera.ui,
            text="Acertijo",
            scale=(0.25,0.1),
            y=0.35,
            color=color.orange
        )

        cartelAcertijo.visible = False
        cartelAcertijo.always_on_top = True

        def abrirPuzzle():
            cartelAcertijo.visible = False
            cartelAcertijo.enabled = False

            crearPuzzleAntorchas(abrirPuerta, zoomNivel2)

        cartelAcertijo.on_click = abrirPuzzle


        global controlador
        if controlador:
            destroy(controlador)

        controlador=ControladorNivel2()


    fondoN=Entity(model="cube", scale=(17.1,10), texture="niveles", z=1, x=camera.x)
    botonNivel1=Button(
                    scale=(.4,.17),
                    y=0.22,
                    z=-1,
                    color=color.rgba(255,2555,255,0)
                )
    botonNivel1.on_click=nivel1

    botonHistoria.enabled=False
    if botonPlay:
        botonPlay.enabled=False
    fondoInicio.enabled=False
    camera.z=-23
    camera.y=0

    botonNivel2=Button(
                    scale=(.4,.17),
                    y=0,
                    z=-1,
                    color=color.rgba(255,2555,255,0)
                )
    botonNivel2.on_click=nivel2

camera.z=-23

fondoInicio=Entity(model="quad", scale=(18,10), texture="inicio.jpeg", z=1)
botonPlay=Button(
            scale=(.5,.15),
            y=-.083,
            z=-2,
            parent=camera.ui,
            color=color.rgba(255,2555,255,0)
        )

botonPlay.on_click=Niveles



def cinematica():
    botonHistoria.enabled=False
    botonPlay.enabled=False
    pantallaNegro=Entity(model="quad", scale=(17,15),x=0,y=0,z=0,texture="negro.jpg")

    izquierda=None
    derecha=None
    centro=None



    def borrar():
        global izquierda,derecha,centro
        if izquierda:
            izquierda.enabled=False
        if derecha:
            derecha.enabled=False
        if centro:
            centro.enabled=False


    def pantalla1():
        def Izq():
            global izquierda
            izquierda = Entity(
                model='quad',
                texture='imagen1.png',
                scale=(4, 5),
                x=-4,
                z=-1
            )
            audioDia=Audio("era un dia", autoplay=True)

        def Cen():
            global centro
            centro = Entity(
                model='quad',
                texture='imagen2',
                scale=(4, 4),
                x=0,
                y=-.5,
                z=-1
            )
            
            
            audioTarareando=Audio("tarareando", autoplay=True)
            

        def Der():
            global derecha
            derecha = Entity(
                model='quad',
                texture='imagen3',
                scale=(4, 5),
                x=4,
                y=-.1,
                z=-1
            )
            audioInstante=Audio("todo paso en un instante", autoplay=True)
        
        audioFreno=Audio("freno",autoplay=False)

        invoke(Izq, delay=5)
        invoke(Cen, delay=10)
        invoke(Der, delay=14)
        invoke(borrar, delay=16)
        invoke(audioFreno.play, delay=17)


    def pantalla2():
        global izquierda,centro,derecha

        

        def Izq():
            global izquierda
            print("izquierda")
            global izquierda
            izquierda = Entity(
                model='quad',
                texture='imagen4.jpeg',
                scale=(4, 5),
                x=-4,
                z=-1
            )
            audioSusto=Audio("susto", autoplay=True)

        def Cen():
            global centro
            centro = Entity(
                model='quad',
                texture='imagen5.png',
                scale=(4, 5),
                x=0,
                y=-.1,
                z=-1
            )
            audioCorriendo=Audio("corriendo")
            audioCorriendo.play()
            invoke(audioCorriendo.stop,delay=3.5)
        def Der():
            global derecha
            derecha = Entity(
                model='quad',
                texture='imagen6.png',
                scale=(4, 5),
                x=4,
                y=-.1,
                z=-1
            )
            audioMh=Audio("mh")
            audioMh.play()
            invoke(audioMh.stop,delay=4)
        
        invoke(Izq, delay=3)
        invoke(Cen, delay=4)
        invoke(Der, delay=8)
        invoke(borrar, delay=12)

    def pantalla3():
        borrar()
        def Izq():
            global izquierda
            izquierda = Entity(
                model='quad',
                texture='imagen7.png',
                scale=(4, 5),
                x=-2.5,
                z=-1
            )
            audioSuspenso=Audio("suspenso",autoplay=True)

        def Cen():
            global centro
            centro = Entity(
                model='quad',
                texture='imagen8.png',
                scale=(4, 5),
                x=2.5,
                y=-.1,
                z=-1
            )

        
        invoke(Izq, delay=1.5)
        invoke(Cen, delay=3)
        invoke(borrar, delay=7)

    def pantalla4():
        def Izq():
            print("izquierda")
            global izquierda
            izquierda = Entity(
                model='quad',
                texture='imagen9.png',
                scale=(4, 5),
                x=-4,
                z=-1
            )
            audioArranque=Audio("arranque", autoplay=True)

        def Cen():
            print("Centro")
            global centro
            centro = Entity(
                model='quad',
                texture='imagen10.png',
                scale=(4, 5),
                x=0,
                y=0,
                z=-1
            )
            
            

        def Der():
            print("derecha")
            global derecha
            derecha = Entity(
                model='quad',
                texture='imagen11.png',
                scale=(4, 5),
                x=4,
                y=-.1,
                z=-1
            )
        
        invoke(Izq, delay=1.5)
        invoke(Cen, delay=3.5)
        invoke(Der, delay=5.5)
        invoke(borrar, delay=8)

    def pantalla5():
        def Izq():
            print("izquierda")
            global izquierda
            izquierda = Entity(
                model='quad',
                texture='imagen12.png',
                scale=(4, 5),
                x=-4,
                z=-1
            )
            audioDesperto=Audio("cuando desperto", autoplay=True)

        def Cen():
            print("Centro")
            global centro
            centro = Entity(
                model='quad',
                texture='imagen13.png',
                scale=(4, 5),
                x=0,
                z=-1
            )
                
                
            audioSediocuenta=Audio("se dio cuenta", autoplay=True)
                

        def Der():
            print("derecha")
            global derecha
            derecha = Entity(
                model='quad',
                texture='imagen14.jpeg',
                scale=(4, 5),
                x=4,
                y=-.1,
                z=-1
            )
            audioDonde=Audio("y cuando intento", autoplay=True)
            
        invoke(Izq, delay=5)
        invoke(Cen, delay=10)
        invoke(Der, delay=14)
        invoke(borrar, delay=20)

    def pantalla6():
        def Cen():
            global centro
            centro = Entity(
                model='quad',
                texture='imagen15.png',
                scale=(4, 5),
                x=0,
                y=0,
                z=-1
            )
                
                
            audioPolicia=Audio("policia", autoplay=True)
        
        invoke(Cen,delay=1.5)
        invoke(borrar,delay=6)

    def pantalla7():
        def Cen():
            global centro
            centro = Entity(
                model='quad',
                texture='imagen16.png',
                scale=(4, 5),
                x=0,
                y=0,
                z=-1
            )
                
                
            audioNegro=Audio("todo se volvio negro", autoplay=True)
        
        invoke(Cen,delay=1.5)
        invoke(borrar,delay=6)

    def pantalla8():
        def Izq():
            global izquierda
            izquierda = Entity(
                model='quad',
                texture='imagen17.png',
                scale=(4, 5),
                x=-2.5,
                z=-1
            )
            audioQuejandose=Audio("quejandose",autoplay=True)

        def Cen():
            global centro
            centro = Entity(
                model='quad',
                texture='imagen18.png',
                scale=(4, 5),
                x=2.5,
                y=-.1,
                z=-1
            )
            audioBienvenido=Audio("bienvenido",autoplay=True)

        
        invoke(Izq, delay=1.5)
        invoke(Cen, delay=4)
        invoke(borrar, delay=20)

    def pantalla8():
        def Izq():
            global izquierda
            izquierda = Entity(
                model='quad',
                texture='imagen17.png',
                scale=(4, 5),
                x=-2.5,
                z=-1
            )
            audioQuejandose=Audio("quejandose",autoplay=True)

        def Cen():
            global centro
            centro = Entity(
                model='quad',
                texture='imagen18.png',
                scale=(4, 5),
                x=2.5,
                y=-.1,
                z=-1
            )
            audioBienvenido=Audio("bienvenido",autoplay=True)

        
        invoke(Izq, delay=1.5)
        invoke(Cen, delay=4)
        invoke(borrar, delay=18)

    def pantalla9():
        def Izq():
            global izquierda
            izquierda = Entity(
                model='quad',
                texture='imagen19.png',
                scale=(4, 5),
                x=-2.5,
                z=-1
            )
            audioFrente=Audio("frente a ti",autoplay=True)

        def Cen():
            global centro
            centro = Entity(
                model='quad',
                texture='imagen20.png',
                scale=(4, 5),
                x=2.5,
                y=-.1,
                z=-1
            )
            audioApartir=Audio("a partir",autoplay=True)

        
        invoke(Izq, delay=1.5)
        invoke(Cen, delay=16)
        invoke(borrar, delay=20)
    
    def terminarCinematica():
        nonlocal izquierda,derecha,centro,pantallaNegro
        global botonPlay,botonHistoria,fondoInicio

        if izquierda:
            izquierda.enabled=False
        if centro:
            centro.enabled=False
        if derecha:
            derecha.enabled=False

        destroy(pantallaNegro)

        fondoInicio.enabled = True
        botonPlay.enabled = True
        botonHistoria.enabled = True
        


    invoke(pantalla1, delay=0)
    invoke(pantalla2, delay=15) 
    invoke(pantalla3, delay=27) 
    invoke(pantalla4, delay=33)
    invoke(pantalla5, delay=37)
    invoke(pantalla6, delay=56)
    invoke(pantalla7,delay=61)
    invoke(pantalla8,delay=66)
    invoke(pantalla9,delay=83)
    invoke(terminarCinematica,delay=111)


botonHistoria=Button(
            scale=(.5,.15),
            y=-.28,
            z=-1,
            color=color.rgba(255,2555,255,0)
        )

botonHistoria.on_click=cinematica

app.run()