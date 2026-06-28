new Chart(document.getElementById("typeChart"),{

type:"bar",

data:{

labels:["IP","Domain","URL","Hash"],

datasets:[{

label:"IOC Types",

data:[7,5,3,2]

}]

}

});
