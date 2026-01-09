import numpy as np

def pdb_format(value_list):
	one_space = ' '
	two_space = '  '
	three_space = '   '
	four_space = '    '
	five_space = '     '
	six_space = '      '
	seven_space = '       '

	list_length = len(value_list)
	string_lengths = np.zeros(list_length)
	for i in range(list_length):
		string_lengths[i] = len(value_list[i])

	line_out = value_list[0]
	net_length = 11 - (string_lengths[0] + string_lengths[1])
	if net_length == 1:
		line_out += one_space
	elif net_length == 2:
		line_out += two_space
	elif net_length == 3:
		line_out += three_space
	elif net_length == 4:
		line_out += four_space
	elif net_length == 5:
		line_out += five_space
	elif net_length == 6:
		line_out += six_space

	line_out += value_list[1] + two_space + value_list[2]
	net_length = 7 - (string_lengths[2] + string_lengths[3])
	if net_length == 1:
		line_out += one_space
	elif net_length == 2:
		line_out += two_space

	line_out += value_list[3] + one_space + value_list[4] + one_space + value_list[5]
	
	net_length = 30 - len(line_out)
	if net_length == 1:
		line_out += one_space
	elif net_length == 2:
		line_out += two_space
	elif net_length == 3:
		line_out += three_space
	elif net_length == 4:
		line_out += four_space
	elif net_length == 5:
		line_out += five_space
	elif net_length == 6:
		line_out += six_space
	elif net_length == 7:
		line_out += seven_space
	
	line_out += value_list[6]
	
	net_length = 38 - len(line_out)
	if net_length == 1:
		line_out += one_space
	elif net_length == 2:
		line_out += two_space
	elif net_length == 3:
		line_out += three_space
	elif net_length == 4:
		line_out += four_space
	elif net_length == 5:
		line_out += five_space
        
	line_out += value_list[7]

	net_length = 46 - len(line_out)
	if net_length == 1:
		line_out += one_space
	elif net_length == 2:
		line_out += two_space
	elif net_length == 3:
		line_out += three_space
	elif net_length == 4:
		line_out += four_space
	elif net_length == 5:
		line_out += five_space

	line_out += value_list[8]

	net_length = 54 - len(line_out)
	if net_length == 1:      
		line_out += one_space
	elif net_length == 2:
		line_out += two_space
	elif net_length == 3:
		line_out += three_space
	elif net_length == 4:
		line_out += four_space
	elif net_length == 5:
		line_out += five_space

	line_out += value_list[9] + two_space + value_list[10]

	return line_out
