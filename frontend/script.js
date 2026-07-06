// =====================================
// STATUS
// =====================================

const statusText = document.getElementById("status");


// =====================================
// CAPTURE FACE
// =====================================

document.getElementById("captureBtn").addEventListener("click", () => {

    const userId = document.getElementById("userId").value;
    const userName = document.getElementById("userName").value;

    if(userId === "" || userName === ""){

        alert("Please enter User ID and Name.");
        return;

    }

    statusText.textContent = "Capturing faces...";

    fetch("/capture",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            id:userId,
            name:userName

        })

    })

    .then(response => response.json())

    .then(data=>{

        statusText.textContent = data.message;

        loadUsers();

    })

    .catch(error=>{

        console.error(error);

        statusText.textContent = "Capture Failed";

    });

});


// =====================================
// TRAIN MODEL
// =====================================

document.getElementById("trainBtn").addEventListener("click",()=>{

    statusText.textContent = "Training Model...";

    fetch("/train",{

        method:"POST"

    })

    .then(response=>response.json())

    .then(data=>{

        statusText.textContent = data.message;

    })

    .catch(error=>{

        console.error(error);

        statusText.textContent = "Training Failed";

    });

});


// =====================================
// START RECOGNITION
// =====================================

document.getElementById("recognizeBtn").addEventListener("click",()=>{

    statusText.textContent = "Starting Recognition...";

    fetch("/recognize",{

        method:"POST"

    })

    .then(response=>response.json())

    .then(data=>{

        statusText.textContent = data.message;

    })

    .catch(error=>{

        console.error(error);

        statusText.textContent = "Recognition Failed";

    });

});


// =====================================
// LOAD USERS
// =====================================

function loadUsers(){

    fetch("/users")

    .then(response=>response.json())

    .then(users=>{

        const tbody = document.querySelector("#usersTable tbody");

        tbody.innerHTML = "";

        users.forEach(user=>{

            const row = document.createElement("tr");

            row.innerHTML = `

                <td>${user[0]}</td>

                <td>${user[1]}</td>

                <td>

                    <button
                        class="delete-btn"
                        onclick="deleteUser(${user[0]})">

                        Delete

                    </button>

                </td>

            `;

            tbody.appendChild(row);

        });

    });

}


// =====================================
// DELETE USER
// =====================================

function deleteUser(userId){

    if(!confirm("Delete this user?")){

        return;

    }

    fetch(`/delete/${userId}`,{

        method:"DELETE"

    })

    .then(response=>response.json())

    .then(()=>{

        statusText.textContent = "User Deleted";

        loadUsers();

    });

}


// =====================================
// REFRESH BUTTON
// =====================================

document.getElementById("refreshBtn").addEventListener("click",()=>{

    loadUsers();

    statusText.textContent = "User List Updated";

});


// =====================================
// LOAD USERS ON STARTUP
// =====================================

loadUsers();