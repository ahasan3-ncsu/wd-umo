#!/bin/bash
#SBATCH -J "190Norm3"
#SBATCH -N 1
#SBATCH -n 64
#SBATCH --exclude node0[14-58]
#SBATCH -A beeler

date
pwd
printf "\n[[ in.190Norm3 ]]\n\n"

mpirun /home/ahasan3/bin/lmp -i in.190Norm3

printf "\nJob finished!\n"
date
