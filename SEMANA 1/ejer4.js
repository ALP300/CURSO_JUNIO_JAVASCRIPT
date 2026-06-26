/*
Suma condicional de múltiplos: 
Pide un número N y suma solo los múltiplos de 3 o 5 hasta N. Muestra la suma y los 
múltiplos encontrados. 
*/
let numero= 10
let pares=0
let impares=0


for (let i=1; i<=numero; i++){
    if(i%2==0){
        console.log(i);
        suma+=i;
    }else{
        impares+=i;
    }
}
console.log("La suma de pares es: "+suma)
console.log("La suma de impares es: "+impares)

