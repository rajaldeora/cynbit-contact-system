// Get the contact form
const contactForm = document.getElementById("contactForm");

// Get the status message area
const formStatus = document.getElementById("formStatus");

// Handle form submission
if (contactForm) {
    contactForm.addEventListener("submit", async function(event) {
        event.preventDefault();
        console.log("Form submitted successfully!");

        const inquiry = {
            name: document.getElementById("name").value,
            email: document.getElementById("email").value,
            phone: document.getElementById("phone").value,
            project_description: document.getElementById("project_description").value
        };

        try {
            const response = await fetch("/api/inquiries", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(inquiry)
            });

            const result = await response.json();

            if (response.ok) {
                contactForm.reset();
                alert(result.message);
            } else {
                alert(result.message);
            }

        } catch (error) {
            console.error(error);
            alert("Unable to submit inquiry.");
        }
    });
}