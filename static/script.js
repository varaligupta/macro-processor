var editor = CodeMirror.fromTextArea(
document.getElementById("editor"),
{
lineNumbers:true,
mode:"text/x-asm",
theme:"dracula"
}
);

function runCode(){

editor.save()

document.getElementById("codeForm").submit()

}

function clearCode(){

editor.setValue("")

}

function toggleTheme(){

let body = document.body

body.classList.toggle("light")

}

function highlightMacros(macros){

let doc = editor.getDoc()

let text = doc.getValue().split("\n")

for(let i=0;i<text.length;i++){

for(let m of macros){

if(text[i].includes(m)){

editor.addLineClass(i,"background","macro-highlight")

}

}

}

}