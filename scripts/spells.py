#!/usr/bin/python3
import os
import sys
import pandas as pd

def make_ordinal(n):
    n = int(n)
    if 11 <= (n % 100) <= 13:
        suffix = 'th'
    else:
        suffix = ['th', 'st', 'nd', 'rd', 'th'][min(n % 10, 4)]
    return str(n) + suffix

def format_list(array):
	q = ""
	for l in range(len(array)):
		include = False
		for s in range(len(schools)):
			if len(array[l][s]) > 0:
				include = True
		
		if include:
			if l == 0:
				header= "Cantrips"
			else:
				header = make_ordinal(l) + " Level Spells"
			w = f"\\spellLevel{{{header}}}{{\n"

			for s in range(len(schools)):
				if len(array[l][s]) > 0:
					w += f"\\spellSchool{{School of {schools[s]}}}{{\n"
					w+= array[l][s] + f"}}\n"
		
			q+= w +"}"
	return q
file = "Parts/Spells/AllSpells.xlsx"

df = pd.read_excel(file)
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

df.columns = [c.replace(' ', '_') for c in df.columns]

# df = df.iloc[:10]
# print(df)
lists = ["Artificer","Bard","Cleric","Druid","Paladin","Ranger","Sorcerer","Warlock","Wizard"]
schools = ["Abjuration","Conjuration","Divination","Enchantment","Evocation","Illusion","Necromancy","Transmutation"]
empty = [""] * len(schools)

classArrays = []
outArray = []
for q in range(10):
	outArray.append(empty.copy())

for q in range(len(lists)):
	s = [""]
	a = []
	for q in range(10):
		a.append(empty.copy())
	classArrays.append(a)

modified = ""
for index, row in df.iterrows():
    # print(row.Name, row.Level)
	
	s = f"\\spellEntry{{{row.Name}}}"
	if int(row.Level) == 0:
		s += f"{{{row.School} Cantrip}}" 
	else:
		s += f"{{{make_ordinal(int(row.Level))} level {row.School}}}"

	# print(row)
	casting = row.Casting_Time
	if row.Ritual == "Y":
		casting += " (or as Ritual)"
	components = ""
	# print(row.Materials)
	if row.Verbal == "Y":
		components += "V"
	if row.Somatic == "Y":
		components += "S"
	if row.Material == "Y":
		components += "M"
		if type(row.Materials) is str and len(row.Materials) > 0:
			if " worth" in row.Materials  or "consumed" in row.Materials.lower():
				mat = f"{row.Materials}"
				if mat[0] !="(":
					mat = "(" + mat
				if mat[-1]!=")":
					mat += ")"
				components += f" \\textit{{\\scriptsize {mat}}}"

	# print(components)
	duration = row.Duration
	if row.Concentration == "Y":
		duration += " (Concentration)"

	classInclusion = ""
	first = True
	for className in lists:
		if type(row[className]) is str:
			if first:
				first = False
			else:
				classInclusion += ", "
			classInclusion += className

	s+= f"{{{casting}}}{{{row.Range}}}{{{components}}}{{{duration}}}{{{row.Details}}}{{{classInclusion}}}"


	school = schools.index(row.School)
	l = int(row.Level)
	outArray[l][school] = outArray[l][school] + s + "\n"
	for className in lists:
		if type(row[className]) is str:
			cInd = lists.index(className)
			classArrays[cInd][l][school] += s + "\n"

	if type(row.Modified) is str and len(row.Modified) > 0:
		modified += f"\\subsubsection{{{row.Name}}} {row.Modified} \n"

f = open("Parts/Spells/spellList.tex","w")
f.write(format_list(outArray))
modifText = "\\def\\modified{\\chapter{Spells with Differences} The following spells have been modified from the way that they appear in the original books.\n" + modified +"}"
f.write(modifText)
f.close()

f = open("Parts/Spells/classSpellLists.tex","w")
i = 0
for c in lists:
	wrapper = f"\\def\\{c}SpellList{{{format_list(classArrays[i])}}}\n"
	i+=1
	f.write(wrapper)
f.close()

f = open("Parts/Spells/allspells/test.tex")