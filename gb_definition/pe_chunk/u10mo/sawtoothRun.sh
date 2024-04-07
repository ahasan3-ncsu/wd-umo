#!/bin/bash
#PBS -N GRAIN
#PBS -l select=6:ncpus=48:mpiprocs=48:ompthreads=1
#PBS -l walltime=0:30:00
#PBS -j oe
#PBS -P mmm

cd $PBS_O_WORKDIR
echo $PBS_NODEFILE
module load openmpi/4.1.5_ucx1.14.1

date
pwd
printf "\n[[ in.GRAIN ]]\n\n"

mpirun /home/hasaatmj/builds/lammps/build/lmp -i in.GRAIN

printf "\nJob finished!\n"
date
