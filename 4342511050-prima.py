def is_prime(n):
    """
    Fungsi untuk memeriksa apakah suatu angka (n) adalah bilangan prima.
    Bilangan prima adalah bilangan yang lebih besar dari 1 dan 
    hanya memiliki dua pembagi positif: 1 dan dirinya sendiri.
    """
    if n <= 1:
        return False
    
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
            
    return True

print("=== Program Pengecek Bilangan Prima (2 sampai 50) ===")

for angka in range(2, 51):
    prima = is_prime(angka)
    
    if prima:
        status = "ADALAH bilangan Prima"
    else:
        status = "BUKAN bilangan Prima"
        
    print(f"{angka} {status}")