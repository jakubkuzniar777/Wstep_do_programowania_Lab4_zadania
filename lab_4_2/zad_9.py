import keyword
import math

for obiekt in [math, tuple, keyword]:
    funkcje = [nazwa for nazwa in dir(obiekt)
               if not nazwa.startswith("_") and callable(getattr(obiekt, nazwa))]
    print(f"\n{obiekt.__name__}:")
    print(funkcje)
