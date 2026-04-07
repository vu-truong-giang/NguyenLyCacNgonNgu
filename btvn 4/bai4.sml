(* ============================= *)
(* Parking lot - Producer Consumer *)
(* ============================= *)

val capacity = 3

val cars_in_lot = ref 0

(* semaphore kiểu đếm *)
val mutex = ref 1
val empty = ref capacity
val full  = ref 0

fun wait s =
    while !s <= 0 do ()
    before s := !s - 1

fun signal s =
    s := !s + 1

(* Xe vào bãi *)
fun produce () =
    let
        val _ = wait empty
        val _ = wait mutex
        val _ = cars_in_lot := !cars_in_lot + 1
        val _ = print ("Car ENTERS -> cars in lot: "
                        ^ Int.toString (!cars_in_lot) ^ "\n")
        val _ = signal mutex
        val _ = signal full
    in
        ()
    end

(* Xe ra bãi *)
fun consume () =
    let
        val _ = wait full
        val _ = wait mutex
        val _ = cars_in_lot := !cars_in_lot - 1
        val _ = print ("Car EXITS  -> cars in lot: "
                        ^ Int.toString (!cars_in_lot) ^ "\n")
        val _ = signal mutex
        val _ = signal empty
    in
        ()
    end

