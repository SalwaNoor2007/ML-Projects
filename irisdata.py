import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# 1. Tooti hui CSV ko parho - comma aur space dono ko alag karo
# sep=r'[,\s]+' ka matlab hai: comma ho ya space, usko alag column samjho
df = pd.read_csv('irisdata.csv', sep=r'[,\s]+', engine='python')
df.columns = df.columns.str.strip()
print("Shape:", df.shape)
print(df.head())
print(df.columns.tolist())

# 2. PREPROCESSING START
# a) Missing check
print("\nMissing:\n", df.isnull().sum())

# b) Numbers ko asli number banao
for col in ['SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# c) Ab missing bharo - ab kaam karega
df = df.fillna(df.mean(numeric_only=True))

# d) Duplicate hatado
print("Duplicate:", df.duplicated().sum())
df = df.drop_duplicates()

# e) Id hatado - bekar hai
df = df.drop(columns=['Id'])

# f) Species saaf karo
df['Species'] = df['Species'].astype(str).str.strip()
le = LabelEncoder()
df['Species'] = le.fit_transform(df['Species'])
print("Species:", list(le.classes_))

# 3. MODEL
X = df.drop(columns=['Species'])
y = df['Species']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = LogisticRegression()
model.fit(X_train, y_train)
pred = model.predict(X_test)

print("\nAccuracy:", accuracy_score(y_test, pred)*100, "%")
print(classification_report(y_test, pred, target_names=le.classes_))

# Clean file save karlo taake madam ko dikha sako
df.to_csv('iris_clean.csv', index=False)
print("iris_clean.csv ban gayi!")