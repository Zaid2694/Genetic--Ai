text="""
Our Data Analyst course last for 6 months.
Our Data Analyst course last for 6 months.
Our Data Analyst course last for 6 months.
Students get access to all recorded classes.
Live classes from monday to fiday.
Refund request are accepted within 7 days ofd income.
Students muat completed all asssigmnets.
Eliable students recives minimum 3 interview opportunityes.

"""

lines=text.strip().split("\n")
chunks=[]

for i in range(0,len(lines),2):
    chunk=" ".join(lines[i:i+2])
    chunks.append(chunk)

for chunk in chunks:
    print("Chunks:")
    print(chunk)
    print()