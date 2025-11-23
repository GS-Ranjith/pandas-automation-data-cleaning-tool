import pandas as pd

print("----> Data cleaner tool using pandas<----")

while True :
    
    file_name= input('enter a file name with this extension [.csv,.xlxs,.txt]:')
    if file_name.lower().endswith('.csv') or file_name.lower().endswith('.xlxs')or file_name.lower().endswith('.txt') :
        break
    else :
        print('only [.csv,.xlxs,.txt] files are allowed enter a file name with \'[.csv,.xlxs,.txt]\'extension')

if file_name.lower().endswith('.csv'):
    try:
        df=pd.read_csv(file_name)
        print("\nfile loaded successfully\n")
    except:
        print("file not found ! please check the file name and try again")
        exit()

elif file_name.lower().endswith('.xlxs'):
    try:
        df=pd.read_excel(file_name)
        print("\nfile loaded successfully\n")
    except:
        print("file not found ! please check the file name and try again")
        exit()
elif file_name.lower().endswith('.txt'):
    try:
        df=pd.read_table(file_name)
        print("\nfile loaded successfully\n")
    except:
        print("file not found ! please check the file name and try again")
        exit()

print("---------->  Dataset overview  <----------")
print(df.head())
print("\nshape of data:",df.shape)
print("\ncolumn info:",df.info())

df = df.drop_duplicates()
print("\nRemoved duplicates")

df.columns = df.columns.str.strip()

df = df.apply(lambda x : x.str.lower() if x.dtype == "object" else x)

print("\n This are the Missing values before cleaning\n",df.isnull().sum())


for i in df.columns:
    print("""
        Choose a method to handle missing values:
        1. Mean
        2. Median
        3. Mode
        4. Forward Fill
        5. Backward Fill
        6. unknown to fill
        7. 0 to fill 
        8. no changes
          """)

    print("column name:\n",i,"\ndatatype:\n",df[i].dtype,"\n no.of null values:",df[i].isnull().sum())

    choice = int(input("Enter your choice (1-8): "))
    
    if choice >0 and choice <9:

        if choice == 1:
          df = df[i].fillna(df[i].mean(numeric_only=True))
          print("Missing values replaced with mean.")
        elif choice == 2:
           df = df[i].fillna(df[i].median(numeric_only=True))
           print("Missing values replaced with median.")
        elif choice == 3:
            df = df[i].fillna(df[i].mode().iloc[0])
            print("Missing values replaced with mode.")
        elif choice == 4:
            df = df[i].fillna(method="ffill")
            print("Forward fill applied.")
        elif choice == 5:
            df = df[i].fillna(method="bfill")
            print("Backward fill applied.")
        elif choice == 6:
           df= df[i].fillna('unknown')
           print("Missing values replaced with unknown")
        elif choice == 7:
           df= df[i].fillna(0)
           print("Missing values replaced with 0")
        elif choice == 8:
           pass
    else:
        print("Invalid choice. the number should be (1-8) to do the changes.")


output_file = "cleaned_" + file_name

df.to_csv(output_file,index=False)
print(f"\ncleaned file saved as : {output_file}")


        
