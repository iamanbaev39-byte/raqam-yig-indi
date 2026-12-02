# raqam-yig-indi
class Raqam_yigindi:
    def __init__(self, son: int):
        self.raqamlar = [int(belgi) for belgi in str(abs(son))]

    def hisobla(self) -> dict:
        yigindi = sum(self.raqamlar)
        eng_katta = max(self.raqamlar)
        eng_kichik = min(self.raqamlar)
        return {
            "yigindi": yigindi,
            "eng_katta": eng_katta,
            "eng_kichik": eng_kichik,
        }


tahlil = Raqam_yigindi(int(input("Son kiriting: ")))
natija = tahlil.hisobla()
print(
    f"Yig'indi: {natija['yigindi']}, "
    f"Eng katta raqam: {natija['eng_katta']}, "
    f"Eng kichik raqam: {natija['eng_kichik']}"
)
