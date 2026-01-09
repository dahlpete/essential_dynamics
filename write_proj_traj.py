import numpy as np
import pdb_format as pdbf

def write_proj_traj(mean_coords,e_vectors,mode,nframes):

	pdbIN = open('mean_struc.pdb','r')
	pdblines = pdbIN.readlines()
	num_atoms = 0
	for line in pdblines:
		values = line.split()
		if values[0] == 'ATOM':
			num_atoms += 1
	
	filename = "heme_traj_em%s.pdb" % mode
	trajOUT = open(filename,'w')
	print('CRYST1    0.000    0.000    0.000  90.00  90.00  90.00 P 1',file=trajOUT)

	amplitude = 10
	invsteps = 1.0 / nframes
	index = mode - 1
	
	step = 1
	atom_index = 0
	e_vector_index = 0
	atom = 1
	pdb_line = 0
	while step < nframes:
		line = pdblines[pdb_line]
		#print(line)
		values = line.split()
		if values[0] == 'ATOM':
			[avg_x,avg_y,avg_z] = mean_coords[atom_index]
			new_x = avg_x + e_vectors[atom_index*3,index] * amplitude * np.sin(step*2*np.pi*invsteps)
			new_y = avg_y + e_vectors[atom_index*3+1,index] * amplitude * np.sin(step*2*np.pi*invsteps)
			new_z = avg_z + e_vectors[atom_index*3+2,index] * amplitude * np.sin(step*2*np.pi*invsteps)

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

