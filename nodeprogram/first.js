/*let a=20;
let b=10;
function add(){
    return a+b;

}
console.log(add());*/

const http =require("http");
http.createServer((req,resp)=>){
    resp.write("hello srudent");
    resp.end();

}).listen(3000);

/*const express=require("express");
const app=express()
app.get("/",(req,resp)=>{

});
app.listen(3000);*/