import numpy as np
import MDAnalysis as mda
import MDAnalysis.analysis.align as align
import MDAnalysis.analysis.pca as pca
import write_proj_traj as wpt
import csv

#---------------------------------------
# INPUTS
structure_file = 'myprot_reference_ox.psf'
dcd_trajectory = '../normal_mode_proj/heme_only_w_h.dcd'
#dcd_trajectory = 'test.dcd'
ref_coords = 'myprot_reference_ox.pdb'
#______________________________________


u = mda.Universe(structure_file,dcd_trajectory)

u.trajectory[0]
#reference = u.select_atoms('all')
#reference_pos = reference.positions

ref = mda.Universe(structure_file,ref_coords)
# align atoms to the reference structure
#align_sel = 'name FE CHA CHB CHC CHD C1A C2A C3A C4A C1B C2B C3B C4B C1C C2C C3C C4C C1D C2D C3D C4D NA NB NC ND'
align_sel = 'name CA'
aligned_atoms = align.AlignTraj(u,ref,select=align_sel,filename='aligned.dcd')
aligned_atoms.run()

u = mda.Universe(structure_file,'aligned.dcd')

heme_pca = pca.PCA(u,select='all',align=False)
heme_pca.run()

var = heme_pca.variance
cum_var = heme_pca.cumulated_variance
evectors = heme_pca.p_components

pca_space=heme_pca.transform(u.select_atoms('all'),n_components=len(var))

mean_atomgroup = heme_pca.mean_atoms
mean_atomgroup.write('mean_struc.pdb')
mean_coords = mean_atomgroup.positions

for i in range(1,21):
	wpt.write_proj_traj(mean_coords,evectors,i,100)


fileOUT = open('pca_variance.txt','w')
fileOUT2 = open('pca_cum_var.txt','w')
fileOUT3 = open('pca_proj.txt','w')
evecOUT = open('evectors.txt','w')
meanOUT = open('mean_coordinates.txt','w')

for i in range(len(var)):
	print(var[i],file=fileOUT)
	print(cum_var[i],file=fileOUT2)

fileOUT.close()
fileOUT2.close()

with evecOUT as f:
	csv_writer = csv.writer(f,delimiter = ' ')
	csv_writer.writerows(evectors)

evecOUT.close()

with fileOUT3 as f:
	csv_writer = csv.writer(f,delimiter = ' ')
	csv_writer.writerows(pca_space)

fileOUT3.close()

with meanOUT as f:
	csv_writer = csv.writer(f,delimiter = ' ')
	csv_writer.writerows(mean_coords)

meanOUT.close()
