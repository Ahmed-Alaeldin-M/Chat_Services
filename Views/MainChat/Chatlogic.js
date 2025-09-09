let number_msgs = 0;
let isloading = false;
let userid = null


async function send_massage(e) {
  e.preventDefault();
  const mainText = document.querySelector("#mainText");
  const Box = document.querySelector("#chatBox");
  const form = document.querySelector('#chatForm');
  const input = document.querySelector("#input");
  const formData = new FormData(form);
  
  if (number_msgs === 0 && mainText) {
    mainText.remove();
  }
  Box.style.position = "fixed";
  Box.style.bottom = "0";
  Box.style.left = "0";
  Box.style.right = "0";
  Box.style.zIndex = "1000";

  // Read user input
  const userMsg = formData.get("input").trim();
  if (!userMsg) return;

  addusermassage(userMsg);
  ID = new URLSearchParams(window.location.search).get('id');
  if(ID == null){
    alert("user not found")
    return
  }
  input.value = "";
  let restext = await sendmsgA(userMsg,ID);
  
  console.log(restext[0])
  addresponmsg(restext[0], userMsg);
  number_msgs++;
}

function addusermassage(msg) {
  const ul = document.querySelector("#msgs");
  const li = document.createElement("li");
  li.className = "d-flex justify-content-end";
  li.innerHTML = `<div class="bg-light msg px-3 py-2 chat-bubble">${msg}</div>`;
  ul.appendChild(li);
}

let msgCounter = 0;

function addresponmsg(msg, userMsg = "") {
  const ul = document.querySelector("#msgs");

  function createMessageItem(content) {
    msgCounter++;
    const msgId = "msg_" + msgCounter;

    const li = document.createElement("li");
    li.className = "d-flex justify-content-start";
    li.innerHTML = `
      <div class="bg-light text-dark text-right rounded px-3 py-2 chat-bubble my-75"
           style="text-align:right !important"
           data-msgid="${msgId}">
        ${content}
        <div class="star-rating mt-2"
             data-msgid="${msgId}"
             data-usermsg="${encodeURIComponent(userMsg)}"
             data-llmmsg="${encodeURIComponent(content)}">
          
        </div>
      </div>`;
    ul.appendChild(li);
  }

  if (typeof msg === "string") {
    createMessageItem(msg);
  } else {
    for (let i = 0; i < msg.length; i++) {
      createMessageItem(msg[i]);
    }
  }
}
async function sendmsgA(msg,id) {
  isloading = true;
  ifloading();

  try {
    console.log("here")
    const response = await axios.post("https://5000-dep-01k4fnerr8e8e407ypdqeszbjf-d.cloudspaces.litng.ai/ChatAPI", {
      userid:id,
      msg:msg,
      firstmessage:true
    });

    isloading = false;
    ifloading();
    console.log(response)
    let reply;
    if(response.response != null && response.response != undefined && response.response != ""){
      reply = response.response;
      reply = reply.replace(/\n/g, '<br>');
    }
    else{
      reply = response.data?.reply || "لم يتم تلقي رد.";
    }

    return [reply];
  } catch (error) {
    console.error("❌ Error sending message:", error);
    isloading = false;
    ifloading();
    return "⚠️ حدث خطأ أثناء إرسال الرسالة إلى الخادم.";
  }
}






function ifloading() {
  const btn = document.querySelector("#button-addon2");
  if (isloading) {
    btn.innerHTML = `<div class="spinner-border" role="status">
      <span class="visually-hidden">Loading...</span>
    </div>`;
  } else {
    btn.innerHTML = `<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" fill="currentColor"
      class="bi bi-arrow-up-circle-fill" viewBox="0 0 16 16">
      <path d="M16 8A8 8 0 1 0 0 8a8 8 0 0 0 16 0m-7.5 3.5a.5.5 0 0 1-1 0V5.707L5.354
      7.854a.5.5 0 1 1-.708-.708l3-3a.5.5 0 0 1 .708 0l3 3a.5.5 0 0
      1-.708.708L8.5 5.707z"/>
    </svg>`;
  }
}


