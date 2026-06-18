// Select the button, heading, and body elements
const button = document.getElementById("changeButton");
const para = document.getElementById("description");
const a = document.getElementById("click");
const body = document.body;

// Add an event listener to the button
button.addEventListener("click", function() {
    // Change the background color of the body
    body.style.backgroundColor = "lightblue";

    this.click.style.backgroundColor= "red";

    
    // Change the text content of the heading
    para.textContent = "You Changed the Color!";
    
    // Change the style of the heading

    button.style.color = "darkblue";
    para.style.fontSize = "60px";
});
