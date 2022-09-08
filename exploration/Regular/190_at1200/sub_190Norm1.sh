#!/bin/bash
#SBATCH -J "190Norm1"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH --exclude node0[14-58]
#SBATCH -A beeler

date
pwd
printf "\n[[ in.190Norm1 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.190Norm1

printf "\nJob finished!\n"
date
