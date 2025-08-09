def dibujar_base(canvas):
    canvas.delete("all")
    canvas.create_line(20, 230, 180, 230, width=3)  # base
    canvas.create_line(50, 230, 50, 20, width=3)    # poste vertical
    canvas.create_line(50, 20, 140, 20, width=3)    # brazo horizontal
    canvas.create_line(140, 20, 140, 50, width=3)   # cuerda

def actualizar_dibujo(canvas, vidas_max, vidas):
    errores = vidas_max - vidas

    if errores >= 1:
        canvas.create_oval(120, 50, 160, 90, width=2)  # cabeza
    if errores >= 2:
        canvas.create_line(140, 90, 140, 150, width=2)  # torso
    if errores >= 3:
        canvas.create_line(140, 100, 110, 130, width=2)  # brazo izq
    if errores >= 4:
        canvas.create_line(140, 100, 170, 130, width=2)  # brazo der
    if errores >= 5:
        canvas.create_line(140, 150, 110, 190, width=2)  # pierna izq
    if errores >= 6:
        canvas.create_line(140, 150, 170, 190, width=2)  # pierna der
    if errores >= 7:
        canvas.create_line(130, 60, 135, 65, width=2)
        canvas.create_line(135, 60, 130, 65, width=2)  # ojo izq
    if errores >= 8:
        canvas.create_line(145, 60, 150, 65, width=2)
        canvas.create_line(150, 60, 145, 65, width=2)  # ojo der
    if errores >= 9:
        canvas.create_line(130, 80, 150, 80, width=2)  # boca triste
