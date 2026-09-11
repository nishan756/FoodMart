async function resetPasswordRequest() {

    const csrftoken = document.querySelector(
        "[name=csrfmiddlewaretoken]"
    ).value;

    const email = document.getElementById("email").value;

    const URL = "/session/reset-password-request/";

    const message = document.getElementById("message");

    const requestBtn = document.getElementById("requestBtn");

    requestBtn.disabled = true;
    requestBtn.innerHTML = "Processing...";

    try {

        const response = await fetch(URL, {
            method: "POST",
            headers: {
                "X-CSRFToken": csrftoken,
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                email: email,
            }),
        });

        const data = await response.json();

        if (data.success == true) {

            message.innerHTML = `
                <div class="alert alert-${data.tags} alert-dismissible fade show"
                    role="alert"
                    style="margin-top:15px;">

                    ${data.message}

                    <button type="button"
                            class="btn-close"
                            data-bs-dismiss="alert">
                    </button>

                </div>
            `;

            requestBtn.disabled = false;
            requestBtn.innerHTML = "Request";
            email.value="";
            email.innerHTML="";

        }

        else{
            message.innerHTML = `
                <div class="alert alert-${data.tags} alert-dismissible fade show"
                    role="alert"
                    style="margin-top:15px;">

                    ${data.message}

                    <button type="button"
                            class="btn-close"
                            data-bs-dismiss="alert">
                    </button>

                </div>
            `;

            requestBtn.disabled = false;
            requestBtn.innerHTML = "Request";
        }

    } catch (error) {

        message.innerHTML = `
            <div class="alert alert-warning alert-dismissible fade show"
                role="alert"
                style="margin-top:15px;">

                Something went wrong. Please try again.

                <button type="button"
                        class="btn-close"
                        data-bs-dismiss="alert">
                </button>

            </div>
        `;
    }

    finally{
        requestBtn.disabled = false;
        requestBtn.innerHTML = "Request";
    }
}

async function resetPassword(uuid, token) {

    const csrftoken = document.querySelector(
        "[name=csrfmiddlewaretoken]"
    ).value;

    const new_password1 = document.getElementById(
        "new_password1"
    ).value;

    const new_password2 = document.getElementById(
        "new_password2"
    ).value;

    const URL = `/session/reset-password/${uuid}/${token}/`;

    const message = document.getElementById("message");

    const resetPasswordBtn = document.getElementById(
        "resetPasswordBtn"
    );

    const redirect_url = "/session/user-login/";

    resetPasswordBtn.disabled = true;
    resetPasswordBtn.innerHTML = "Processing...";

    try {

        const response = await fetch(URL, {
            method: "POST",

            headers: {
                "X-CSRFToken": csrftoken,
                "Content-Type": "application/json",
            },

            body: JSON.stringify({
                new_password1: new_password1,
                new_password2: new_password2,
            }),
        });

        const data = await response.json();


        // Success
        if (data.success === true) {

            message.innerHTML = `
                <div class="alert alert-${data.tags} alert-dismissible fade show"
                    role="alert"
                    style="margin-top:15px;">

                    ${data.message}

                    <button type="button"
                            class="btn-close"
                            data-bs-dismiss="alert">
                    </button>

                </div>
            `;

            resetPasswordBtn.innerHTML = "Success";


            setTimeout(() => {
                window.location.href = redirect_url;
            }, 1500);

            return;
        }


        message.innerHTML = `
            <div class="alert alert-${data.tags || "warning"} alert-dismissible fade show"
                role="alert"
                style="margin-top:15px;">

                ${data.message || "Something went wrong."}

                <button type="button"
                        class="btn-close"
                        data-bs-dismiss="alert">
                </button>

            </div>
        `;


    } catch (error) {

        message.innerHTML = `
            <div class="alert alert-warning alert-dismissible fade show"
                role="alert"
                style="margin-top:15px;">

                Something went wrong. Please try again.

                <button type="button"
                        class="btn-close"
                        data-bs-dismiss="alert">
                </button>

            </div>
        `;

    }


    resetPasswordBtn.disabled = false;
    resetPasswordBtn.innerHTML = "Reset Password";
}
