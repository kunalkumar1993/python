import pandas as pd
import numpy as np
import random
import matplotlib.pyplot as pt
random.seed(101)

names= ['Arav Patel', 'Sophia Smith', 'Liam Johnson', 'Saanvi Gupta', 'Olivia Brown', 'Indiana Johns', 'Rohan Sharma', 'James watson']

genders= ['Male', 'Female','Male','Female','Female','Male','Male','Male']

ages =[random.randint(21,25)for _ in range(8)]
makrs =[random.randint(60,95) for _ in range(8)]
subjects=random.choices(['python', 'statistics','Generative AI'],k=8)

df= pd.DataFrame({'Name':names, 'age':ages, 'Marks':makrs, 'subjects':subjects})

df
pt.figure(figsize=(6,4))
pt.bar(df['Name'],df['Marks'],color='brown',
    edgecolor='red',
    linewidth=1.5,
    width=0.6)
pt.xlabel('Student Name')
pt.ylabel('Marks')
pt.title('Student Marks analysis')
pt.xticks(rotation=45)
pt.tight_layout()
pt.savefig("student_marks.png")
pt.show()