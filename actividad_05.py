students = []
subjects = []
assignments = []
grades = []

option = 0
print("---------------------------------------------")

while option != 6:
    print("---------------------------------------------")
    print("Menu Principal")
    print("1. Gestion de Estudiantes")
    print("2. Gestion de Materias")
    print("3. Asignaciones")
    print("4. Notas y Calificaciones")
    print("5. Reportes y Estadisticas")
    print("6. Salir")
    print("---------------------------------------------")
    option = int(input("Seleccione una opcion: "))
    print("---------------------------------------------")

    if option == 1:
        selection = 0
        while selection != 5:
            print("---------------------------------------------")
            print("Gestion de Estudiantes")
            print("1. Registrar estudiante")
            print("2. Listar estudiantes")
            print("3. Consultar estudiante por ID")
            print("4. Eliminar estudiante")
            print("5. Volver")
            print("---------------------------------------------")
            selection = int(input("Seleccione: "))
            print("---------------------------------------------")

            if selection == 1:
                sid = int(input("ID: "))
                print("---------------------------------------------")
                name = input("Nombre: ")
                print("---------------------------------------------")
                age = int(input("Edad: "))
                print("---------------------------------------------")
                doc = int(input("Documento: "))
                print("---------------------------------------------")
                students.append({"id": sid, "nombre": name, "edad": age, "documento": doc})
                print("---------------------------------------------")
            elif selection == 2:
                for s in students:
                    print(s)

            elif selection == 3:
                sid = int(input("ID a buscar: "))
                found = False
                for s in students:
                    if s["id"] == sid:
                        print(s)
                        found = True
                        break
                if not found:
                    print("No encontrado")
                    print("---------------------------------------------")

            elif selection == 4:
                sid = int(input("ID a eliminar: "))
                for s in students:
                    if s["id"] == sid:
                        students.remove(s)
                        break

    elif option == 2:
        selection = 0
        while selection != 5:
            print("---------------------------------------------")
            print("Gestion de Materias")
            print("1. Registrar materia")
            print("2. Listar materias")
            print("3. Consultar materia")
            print("4. Eliminar materia")
            print("5. Volver")
            print("---------------------------------------------")
            selection = int(input("Seleccione: "))
            print("---------------------------------------------")

            if selection == 1:
                code = int(input("Codigo: "))
                name = input("Nombre materia: ")
                subjects.append({"code": code, "name": name})

            elif selection == 2:
                for m in subjects:
                    print(m)

            elif selection == 3:
                code = int(input("Codigo a buscar: "))
                for m in subjects:
                    if m["code"] == code:
                        print(m)
                        break

            elif selection == 4:
                code = int(input("Codigo a eliminar: "))
                for m in subjects:
                    if m["code"] == code:
                        subjects.remove(m)
                        break

    elif option == 3:
        selection = 0
        while selection != 5:
            print("---------------------------------------------")
            print("Asignaciones")
            print("1. Asignar materia a estudiante")
            print("2. Ver materias de un estudiante")
            print("3. Ver estudiantes por materia")
            print("4. Quitar materia a un estudiante")
            print("5. Volver")
            print("---------------------------------------------")
            selection = int(input("Seleccione: "))
            print("---------------------------------------------")

            if selection == 1:
                sid = int(input("ID estudiante: "))
                code = int(input("Codigo materia: "))
                assignments.append({"student": sid, "subject": code})

            elif selection == 2:
                sid = int(input("ID estudiante: "))
                for a in assignments:
                    if a["student"] == sid:
                        print(a)

            elif selection == 3:
                code = int(input("Codigo materia: "))
                for a in assignments:
                    if a["subject"] == code:
                        print(a)

            elif selection == 4:
                sid = int(input("ID estudiante: "))
                code = int(input("Codigo materia: "))
                for a in assignments:
                    if a["student"] == sid and a["subject"] == code:
                        assignments.remove(a)
                        break

    elif option == 4:
        selection = 0
        while selection != 5:
            print("---------------------------------------------")
            print("Notas y Calificaciones")
            print("1. Registrar nota")
            print("2. Ver notas por materia")
            print("3. Ver promedio de un estudiante")
            print("4. Eliminar nota")
            print("5. Volver")
            print("---------------------------------------------")
            selection = int(input("Seleccione: "))
            print("---------------------------------------------")

            if selection == 1:
                sid = int(input("ID estudiante: "))
                print("---------------------------------------------")
                code = int(input("Codigo materia: "))
                print("---------------------------------------------")
                perc = float(input("Porcentaje: "))
                print("---------------------------------------------")
                grade = float(input("Nota: "))
                print("---------------------------------------------")
                grades.append({"student": sid, "subject": code, "percent": perc, "grade": grade})
                print("---------------------------------------------")

            elif selection == 2:
                code = int(input("Codigo materia: "))
                print("---------------------------------------------")
                for g in grades:
                    if g["subject"] == code:
                        print(g)

            elif selection == 3:
                sid = int(input("ID estudiante: "))
                print("---------------------------------------------")
                total = 0
                weight = 0
                for g in grades:
                    if g["student"] == sid:
                        total += g["grade"] * (g["percent"] / 100)
                        weight += g["percent"]
                if weight > 0:
                    print("Promedio:", total)
                else:
                    print("Sin notas")

            elif selection == 4:
                print("---------------------------------------------")
                sid = int(input("ID estudiante: "))
                print("---------------------------------------------")
                code = int(input("Codigo materia: "))
                print("---------------------------------------------")
                for g in grades:
                    if g["student"] == sid and g["subject"] == code:
                        grades.remove(g)
                        break

    elif option == 5:
        selection = 0
        while selection != 6:
            print("---------------------------------------------")
            print("Reportes y Estadisticas")
            print("1. Promedios detallados por estudiante")
            print("2. Estudiante con mejor promedio")
            print("3. Porcentaje de aprobacion")
            print("4. Promedio general")
            print("5. Ranking")
            print("6. Volver")
            print("---------------------------------------------")
            selection = int(input("Seleccione: "))

            if selection == 1:
                for s in students:
                    sid = s["id"]
                    total = 0
                    weight = 0
                    for g in grades:
                        if g["student"] == sid:
                            total += g["grade"] * (g["percent"] / 100)
                            weight += g["percent"]
                    if weight > 0:
                        print(s["name"], total)
                    else:
                        print(s["name"], "Sin notas")

            elif selection == 2:
                best = None
                best_score = -1
                for s in students:
                    sid = s["id"]
                    total = 0
                    weight = 0
                    for g in grades:
                        if g["student"] == sid:
                            total += g["grade"] * (g["percent"] / 100)
                            weight += g["percent"]
                    if weight > 0 and total > best_score:
                        best_score = total
                        best = s["name"]
                print(best)

            elif selection == 3:
                passed = 0
                total_s = len(students)
                for s in students:
                    sid = s["id"]
                    total = 0
                    weight = 0
                    for g in grades:
                        if g["student"] == sid:
                            total += g["grade"] * (g["percent"] / 100)
                            weight += g["percent"]
                    if weight > 0 and total >= 3:
                        passed += 1
                if total_s > 0:
                    print((passed / total_s) * 100, "%")
                else:
                    print("Sin estudiantes")

            elif selection == 4:
                prom = 0
                count = 0
                for s in students:
                    sid = s["id"]
                    total = 0
                    weight = 0
                    for g in grades:
                        if g["student"] == sid:
                            total += g["grade"] * (g["percent"] / 100)
                            weight += g["percent"]
                    if weight > 0:
                        prom += total
                        count += 1
                if count > 0:
                    print(prom / count)
                else:
                    print("Sin promedios")

            elif selection == 5:
                ranking = []
                for s in students:
                    sid = s["id"]
                    total = 0
                    weight = 0
                    for g in grades:
                        if g["student"] == sid:
                            total += g["grade"] * (g["percent"] / 100)
                            weight += g["percent"]
                    if weight > 0:
                        ranking.append({"name": s["name"], "score": total})
                ranking.sort(key=lambda x: x["score"], reverse=True)
                print(ranking)

                        