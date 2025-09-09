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
    window.location.href = `ChatPage.html?id=${ID}`
}
async function createUser(Name,email,password,balance){
    try{
        const response = await axios.post("https://5000-dep-01k4fnerr8e8e407ypdqeszbjf-d.cloudspaces.litng.ai/SignUp", {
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