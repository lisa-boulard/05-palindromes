#### Fonction secondaire


def ispalindrome(p):
    p=p.replace('é','e')
    p=p.replace('à','a')
    p=p.replace('è','e')
    p=p.replace('ù','u')
    p=p.replace('ë','e')
    p=p.replace('ü','u')
    p=p.replace('ï','i')
    p=p.replace('ö','o')
    p=p.replace('ä','a')
    p=p.replace('â','a')
    p=p.replace('ê','e')
    p=p.replace('ô','o')
    p=p.replace('û','u')
    p=p.replace('ç','c')
    p=p.replace(' ','')
    p=p.replace(',','')
    p=p.replace('.','')
    p=p.replace('!','')
    p=p.replace('?','')
    p=p.replace('-','')
    p=p.replace('_','')
    p=p.replace("'",'')
    p=p.replace('"','')
    p=p.replace('(','')
    p=p.replace(')','')
    p=p.replace(':','')
    p=p.replace(';','')
    p=p.replace('/','')
    p=p.replace('\\','')
    p=p.replace('É','e')
    p=p.replace('À','a')
    p=p.replace('È','e')
    p=p.replace('Ù','u')
    p=p.replace('É','e')
    p=p.replace('À','a')
    p=p.replace('È','e')
    p=p.replace('Ù','u')
    p=p.replace('L','l')
    p=p.lower()
    for i in range (len(p)//2):
        if p[i] != p[-i-1]:
            return False
    print('est un palindrome')
    return True

#### Fonction principale


def main():

    # vos appels à la fonction secondaire ici

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()