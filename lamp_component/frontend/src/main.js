import { Streamlit } from "streamlit-component-lib";
import "./style.css";

document.body.innerHTML = `
<div class="main-screen">

    <!-- Standing Lamp -->
    <div class="lamp-section">

        <div class="lamp" id="lamp">

            <div class="lamp-glow"></div>

            <div class="lamp-shade"></div>

            <div class="lamp-bulb"></div>

            <div class="lamp-neck"></div>

            <div class="lamp-base"></div>

            <div class="pull-cord" id="pullCord">
                <span></span>
            </div>

        </div>

        <p class="lamp-label">NEXA LIGHT</p>

    </div>

    <!-- Login Section -->
    <div class="login-section" id="loginSection">

        <div class="login-card">

            <h1>NEXA SMART HOME</h1>

            <p>Welcome Home</p>

            <input
                type="text"
                id="username"
                placeholder="Username"
            >

            <input
                type="password"
                id="password"
                placeholder="Password"
            >

            <button id="signIn">SIGN IN</button>

        </div>

    </div>

</div>
`;

const lamp = document.getElementById("lamp");
const pullCord = document.getElementById("pullCord");
const loginSection = document.getElementById("loginSection");

let lampOn = false;

pullCord.addEventListener("click", () => {

    lampOn = !lampOn;

    lamp.classList.toggle("on", lampOn);

    loginSection.classList.toggle("show", lampOn);

    if (lampOn) {
        Streamlit.setComponentValue({
            lamp_on: true
        });
    }

});

document.getElementById("signIn").addEventListener("click", () => {

    Streamlit.setComponentValue({
        login_attempt: true,
        username: document.getElementById("username").value,
        password: document.getElementById("password").value
    });

});

Streamlit.setComponentReady();
Streamlit.setFrameHeight(750);