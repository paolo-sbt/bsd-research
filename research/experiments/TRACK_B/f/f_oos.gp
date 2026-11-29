\\ Track B (f), out-of-sample extension of F1/F3 (rank 1, 2000 <= N < 10^4). Usage (cwd bsd-research):
\\   read("research/experiments/TRACK_B/f/f_oos.gp"); runoos(infile,outfile,tmax_s)
\\ One class per call of run1 (same code and line formats as T1); an error in one class (for instance a
\\ stack overflow in msfromell) is recorded as an "X error" line and the run continues. The input file is in
\\ a bit-reversed order of the stratified sample, so every prefix of it is spread over the conductor range.
read("research/experiments/TRACK_B/f/f_rank1.gp");
runoos(infile,outfile,tmax)=
{ my(n=#readvec(infile),t0=getwalltime());
  for(i=1,n,
    if((getwalltime()-t0)/1000.>tmax, break);
    iferr(run1(infile,i,i,[5,7,11,13],outfile,10^6), err, write(outfile,"X error ",i," ",errname(err)))) }
