"""Corre DENTRO de Blender (modo fondo). Paso 0: un cubo de prueba para comprobar que Blender renderiza.
Uso: blender -b --factory-startup -P blender_cubo.py -- <salida.png>"""
import math
import sys

import bpy

salida = sys.argv[sys.argv.index("--") + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.light = "STUDIO"
sc.display.shading.color_type = "MATERIAL"
sc.display.shading.show_shadows = True
sc.render.resolution_x, sc.render.resolution_y = 480, 854
sc.view_settings.view_transform = "Standard"

m = bpy.data.materials.new("cubo"); m.diffuse_color = (0.91, 0.31, 0.29, 1)
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.5)); bpy.context.object.data.materials.append(m)
p = bpy.data.materials.new("piso"); p.diffuse_color = (0.75, 0.75, 0.72, 1)
bpy.ops.mesh.primitive_plane_add(size=6); bpy.context.object.data.materials.append(p)
cd = bpy.data.cameras.new("cam"); cd.lens = 35; cd.sensor_width = 36; cd.sensor_fit = "AUTO"
cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam)
cam.location = (2.6, -3.4, 2.2)
cam.rotation_euler = (math.radians(66), 0, math.radians(37))
sc.camera = cam
sc.render.filepath = salida
bpy.ops.render.render(write_still=True)
print("[blockin] CUBO OK", salida, "Blender", bpy.app.version_string)
