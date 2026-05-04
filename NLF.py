def seq(Start_value,End_value,increasement):
	if Start_value<End_value:
		Seq=[int(Start_value)]
		d=int(Start_value)
		while True:
			d=d+int(increasement)
			if d < int(End_value):
				Seq.append(d)
			elif d > int(End_value):
				return Seq
			elif d == int(End_value):
				Seq.append(d)
				return Seq
	elif Start_value>End_value:
		Seq=[int(Start_value)]
		d=int(Start_value)
		while True:
			d=d-int(increasement)
			if d > int(End_value):
				Seq.append(d)
			elif d < int(End_value):
				return Seq
			elif d == int(End_value):
				Seq.append(d)
				return Seq
	else:
			return [0]

def lotsn(sample,times):
	list=[]
	c=0
	while c!=times:
		list.append(sample)
		c+=1
	return list

Thank = "Thank you for using Number List Functions"
print(Thank)
	