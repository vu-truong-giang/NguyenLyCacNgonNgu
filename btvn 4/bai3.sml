type 'a stack = 'a list

fun empty_stack () : 'a stack = []

fun push (x, s) = x :: s

fun pop [] = raise Empty
  | pop (x::s) = (x, s)


type tid = int
type 'a tstack = (tid * 'a stack) list

fun empty_tstacks () : 'a tstack = []
fun spawn (id, ts) =
    (id, empty_stack ()) :: ts
fun tpush (id, x, []) = raise Empty
  | tpush (id, x, (tid, s)::rest) =
        if id = tid then
            (tid, push (x, s)) :: rest
        else
            (tid, s) :: tpush (id, x, rest)

fun tpop (id, []) = raise Empty
  | tpop (id, (tid, s)::rest) =
        if id = tid then
            let
                val (x, s') = pop s
            in
                (x, (tid, s') :: rest)
            end
        else
            let
                val (x, rest') = tpop (id, rest)
            in
                (x, (tid, s) :: rest')
            end

val ts0 = empty_tstacks ();
val ts1 = spawn (1, ts0);
val ts2 = spawn (2, ts1);

val ts3 = tpush (1, 10, ts2);
val ts4 = tpush (1, 20, ts3);
val ts5 = tpush (2, 99, ts4);

val (x, ts6) = tpop (1, ts5);
(* x = 20 *)
