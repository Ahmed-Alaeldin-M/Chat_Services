function hasSpecialChar(str) {
  return /[^a-zA-Z0-9 ]/.test(str); 
}
async function SignIn(e){
    e.preventDefault();
    form = document.querySelector("#SignInForm")
    data = new FormData(form)
    if (data.get("inputpassword").length < 6 && !hasSpecialChar(data.get("inputpassword"))){
        alert("password wrong format")
    }
    ID = await FindUser(data.get("inputemail"),data.get("inputpassword"))
    console.log(`ID ${ID}`)
    if  (ID == null){
        alert("wrong email or password please try again")
        return
    }
    window.location.href = `ChatPage.html?id=${ID}`
}
async function FindUser(email,password){
    try{
        const response = await axios.post("https://5000-dep-01k4fnerr8e8e407ypdqeszbjf-d.cloudspaces.litng.ai/SignIn", {
      Email:email,
      Password:password,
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