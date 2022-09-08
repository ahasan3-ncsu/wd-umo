#!/bin/bash
#SBATCH -J "190Supp1"
#SBATCH -N 1
#SBATCH -n 32
#PBS -p gradq

date
pwd
printf "\n[[ in.190Supp1 ]]\n\n"

module --ignore-cache load MPICH/3.2.1-GCC-7.2.0-2.29
mpirun -np 32 /home/ahasan3/bin/lmp -i in.190Supp1

printf "\nJob finished!\n"
date
