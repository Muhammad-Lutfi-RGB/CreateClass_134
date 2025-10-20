class PersegiPanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def luas(self):
        return self.panjang * self.lebar
    
    def __str__(self):
        return f"Persegi Panjang, panjang {self.panjang} cm, dan lebar {self.lebar} cm"
    
try:
        Panjang_input = int(input("Masukkan panjang(cm): "))
        lebar_input = int (input("masukkan lebar(cm): "))

        pp = PersegiPanjang(Panjang_input, lebar_input)
        print("keliling:", pp.keliling(), "cm")
        print("luas:", pp.luas(), "cm²")

except ValueError:
        print("Input harus berupa angka.") 