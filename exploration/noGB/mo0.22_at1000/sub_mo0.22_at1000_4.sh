#!/bin/bash
#SBATCH -J "mo0.22_at1000_4"
#SBATCH -N 1
#SBATCH -n 64

date
pwd
printf "\n[[ in.mo0.22_at1000_4 ]]\n\n"

mpirun /home/ahasan3/miniconda3/bin/lmp_mpi -i in.mo0.22_at1000_4

printf "\nJob finished!\n"
date
