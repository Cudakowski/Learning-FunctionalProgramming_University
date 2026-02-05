// zadanie 1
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

printfn "zadanie 1" 

printfn "%A" (ans)

printfn "" 


//zadanie 2

printfn "zadanie 2" 

let l = [("jan", "k", 60); ("ewa", "nowak", 30)]

let ext1 (c, _, _) = c
let ext2 (_, c, _) = c
let ext3 (_, _, c) = c



//1
l |> List.iter (fun x -> printfn "%s" (ext1 x))

printfn "" 


//2
let avr = l |> List.map (fun x -> ext3 x) 
            |> List.map (fun x -> float x) 
            |> List.average

printfn "%f" (avr)

printfn "" 
//3
let kob = l |> List.map (fun x -> ext1 x) 
            |> List.filter (fun x -> x.[x.Length - 1] = 'a')


printfn "%A" (kob)

printfn "" 
//4

let ilm = l |> List.map (fun x -> ext1 x) 
            |> List.filter (fun x -> x.[x.Length - 1] <> 'a')
            |> List.length

printfn "%d" (ilm)
