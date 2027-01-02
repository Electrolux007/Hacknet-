let exit = document.getElementById("terminate")
let soundtrack = document.getElementById("bg-audio")

exit.onclick = function(){
    window.pywebview.api.close_game()
}