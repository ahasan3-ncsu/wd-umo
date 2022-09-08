#!/bin/bash
#SBATCH -J "120at8h1"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.120at8h1 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.120at8h1

printf "\nJob finished!\n"
date
