type 'a stack = 'a list

fun empty_stack () : 'a stack = []

fun push (x, s) = x :: s

fun pop [] = raise Empty
  | pop (x::s) = (x, s)


fun rev_stack l =
    let
        (* bước 1: push hết vào stack *)
        fun push_all ([], s) = s
          | push_all (h::t, s) = push_all (t, push (h, s))

        (* bước 2: pop stack ra list *)
        fun pop_all [] = []
          | pop_all s =
                let
                    val (x, s') = pop s
                in
                    x :: pop_all s'
                end

        val stack = push_all (l, empty_stack ())
    in
        pop_all stack
    end

(* test *)
rev_stack [1,2,3,4];
(* [4,3,2,1] *)
