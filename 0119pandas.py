import pandas as pd
import numpy as np

dict_data = {"a" : 1, "b" : 2, "c" : 3}
series_data = pd.Series(dict_data)
print(type(dict_data))
print(series_data)


list_data = ["2026-1-19", 3.14, "abc", 1557, True]
series_data = pd.Series(list_data)
print(type(series_data))
print(series_data)

dict_data = {"c0" : [1, 2, 3], "c1" : [4, 5, 6], "c2" : [7, 8, 9], "c3" : [10, 11, 12], "c4" : [13, 14, 15]}

# data frame으로 만들어주기

df = pd.DataFrame(dict_data)
print(type(df))
print(df)

# pandas 데이터내용 확인
# .head() : 데이터 상단의 5개 행 출력
# .tail() : 데이터 하단 5개 행 출력 ()안에 숫자 넣을 수 있다.
# .shape() : (행, 열) 크기 확인
# .info() : 데이터에 대한 전반적인 정보 제공
    # 행과 열의 크기
    # column 이름
    # column별 결측치
    # column별 data type
# .type() : 데이터 타입 확인

# 파일 불러오기
    # 형식      읽기      쓰기
    # csv   read_csv    to_csv
    # excel read_excel  to_excel
    # JSON  read_json   to_json
    # html  read_html   to_html
    # ./ : 내가 있는 기준으로 하위 폴더로 이동한다 ---- ./data/titanic = pd.read_csv(".")
    # ../ : 내가 있는 기준으로 상위 폴더로 이동한다 ../../../

# titanic = pd.read_csv("titanic.csv")
titanic = pd.read_excel(r"C:/dev/20260119/20260119/titanic.xls")

print(titanic)
print(titanic.columns)
print(titanic.head())
print(titanic.tail(10))
print(titanic.shape)
print(titanic.info())

# print(type(titanic))

# pandas에서 특정 열을 선택
# 열을 1개 선택 = Series 객체 반환
# 데이터 프레임의 열 데이터 1개만 선택할 때 2가지 방식.
# 1) 대괄호[] 안에 열 이름을 따옴표로 함께 입력한다.
# 2) 도트(dot .) 다음에 열 이름 입력.
# 열 n개 선택 = DataFrame 객체 반환
# DataFrame의 열 data n개를 선택할 때에는 1방식
# 이중대괄호[[]] 열 이름을 따옴표로 함께 입력
# *** 만약 열 1개를 DataFrame객체로 추출하려면 [[]] 사용 가능

names = titanic["Name"]
print(names.head())
names = titanic.Name
print(names.head())
print(type(names))
print(names.shape)

double_columns = titanic[["sex", "age"]]
print(double_columns.head())
print(type(double_columns))
print(double_columns.shape)

# pandas 데이터 필터링

# 1. boolean 인덱싱 True값을 지닌 행만 추출
# 2. .isin() 각각의 요소가 DataFrame 혹은 Series에 존재 하는지 파악한 후 True/False
# 3. .isna() 결측 값은 True, 그 외에는 False
# 4. .notna() 결측값은 False 그 외에는 True


above35 = double_columns[double_columns["age"]>=35] # print(double_columns["age"]>=35)가 길기에 문자로 만들어준다

print(above35.head()) # True값이 있는 행만 추출
