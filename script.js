let board = ["","","","","","","","",""];
let gameOver = false;

const boardDiv = document.getElementById("board");
const statusP = document.getElementById("status");

function drawBoard(){
    boardDiv.innerHTML = "";
    board.forEach((val, index)=>{
        const btn = document.createElement("button");
        btn.className = "cell";
        btn.innerText = val;
        btn.onclick = () => makeMove(index);
        boardDiv.appendChild(btn);
    });
}

function makeMove(index){

    if(board[index] !== "" || gameOver) return;

    board[index] = "X";
    drawBoard();

    fetch("/move",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body: JSON.stringify({board:board})
    })
    .then(res=>res.json())
    .then(data=>{
        board = data.board;
        drawBoard();

        if(data.status !== "Continue"){
            statusP.innerText = data.status;
            gameOver = true;
        }
    });
}

function resetGame(){
    board = ["","","","","","","","",""];
    gameOver = false;
    statusP.innerText = "";
    drawBoard();
}

drawBoard();
