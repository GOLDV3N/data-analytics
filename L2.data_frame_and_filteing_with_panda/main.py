import pandas as pd
data={
"Name":["Aarav","Priya","Rohan","Sneha","Kiran"],                                       
"Math":[87,45,72,91,38],                       
"Science":[78,52,68,88,41],
"English":[82,61,74,85,55],
"History":[75,58,65,80,42],
"Cs":[91,48,80,94,35]
}

df=pd.DataFrame(data)
subjects=["Math","Science","English","History","Cs"]
df["Total"]=df[subjects].sum(axis=1)
df["Average"]=df["Total"]/5
def assign_grade(avg):
    if avg>=90:
        return "A+"
    if avg>=80:
        return "A"
    if avg>=70:
        return "B"
    if avg>=60:
        return "C"
    if avg>=50:
        return "D"
    else:
        return "E"
df["Grade"]=df["Average"].apply(assign_grade)
df["Passed_All"]=df[subjects].min(axis=1)>=40
df["Status"]=df["Passed_All"].map({True:"Pass",False:"Fail"})
print("\nStudent Report Card")
print(df.to_string(index=False))
passed_df=df[df["Passed_All"]==True]
print("\nPassed students")
print(passed_df[["Name","Average","Grade"]])
top3=passed_df.sort_values("Average",ascending=False).head(3)
print("\nTop 3 students")
print(top3[["Name","Average","Grade"]])
