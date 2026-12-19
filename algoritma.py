    import numpy as np

    def iteratif_naif(basis, n):
        count = 1
        
        for i in range(n):
            count *= basis
            
        return count

    def fast_power_iter(base, n):
        hasil = 1
        while n > 0:
            if n % 2 == 1:
                hasil *= base
            base *= base
            n //= 2
        return hasil

    def rekursif_naif(base, exp):
        if exp == 0:
            return 1

        return base * rekursif_naif(base, exp - 1)

    def rekursif_cepat(basis, n):
        
        if n == 0:
            return 1
        
        half = rekursif_cepat(basis, n // 2)
        
        return half * half if n % 2 == 0 else half * half * basis
