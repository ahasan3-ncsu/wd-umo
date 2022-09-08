#!/bin/bash
#SBATCH -J "pMo_150at600_4"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.pMo_150at600_4 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.pMo_150at600_4

printf "\nJob finished!\n"
date
