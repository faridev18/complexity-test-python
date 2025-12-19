# 1. Lancer le code
python main.py

# 2. Analyse McCabe détaillée
radon cc main.py -s -a

# 3. Analyse Pylint
pylint main.py --reports=y

pylint main.py --load-plugins=pylint.extensions.mccabe


# 4. Profilage avec cProfile
python -m cProfile -o results.prof main.py

# 5. Visualiser avec snakeviz (après avoir généré .prof)
snakeviz results.prof

# 6. Analyse mémoire
python -m memory_profiler main.py

