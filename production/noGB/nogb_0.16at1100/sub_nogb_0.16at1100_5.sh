#!/bin/bash
#PBS -N nogb_0.16at1100_5
#PBS -l select=6:ncpus=48:mpiprocs=48
#PBS -l walltime=6:00:00
#PBS -j oe
#PBS -P mmm

cd $PBS_O_WORKDIR
echo $PBS_NODEFILE
module load lammps/7jan22

date
pwd
printf "\n[[ in.nogb_0.16at1100_5 ]]\n\n"

mpirun lmp -i in.nogb_0.16at1100_5

printf "\nJob finished!\n"
date
