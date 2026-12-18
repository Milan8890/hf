## 1. Applikáció
Egy egyszerű 2 rétegő alkalmazás, ami egy weblapon ad leehtőséget a szerveren futó python applikáció egyes funkcióival való interaktálásra

- nginx:
    - statiksu weboldal 3 gombbal, message, info, compute
        - message: egyszerű üzenet a backend-től
        - info: backend adatai
        - compute: elindít egy CPU intenzív feladatot a backend-en
        - 31111 portot használ
- python:
    - 2 módban működik a backend
        - server: flask app ami Get requesteket fogad és azokra ad válaszokat
        - load-generator: a server verziójának generál feladatokat

## 2 Diagram
Diagram a tests.pdf-ben

## 3 python image létrehozása
A python image-t ezzel lehet build-elni:
docker build -t <NÉV>:1.0 .
Viszont docker hub-ra fel van töltve 2 verzió: "mimi8890/python-homework" néven 1.0 és 2.0 verziókkal

## 4 k8s deploy
Ha helm nélkül akarjuk elindítani a podokat, parancsadl:
    helm template lpdc71app ./helm/webapp --namespace lpdc71
megkapjuk a yaml fájlokat a template mappából amikbe
bele vannak helyettesítve:
    - values.yaml értékei
    - nginx conf és html
    - namespace hozzáadva
Majd ezeket kigyűjtve helm nélkül is elindíthatóak 

## 5 Load generation
A python backend alternatív futása, amikor APP_MODE=load-generator
3 állítható változója van, amiket a values.yaml-ben lehet módosítani:
- requestInterval: 2 hívás közötti idő
- computeDuration: maximum idő amit az app egy számítással tölt
- concurrentRequests: hány egyszerre elküldendő hívás legyen

## 6 Resources
Alap beállítás szerint 
- python:
    - requests:
        - cpu: 100m
        - memory: 128Mi
    - limits:
        - cpu: 500m
        - memory: 256Mi
- nginx:
    - requests:
        - cpu: 50m
        - memory: 64Mi
    - limits:
        - cpu: 250m
        - memory: 128Mi
- load generator:
    - requests:
        - cpu: 50m
        - memory: 64Mi
    - limits:
        - cpu: 200m
        - memory: 128Mi

Állítani lehet values.yaml-ben

## 7 HPA
HPA konfugurálva van, hogy a python-backend-ből 2-5 közötti szám legyen, terheléssel skálázva

## 8 Fault tolerance
Ha nem mnegfelelő mennyiségű pod létrejön vagy kitörlődik, akkor automatikusan koorigálva van
- Nginx: 1db
- Python backend: 2-5 között
- Load generator: 1db

## 9 Helm
### Indítás:
./deploy.sh futtatásával indítható el:
- ellenőrzi, hogy helm installlálva van-e, ha igen akkor elindítja az összes podot.
    - NAMESPACE állítható benne, hogy megadjuk a névteret ahol fognak létrejönni
    - RELEASE a helm által elindított app neve

### Update:
Szintén a ./deploy.sh-t futtatva frissül az applikáció.
Podokat lehet, hogy ujra kell indítani ha automatikusan nem terminálódnak, hogy az újak felcseréljék

### Leállítás:
helm uninstall RELEASE -n NAMESPACE parancsal állítható le, behelyettesítve a release nevét és névteret

## 10 Tests
Minden teszt és az előző 9 pont jobban kifejtve a tests.pdf -ben találhatóak