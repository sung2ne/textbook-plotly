import plotly.express as px

# 순차형 목록
print("순차형:")
print(dir(px.colors.sequential))

# 발산형 목록
print("\n발산형:")
print(dir(px.colors.diverging))

# 범주형 목록
print("\n범주형:")
print(dir(px.colors.qualitative))

# 특정 팔레트의 색상 코드 확인
print("\nViridis 색상:")
print(px.colors.sequential.Viridis)

print("\nD3 색상:")
print(px.colors.qualitative.D3)
