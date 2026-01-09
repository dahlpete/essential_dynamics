import numpy as np
import pdb_format as pdbf

def write_mean_coords(mean_coords):

	pdbIN = open('myprot_reference.pdb','r')
	pdblines = pdbIN.readlines()
	num_atoms = 0
	for line in pdblines:
		values = line.split()
		if values[0] == 'ATOM':
			num_atoms += 1
	
	filename = "mean_atoms.pdb"
	trajOUT = open(filename,'w')
	print('CRYST1    0.000    0.000    0.000  90.00  90.00  90.00 P 1',file=trajOUT)

	atom_index = 0
	atom = 1
	pdb_line = 0
	line = pdblines[pdb_line]
	values = line.split()
	if values[0] == 'ATOM':
		[avg_x,avg_y,avg_z] = mean_coords[atom_index]
		new_x = avg_x
		new_y = avg_y
		new_z = avg_z
		
		values[6] = str(round(new_x,3)); values[7] = str(round(new_y,3)); values[8] = str(round(new_z,3))
		output_string = pdbf.pdb_format(values)
		print(output_string,file=trajOUT)
		
		atom_index += 1
		atom += 1
	pdb_line += 1

	if atom % num_atoms == 0:
		step += 1
		atom = 1
		atom_index = 0
		pdb_line = 0
		print('END',file=trajOUT)

