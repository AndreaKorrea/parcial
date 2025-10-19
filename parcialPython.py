gente = {}
tareas = []
roles = ("admin", "operario", "visitante")
estados = ("pendiente", "proceso", "hecha", "pausada")
pid_seq = 1
tid_seq = 1

def persona_agregar():
    global pid_seq
    print("\nnueva persona")
    nombre = input("nombre: ").strip()
    print("roles:", ", ".join(roles))
    rol = input("rol: ").strip()
    if rol not in roles:
        rol = "visitante"
    gid = str(pid_seq)
    gente[gid] = {"nombre": nombre, "rol": rol}
    print(gid)
    pid_seq += 1

def persona_listar():
    if not gente:
        print("no hay")
        return
    for gid, p in gente.items():
        print(f"{gid} | {p['nombre']} | {p['rol']}")

def persona_editar():
    print("\neditar persona")
    gid = input("id: ").strip()
    if gid not in gente:
        print("no existe")
        return
    n = input("nombre: ").strip()
    r = input("rol: ").strip()
    if n:
        gente[gid]["nombre"] = n
    if r in roles:
        gente[gid]["rol"] = r
    print("ok")

def persona_borrar():
    print("\nborrar persona")
    gid = input("id: ").strip()
    if gid not in gente:
        print("no existe")
        return
    if any(t["persona"] == gid for t in tareas):
        print("tiene tareas")
        return
    del gente[gid]
    print("ok")

def tarea_agregar():
    global tid_seq
    print("\nnueva tarea")
    titulo = input("titulo: ").strip()
    if any(t["titulo"] == titulo for t in tareas):
        print("ya existe")
        return
    nota = input("detalle: ").strip()
    gid = input("id persona: ").strip()
    if gid not in gente:
        print("no persona")
        return
    print("estados:", ", ".join(estados))
    e = input("estado: ").strip()
    if e not in estados:
        e = "pendiente"
    tareas.append({"id": tid_seq, "titulo": titulo, "detalle": nota, "persona": gid, "estado": e})
    print(tid_seq)
    tid_seq += 1

def tarea_listar():
    if not tareas:
        print("no hay")
        return
    for t in tareas:
        print(f"{t['id']} | {t['titulo']} | {t['persona']} | {t['estado']}")

def tarea_por_estado():
    e = input("estado: ").strip()
    xs = [t for t in tareas if t["estado"] == e]
    if not xs:
        print("no hay")
        return
    for t in xs:
        print(f"{t['id']} | {t['titulo']} | {t['persona']} | {t['estado']}")

def tarea_por_persona():
    gid = input("id persona: ").strip()
    xs = [t for t in tareas if t["persona"] == gid]
    if not xs:
        print("no hay")
        return
    for t in xs:
        print(f"{t['id']} | {t['titulo']} | {t['estado']}")

def tarea_editar():
    print("\neditar tarea")
    try:
        i = int(input("id: ").strip())
    except:
        print("id invalido")
        return
    for t in tareas:
        if t["id"] == i:
            nuevo_titulo = input("nuevo titulo (enter salta): ").strip()
            if nuevo_titulo and not any(x["titulo"] == nuevo_titulo for x in tareas):
                t["titulo"] = nuevo_titulo
            e = input("estado (enter salta): ").strip()
            if e and e in estados:
                t["estado"] = e
            g = input("persona (enter salta): ").strip()
            if g:
                if g in gente:
                    t["persona"] = g
                else:
                    print("no persona")
                    return
            print("ok")
            return
    print("no encontrada")

def tarea_borrar():
    print("\nborrar tarea")
    try:
        i = int(input("id: ").strip())
    except:
        print("id invalido")
        return
    for t in tareas:
        if t["id"] == i:
            tareas.remove(t)
            print("ok")
            return
    print("no encontrada")

def reporte_estados():
    print("\nreporte")
    tot = {e: 0 for e in estados}
    for t in tareas:
        if t["estado"] in tot:
            tot[t["estado"]] += 1
    for e in estados:
        print(f"{e}: {tot[e]}")

def menu_personas():
    while True:
        print("\npersonas")
        print("1 agregar")
        print("2 listar")
        print("3 editar")
        print("4 borrar")
        print("5 volver")
        op = input("> ").strip()
        if op == "1":
            persona_agregar()
        elif op == "2":
            persona_listar()
        elif op == "3":
            persona_editar()
        elif op == "4":
            persona_borrar()
        elif op == "5":
            break

def menu_tareas():
    while True:
        print("\ntareas")
        print("1 agregar")
        print("2 listar")
        print("3 por estado")
        print("4 por persona")
        print("5 editar")
        print("6 borrar")
        print("7 reporte")
        print("8 volver")
        op = input("> ").strip()
        if op == "1":
            tarea_agregar()
        elif op == "2":
            tarea_listar()
        elif op == "3":
            tarea_por_estado()
        elif op == "4":
            tarea_por_persona()
        elif op == "5":
            tarea_editar()
        elif op == "6":
            tarea_borrar()
        elif op == "7":
            reporte_estados()
        elif op == "8":
            break

def main():
    while True:
        print("\nmenu")
        print("1 personas")
        print("2 tareas")
        print("3 salir")
        op = input("> ").strip()
        if op == "1":
            menu_personas()
        elif op == "2":
            menu_tareas()
        elif op == "3":
            print("fin")
            break

main()
