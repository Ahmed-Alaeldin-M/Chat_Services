function hasSpecialChar(str) {
  return /[^a-zA-Z0-9 ]/.test(str); 
}
async function SignUp(e){
    e.preventDefault();
    form = document.querySelector("#SignUpForm")
    data = new FormData(form)
    if (data.get("inputbalance") < 0){
        alert("please enter None nigative")
    }
    if (data.get("inputpassword").length < 6 && !hasSpecialChar(data.get("inputpassword"))){
        alert("please chancge the password")
    }
    ID = await createUser(data.get("inputname"),data.get("inputemail"),data.get("inputpassword"),data.get("inputbalance"))
    console.log(`ID ${ID}`)
    if  (ID == null){
        alert("user already exists please try to sign in")
        return
    }
    window.location.href = `../MainChat/chat.html?id=${ID}`
}
async function createUser(Name,email,password,balance){
    try{
        const response = await axios.post("http://127.0.0.1:5000/SignUp", {
      Name:Name,
      Email:email,
      Password:password,
      Balance:balance
    });
    console.log(response)
    if (response != null && response.data.success && response.data.ID != null){
        return response.data.ID
    }
    else{
        return null
    }
    }
    catch(e){
        console.log(e)
        return null
    }
  
}