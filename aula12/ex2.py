python = {"Ana", "Bruno", "Carlos", "Daniel"}
ia = {"Carlos", "Daniel", "Eduardo", "Fernanda"}
web = {"Ana", "Carlos", "Gabriel", "Helena"}

#quem participou de pelo menos um dos cursos:
print(python | ia | web)

#quem participou dos três cursos:
print(python & ia & web)

#quem participou somente do curso de web:
print(web - python - ia)

#quantidade de pessoas que participaram dos cursos:
print (len(python | ia | web))

#quantas inscrição no total:
print ((len(python)) + (len(ia)) + (len(web)))