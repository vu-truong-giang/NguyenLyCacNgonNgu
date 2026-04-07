fun f (x : int ref) = (x := !x+1;  !x);

val y = ref 0;

f(y) + !y;
!y