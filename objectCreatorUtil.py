import maya.cmds as cmds

def createSelectedObject(name,selectedObj):
	#print("yo Cube")	
	object_dict = {
		"cube": createCube,
		"cone": createCone,
		"sphere": createSphere,
		"torus": createTorus
	}
	object_dict[selectedObj](name)

def createCube(name):
		print("yo Cube")
		cmds.polyCube(n=name)

def createCone(name):
		print("yo Cone")
		cmds.polyCone(n=name)
	
def createSphere(name):
		print("yo Sphere")
		cmds.polySphere(n=name)
	
def createTorus(name):
		print("yo Torus")
		cmds.polyTorus(n=name)
