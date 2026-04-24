# Sony Iman Kurnia
# 552010125017
# 24 - April - 2026

n = int(input("Masukkan nilai n: "))
count = 0

for i in range(n):
    print(f"\nIterasi luar ke-{i+1}")
    
    count += 1
    print(f"  count = {count} (dari loop luar)")
    
    for j in range(n):
        count += 1
        print(f"  Iterasi dalam ke-{j+1}, count = {count}")

print("\nJumlah iterasi:", count)