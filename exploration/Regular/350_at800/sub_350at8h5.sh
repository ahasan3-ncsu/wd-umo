#!/bin/bash
#SBATCH -J "350at8h5"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.350at8h5 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.350at8h5

printf "\nJob finished!\n"
date
