function loginUser(){
let u=document.getElementById("user").value;
let p=document.getElementById("pass").value;

if(u==="admin" && p==="1234"){
localStorage.setItem("auth","true");
window.location="dashboard.html";
}else{
document.getElementById("error").innerText="Invalid Login";
}
return false;
}

function checkAuth(){
if(localStorage.getItem("auth")!=="true"){
window.location="login.html";
}
}

function logout(){
localStorage.clear();
window.location="login.html";
}

function toggleTheme(){
document.body.classList.toggle("dark");
}

function addEvent(){
let li=document.createElement("li");
li.innerText=document.getElementById("date").value+" - "+document.getElementById("event").value;
document.getElementById("list").appendChild(li);
}

function previewImage(e){
document.getElementById("preview").src=URL.createObjectURL(e.target.files[0]);
}