const feeds = [
    "[HIGH] Suspicious PowerShell activity detected from 192.168.1.50",
    "[CRITICAL] C2 communication blocked with evil-domain.net",
    "[MEDIUM] Phishing URL detected in incoming email",
    "[HIGH] Brute force attempt against SSH server",
    "[CRITICAL] Ransomware hash uploaded to threat database",
    "[LOW] New IOC imported from CSV",
    "[HIGH] Malware beacon detected",
    "[CRITICAL] DNS tunneling activity observed",
    "[MEDIUM] Suspicious login from foreign IP",
    "[HIGH] TOR Exit Node connection detected"
];

const feedBox = document.getElementById("feed");

function addFeed(){

    if(!feedBox) return;

    const msg=document.createElement("div");

    msg.className="feed-item";

    msg.innerHTML=feeds[Math.floor(Math.random()*feeds.length)];

    feedBox.prepend(msg);

    if(feedBox.children.length>12){

        feedBox.removeChild(feedBox.lastChild);

    }

}

setInterval(addFeed,2500);

addFeed();

document.querySelectorAll(".counter").forEach(counter=>{

const target=parseInt(counter.innerText);

let count=0;

counter.innerText=0;

const timer=setInterval(()=>{

count++;

counter.innerText=count;

if(count>=target){

clearInterval(timer);

}

},40);

});
