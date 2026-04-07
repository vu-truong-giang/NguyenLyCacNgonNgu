datatype 'v stree = 
    Empty
    | Node of int * 'v * 'v stree * 'v stree

fun put(key:int , value:'v) Empty = 
    Node(key , value , Empty , Empty)
    | put(key , value) Node(k,v,left , right) =
    if key < k then :
        Node(k , v , put(key , value) left , right)
    else if key > k then 
        Node(k , v , left , put(key , value) right)
    else 
        Node(k , value , left , right)

fun get(key:int) Empty = NONE
    | get key (Node (k,v,left,right)) = 
        if key = k then 
            SOME v
        else if key < k then 
            get key left
        else 
            get key right

(*test*)
val st0 = Empty;

val st1 = put (10, "ten") st0;
val st2 = put (5, "five") st1;
val st3 = put (20, "twenty") st2;
val st4 = put (10, "TEN") st3;   (* overwrite *)

get 5 st4;     (* SOME "five" *)
get 10 st4;    (* SOME "TEN" *)
get 7 st4;     (* NONE *)
