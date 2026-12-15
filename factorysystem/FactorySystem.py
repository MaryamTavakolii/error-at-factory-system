









from foroshe_mahsol import forosh
from gozareshe_rozane import grozane

from mojodi_anbarr import manbar
from tolid_mahsol import tolid


mojodi_anbar=[]
tolide_kol=[]
hazine_tolid=50
gheymate_forosh=80
gheymate_tolid=[]
daramde_kol=[]
forosh_kol=[]
tolide_rozane=[]
foroshe_rozane=[]

while True:
    menu_factory=input("1.tolide mahsol\n2.foroshe mahsol\n3.baresi mojodi anbar\n4.mohasebe daramad\n5.mohasebe hazine tolid\n6.gozareshe rozane\n7.exit\n")
    match menu_factory:
        case"1":
            tedad_mahsole_tolidi=int(input("tedad mahsole tolidi ra vared konid:"))
            tolid(tedad=tedad_mahsole_tolidi,anbar=mojodi_anbar,kol=tolide_kol,mablaghtolid=gheymate_tolid,trozane=tolide_rozane,htolid=hazine_tolid)

        case"2":
            tedad_mahsole_foroshi=int(input("tedad mahsol foroshi ra vared konid:"))
            forosh(tedad=tedad_mahsole_foroshi,anbar=mojodi_anbar,kol=forosh_kol,daramad=daramde_kol,qforosh=gheymate_forosh,frozane=foroshe_rozane)
        case"3":
           manbar(anbar=mojodi_anbar)
    

        case"4":
            print("-----daramade kol-----")
            print(daramde_kol)

        case"5":
            print("----hazine tolid----")
            print(gheymate_tolid)

        case"6":
            print("-----gozareshe rozane------")
            grozane(trozane=tolide_rozane,frozane=foroshe_rozane)


        case"7":
            print("khidafezzz!")
            break