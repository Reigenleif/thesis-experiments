import pandas as pd
import os
import json
from OCC.Core.gp import gp_Pnt, gp_Dir, gp_Ax2, gp_Vec
from OCC.Core.BRepBuilderAPI import BRepBuilderAPI_MakeEdge, BRepBuilderAPI_MakeWire, BRepBuilderAPI_MakeFace, BRepBuilderAPI_MakePolygon, BRepBuilderAPI_MakeSolid
from OCC.Core.BRepPrimAPI import BRepPrimAPI_MakePrism
from OCC.Core.TopoDS import TopoDS_Shape
from OCC.Display.SimpleGui import init_display
from OCC.Core.GC import GC_MakeCircle

# Load the first parquet file from the dataset directory
data_dir = os.path.join(os.path.dirname(__file__), 'DEEPCAD-Text2Json-Original', 'data')
parquet_file = os.path.join(data_dir, 'train-00000-of-00003.parquet')

df = pd.read_parquet(parquet_file)
print(df.head())

def render_cad_from_json(cad_json):
	# Parse the JSON string if needed
	if isinstance(cad_json, str):
		cad = json.loads(cad_json)
	else:
		cad = cad_json

	part = list(cad['parts'].values())[0]
	sketch = part['sketch']
	extrusion = part['extrusion']
	scale = extrusion.get('sketch_scale', 1.0)
	depth = extrusion.get('extrude_depth_towards_normal', 0.01)

	wires = []
	# Parse faces/loops/lines/circles
	for face in sketch.values():
		for loop in face.values():
			polygon = BRepBuilderAPI_MakePolygon()
			for entity_name, entity in loop.items():
				if entity_name.startswith('line'):
					sp = entity['Start Point']
					ep = entity['End Point']
					sp = [scale * float(x) for x in sp]
					ep = [scale * float(x) for x in ep]
					polygon.Add(gp_Pnt(sp[0], sp[1], 0))
					polygon.Add(gp_Pnt(ep[0], ep[1], 0))
				elif entity_name.startswith('circle'):
					center = [scale * float(x) for x in entity['Center']]
					radius = scale * float(entity['Radius'])
					circ_geom = GC_MakeCircle(gp_Pnt(center[0], center[1], 0), radius).Value()
					circ_edge = BRepBuilderAPI_MakeEdge(circ_geom).Edge()
					wires.append(BRepBuilderAPI_MakeWire(circ_edge).Wire())
			if polygon.NbPoints() > 2:
				wires.append(polygon.Wire())

	# Make face from wires
	if wires:
		face = BRepBuilderAPI_MakeFace(wires[0])
		# Extrude face
		vec = gp_Vec(0, 0, depth)
		shape = BRepPrimAPI_MakePrism(face.Face(), vec).Shape()
		return shape
	return None

def display_shapes(shapes):
	display, start_display, add_menu, add_function_to_menu = init_display()
	for shape in shapes:
		if shape:
			display.DisplayShape(shape, update=True)
	start_display()

# Render the first 5 CAD sequences
shapes = []
for idx, row in df.head().iterrows():
	cad_json = row['output']
	shape = render_cad_from_json(cad_json)
	shapes.append(shape)

display_shapes(shapes)
