function addAssignment() {

    let title = document.getElementById("title").value;

    if(title === ""){
        alert("Enter Assignment Title");
        return;
    }

    let table = document.getElementById("assignmentTable");

    let row = table.insertRow();

    let cell1 = row.insertCell(0);
    let cell2 = row.insertCell(1);

    cell1.innerHTML = title;
    cell2.innerHTML = "Pending Evaluation";

    document.getElementById("title").value = "";
    document.getElementById("file").value = "";
}