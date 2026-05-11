import pymysql
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import joblib
import json



con = pymysql.connect(host='localhost', port=3306, user='root', password='123456', db='job')
df = pd.read_sql('select * from recru', con=con)


df = df.drop('id', axis=1)

# 对'location'和'education'列进行标签编码
label_encoder = LabelEncoder()
df['location'] = label_encoder.fit_transform(df['location'])
df['education'] = label_encoder.fit_transform(df['education'])
joblib.dump(label_encoder, 'label_encoder.pkl')


df['solfware'] = df['solfware'].apply(lambda x: len(x.replace('[', '').replace(']', '').split(',')))

# 分离特征和目标变量
X = df.drop('name', axis=1)  # 特征
y = df['name']  # 目标变量
print(y)

# 将目标变量进行标签编码，因为逻辑回归需要数值型目标
y_encoded = label_encoder.fit_transform(y)
dic = dict()
for i, j in zip(y_encoded, y.tolist()):
    if i not in dic:
        dic[i] = str(j).replace(',', ' ')

# 将字典保存为JSON文件
with open('data.json', 'w', encoding='utf-8') as json_file:
    json.dump(str(dic), json_file, ensure_ascii=False)


# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)

# 训练模型
model.fit(X_train, y_train)

joblib.dump(model, 'model.pkl')



