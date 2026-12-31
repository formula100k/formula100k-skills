# Cópiala como tanda.py en tu carpeta de trabajo. Campos explicados en references/formato-tanda.md
def v(id, t, c=None, sp=1):      # toma: nombre en base/, segundo de inicio, recorte (x, y, ancho), velocidad
    d = dict(v=str(id), t=t, sp=sp)
    if c: d['c'] = c
    return d
def i(f, c=None, **k):           # imagen: ruta, recorte (x0, y0, x1, y1), cubre=1, push=.2, z=.8
    d = dict(img=f, **k)
    if c: d['c'] = c
    return d

T = {
    '01-nombre-corto': dict(
        gancho=['Primera línea', 'con la *Clave'],
        familia='rareza', orden=1,
        ficha=dict(link='', metrica='', copia=''),
        caption='',
        frases=['La frase que dice lo mismo que el gancho.', 'La segunda frase.'],
        plan=dict(claves=['clave'], tomas=[
            dict(a='0', p=[v('0001', 0)]),
            dict(a='1', p=[v('0002', 1.5)]),
        ])),
}
