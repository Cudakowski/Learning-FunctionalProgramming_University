
let max a b = 
    if a>b then
        a
    else
        b


let min a b = 
    if a<b then
        a
    else
        b


let sum a b = 
    a + b


let diff a b = 
    if a<b then
        b-a
    else
        a-b


let r = [(max, (5,6)); (sum, (4,-2)); (diff, (4, 9))]



let rec eval l =
    match l with
    | head :: tail -> ( fst head (fst (snd head)) (snd (snd head)) ) :: eval tail
    | [] -> []
        

            
    
let ans :List<int> = eval r




printfn "%A" (ans)

