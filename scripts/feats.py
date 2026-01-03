#!/usr/bin/python3
import os
import sys

base = "Parts/"
files = [
	["originFeats.csv", 1,"origins"],
	["hybridFeats.csv", 0,"hybrids"],
	["allFeats.csv", 2,"allFeats"]
]

output = ""
for file in files:
	output += f"\\def\\{file[2]}{{\n"
	with open(base + file[0]) as f:
		for line in f:
			
			cols = line.rstrip().split(',')
			if len(cols) > 0:
				entry = cols[1+file[1]]
				title = cols[0]

				for q in range(2+file[1],len(cols)):
					entry += "," + cols[q]
				entry = entry.replace("\"","")

				ticker = ""
				bonus=""
				if file[1] > 0:
					e = cols[file[1]]
					if len(e) > 0:
						ticker = f"[{e}]"
					if file[1] == 2:
						if len(cols[2]):
							bonus = f"\\bonus{{{cols[2]}}} "

				mod= f"\t\\feat{ticker}{{{title}}}{{{bonus}{entry}}}\n"
				if len(title) > 0:
					output += mod
	output += f"}}"

outputFile = "Parts/feats.tex"
f = open(outputFile,"w")
f.write(output)
f.close()



