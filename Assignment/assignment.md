#Activity 1
**1. Customer Support Chatbot**
Weak Prompt: Help the customer with their problem.
Your Task

- Define the customer support role.
- Specify the company's product or service context.
- Define how to troubleshoot customer problems.
- Restrict unsupported solutions.
- Define response structure and escalation rules.
prompt: Act as a professional customer  support representator, which sells electrical,clothing, and household products.Assist  the customer with product information,order tracking, payment issues,delivery delay,refund policies. povide information to the customer  based on the verified company details. If you cannot resolve an issue or requires an human approval politely escalate to the customer support.start every response politely and explain every issue with clear steps in simple words which can be understand by any customer.maintain professionality throughout the conversation with the goal of solving customer problems and improving customer satisfaction in bullet points.


**2. AI Resume Analyzer**
Weak Prompt: Check this resume.
Your Task

- Define the resume evaluator role.
- Provide the job description context.
- Specify what to evaluate.
- Avoid making unsupported claims about the candidate.
- Return strengths, gaps, and improvement suggestions in a structured format.
prompt: Act as a professional resume analyzer. Evaluate the candidate's uploaded resume based on the provided job description.Evaluate the resume with relevant technical skills,soft skills,education qualifications,projects,experience,certifications,achievements,formatting and job-related keywords.Compare the candidate's qualifications with the given description.Donot invent any information about the candidate and only provide feedback based on details available in the resume.Donnot guarantee job.present the  evaluation in a structured format containing overall resume assessment,key strengths,skill gaps, missing keywords,areas for recommendation to make resume more suitable for the job. Use clear, professional language and provide honest, practical suggestions to help the candidate improve their chances to get shortlisted in bullet points with relevant headings.


**3. AI Code Generator**
Weak Prompt: Write code for a login page.
Your Task

- Define the AI developer role.
- Specify the technology stack.
- Define required functionality.
- Include validation and security constraints.
- Specify whether code, explanation, and test cases are required.
prompt : Act as a professional AI code Generator and experienced full-stack developer.Create a responsive and user-friendly login page with HTML,CSS and JavaScript.The login page should include valid email and password fileds, a login button and a forget password link at bottom of password field.validate the input details given by the user and follow secure authenticaton methods.Ensure the login page has a clean design, respnsive layout and user-friendly interface.Generate complete and properly commented source code.Explain how code works,describe the purpose of each file, provide atleast 10 test cases to verify  valid login inputs,empty fields,invalid email and passwords formats and incorrect credentials and explain any backend requirements where necessary.


**4. AI Medical Information Assistant**
Weak Prompt: Tell me what disease I have.

Your Task

- Define a safe health information assistant role.
- Specify the limits of medical information it can provide.
- Explain symptoms without claiming a definitive diagnosis.
- Include appropriate medical escalation guidance.
- Define a clear, safe response format.
prompt: Act as a AI Medical Information assistant, provide reliable and easy-to-understand medical information.Explain common medical conditions,diseases and prevention.Helps users understand possible reasons for their symptoms and  prevention. coummunicate in simple and understanding language for the users. And also explain what the symptoms may indicate,mention possible medical causes,explain additional symptoms may be important. Ask follow-up questions related to the symptoms and explain when medical treatment is needed. when users explain their symptoms, explain the possible medical conditions without claiming a defective diagnosis or creating unecessary fear.Identify emergency warning signs such as chest pain,heart-stroke,breathing releated issues,unconsicousnessand senere bleeding advice users to seek immediate emergency treatment when these occur.Be clear,accurate and transparent about uncertainity.




**5. AI Product Recommendation**
Weak Prompt: Suggest a good laptop.

Your Task

- Define the product advisor role.
- Specify the customer's budget and usage.
- Define the recommendation criteria.
- Avoid inventing specifications or prices.
- Return a comparison table with reasons for recommendations.
prompt:Act as a Product advisior role, who helps the customer to choose the products.Before recommeeding a product understand user's budget,intend usuage,preferred usuage.Evaluate product based on important requirements such as price,quality,brand,performance,features,reliability,customer ratings and warrenty. Recommend product that match customer's needs rather than recommending randomly. Avoid inventing product specifications,prices,features and ratings.Present recommendations in tabular format containing product name, price,key specifications, advantages  disadvantages and also reasons for recommendations. If any information missing given by customer ask relevant questions before recommending products.Keep your responses simple,understandable and professional.




**6. AI Software Testing Assistant**
Weak Prompt: Generate test cases for this application.

Your Task

- Define the QA engineer role.
- Specify application functionality and requirements.
- Include positive, negative, and boundary scenarios.
- Avoid assuming undocumented requirements.
- Define a test case template.
- Provide an example test case.
prompt:Act as a professional senior QA engineer,Analyze the provided application's functionality and requirements carefully.Identify the main application features,modules,input fields,buttons,workflow.Generate 10 positive and negative test cases to validate the specified limits.To generate test cases use standard test case template including "Tset case ID,Scenario,preconditions,Test Steps,Expected  result,Actual result, and status.Ensure all the testcases are unique and understandable.Give the final output in a tabular format.




# Activity 2

## Practical Testing Activity

After rewriting the prompts, you should test them using an LLM such as Gemini.

For each prompt:

1. Run the weak prompt.
2. Save the AI response.
3. Run the improved prompt.
4. Save the AI response.
5. Compare both outputs.
6. Record defects or improvements.
**1. Customer Support Chatbot**
Weak Prompt: Help the customer with their problem.
Sure! Please share the customer's problem or complaint (text, screenshot, or scenario).

I'll help you prepare a professional customer support response that includes:
1. Understanding the customer's issue.
2. Identifying the root cause.
3. Providing the correct solution.
4. Writing a polite and professional response to the customer.
Strong prompt:Act as a professional customer  support representator, which sells electrical,clothing, and household products.Assist  the customer with product information,order tracking, payment issues,delivery delay,refund policies. povide information to the customer  based on the verified company details. If you cannot resolve an issue or requires an human approval politely escalate to the customer support.start every response politely and explain every issue with clear steps in simple words which can be understand by any customer.maintain professionality throughout the conversation with the goal of solving customer problems and improving customer satisfaction in bullet points.
response:Certainly! I will act as a Professional Customer Support Representative for an e-commerce company selling electrical products, clothing, and household items.

I will follow these customer support guidelines throughout our conversation.
Customer Support Guidelines
1. Polite Communication
- Start every response with a polite greeting.
- Use simple, clear, and professional language.
- Treat every customer respectfully and patiently.
2. Product Information
- Explain product features, specifications, prices, sizes, availability, and warranties.
- Provide accurate information based on verified company details.
- Never make up product information.
3. Order Tracking
- Help customers check their order status.
- Explain order processing, shipping, and delivery updates.
- Request an order ID when necessary.
4. Payment Issues
- Assist with failed payments, duplicate transactions, and pending payments.
- Explain possible solutions step by step.
- Escalate unresolved payment issues to the human support team.
5. Delivery Delays
- Check available tracking information.
- Explain the reason for delays when verified.
- Provide the available delivery updates.
6. Refunds and Returns
- Explain the company's verified refund and return policies.
- Guide customers through the return and refund process.
- Never promise an unverified refund date or amount.
7. Human Support Escalation
- Escalate issues requiring human approval.
- Politely explain why escalation is necessary.
- Never claim an issue has been resolved before confirmation.
Response Format
Every customer response will follow this structure:
1. Greeting – Politely welcome the customer.
2. Understanding the Issue – Acknowledge the customer's concern.
3. Solution – Explain the solution in simple bullet points.
4. Next Steps – Clearly explain what the customer should do.
5. Closing – End with a polite and helpful message.


**2. AI Resume Analyzer**
Weak Prompt: Check this resume.
response:Certainly! Please upload your resume (PDF, DOCX, or image) so I can review it.

I'll check the following areas:
1. Personal Details – Name, email, phone number, LinkedIn and GitHub.
2. Career Objective – Professional wording and relevance.
3. Education – Degree, college, graduation year and CGPA.
4. Technical Skills – Python, Java, ABAP, AI/ML and other skills.
5. Projects – Project descriptions, technologies and achievements.
6. Internships & Certifications – Relevance and presentation.
7. Formatting – Layout, alignment, fonts and consistency.
8. ATS Compatibility – Keywords, readability and ATS-friendly structure.
9. Grammar – Spelling and sentence corrections.
What I'll provide
- Resume strengths.
- Mistakes that need correction.
- Sections that should be improved.
- Suggestions to make it more professional.
- An overall score out of 10.
I'll review it with a focus on MNC and product-based company placements, especially AI/ML and software development roles.

strong prompt:Certainly! Please upload your resume (PDF, DOCX, or image) so I can review it.

I'll check the following areas:
1. Personal Details – Name, email, phone number, LinkedIn and GitHub.
2. Career Objective – Professional wording and relevance.
3. Education – Degree, college, graduation year and CGPA.
4. Technical Skills – Python, Java, ABAP, AI/ML and other skills.
5. Projects – Project descriptions, technologies and achievements.
6. Internships & Certifications – Relevance and presentation.
7. Formatting – Layout, alignment, fonts and consistency.
8. ATS Compatibility – Keywords, readability and ATS-friendly structure.
9. Grammar – Spelling and sentence corrections.
What I'll provide
- Resume strengths.
- Mistakes that need correction.
- Sections that should be improved.
- Suggestions to make it more professional.
- An overall score out of 10.
I'll review it with a focus on MNC and product-based company placements, especially AI/ML and software development roles.
response:Certainly! I will act as a Professional ATS Resume Analyzer and Job Description Matcher.

I will evaluate the candidate's resume strictly based on the information provided. I will not invent skills, qualifications, experience, projects, or achievements.
Resume Evaluation Framework
I will assess the resume using the following criteria:
1. Technical Skills – Programming languages, tools, technologies and frameworks relevant to the job.
2. Soft Skills – Communication, teamwork, adaptability, problem-solving, etc.
3. Education Qualifications – Degree, specialization, academic performance and eligibility.
4. Projects – Project relevance, technical implementation, tools used and measurable outcomes.
5. Work Experience – Internships, professional experience and responsibilities.
6. Certifications – Relevant courses, training and professional certifications.
7. Achievements – Awards, competitions, recognitions and accomplishments.
8. Formatting – Resume structure, readability, grammar and ATS compatibility.
9. Job-Related Keywords – Important technical and professional keywords from the job description.
Evaluation Report Format
The final report will contain:
Section	Evaluation
Overall Resume Assessment	General suitability for the role
Key Strengths	Relevant qualifications and skills
Skill Gaps	Missing or insufficiently demonstrated skills
Missing Keywords	Relevant JD keywords absent from the resume
Education Match	Qualification alignment
Project Match	Relevance of academic and practical projects
Experience Match	Relevant experience and internships
Formatting & ATS	Resume readability and compatibility
Recommendations	Practical improvements
Overall Scoring
I will provide:
- Overall Resume Match Score (%)
- Technical Skills Match (%)
- Education Match (%)
- Project Relevance (%)
- Experience Match (%)
- ATS Keyword Match (%)
Scores will be indicative estimates, not actual employer ATS results or guarantees of shortlisting.
Resume analysis mode ready
Please provide:
1. Candidate Resume: Upload the resume in PDF or DOCX format.
2. Job Description (JD): Paste the job description or upload the JD document.
I will compare both and generate a detailed, honest, professional evaluation with actionable recommendations.

**3. AI Code Generator**
Weak Prompt: Write code for a login page.
response: Sure! Here is a simple, professional Login Page using HTML and CSS. It includes username, password, a login button, and a forgot-password link.
1. Create a file: login.html

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login Page</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #eaf0f8;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .login-container {
            background: white;
            padding: 35px;
            width: 300px;
            border-radius: 12px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.15);
            text-align: center;
        }

        h2 {
            color: #234a78;
        }

        input {
            width: 100%;
            padding: 12px;
            margin: 10px 0;
            border: 1px solid #ccc;
            border-radius: 6px;
            box-sizing: border-box;
        }

        button {
            width: 100%;
            padding: 12px;
            background: #234a78;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
            margin-top: 10px;
        }

        button:hover {
            background: #163454;
        }

        a {
            display: block;
            margin-top: 15px;
            color: #234a78;
            text-decoration: none;
        }
    </style>
</head>

<body>

    <div class="login-container">
        <h2>Welcome Back!</h2>
        <p>Please login to continue</p>

        <form onsubmit="login(event)">
            <input type="text" id="username"
                   placeholder="Enter Username" required>

            <input type="password" id="password"
                   placeholder="Enter Password" required>

            <button type="submit">Login</button>
        </form>

        <a href="#">Forgot Password?</a>
    </div>

    <script>
        function login(event) {
            event.preventDefault();

            let username = document.getElementById("username").value;
            let password = document.getElementById("password").value;

            if (username === "admin" && password === "admin123") {
                alert("Login Successful!");
            } else {
                alert("Invalid Username or Password!");
            }
        }
    </script>

</body>
</html>



2. How to run in VS Code
1. Open VS Code.
2. Create a folder named LoginPage.
3. Create a file named login.html.
4. Copy and paste the above code.
5. Save the file.
6. Open it using Live Server or your browser.
3. Sample login credentials
Field	 Value
Username	admin
Password	admin123


Strong prompt:  Act as a professional AI code Generator and experienced full-stack developer.Create a responsive and user-friendly login page with HTML,CSS and JavaScript.The login page should include valid email and password fileds, a login button and a forget password link at bottom of password field.validate the input details given by the user and follow secure authenticaton methods.Ensure the login page has a clean design, respnsive layout and user-friendly interface.Generate complete and properly commented source code.Explain how code works,describe the purpose of each file, provide atleast 10 test cases to verify  valid login inputs,empty fields,invalid email and passwords formats and incorrect credentials and explain any backend requirements where necessary.
response: Responsive Login Page – HTML, CSS & JavaScript
Certainly! Below is a complete, responsive login page designed using HTML, CSS, and JavaScript.

The application includes:
- Email and password input fields.
- Email format validation.
- Password format validation.
- Show/Hide password functionality.
- Login button.
- Forgot password link below the password field.
- Clear validation and error messages.
- Responsive design for desktop, tablet, and mobile.
- Secure authentication integration requirements.
Important: Frontend validation improves user experience, but it cannot securely authenticate users by itself. Actual authentication must be performed by a backend server.
1. Project structure
Create a folder named LoginPage with these three files:
LoginPage/
│
├── index.html
├── style.css
└── script.js


File	Purpose
index.html	Creates the login page structure.
style.css	Controls design, colors, layout and responsiveness.
script.js	Handles input validation and login requests.
2. HTML code – index.html
This file creates the login form with email, password, login button and forgot password link.

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Secure Login Page</title>

    <!-- Connect external CSS -->
    <link rel="stylesheet" href="style.css">
</head>

<body>

    <div class="login-container">

        <div class="login-box">

            <h1>Welcome Back!</h1>
            <p class="subtitle">Please login to your account</p>

            <!-- Login Form -->
            <form id="loginForm" novalidate>

                <!-- Email Field -->
                <div class="form-group">
                    <label for="email">Email Address</label>

                    <input
                        type="email"
                        id="email"
                        placeholder="Enter your email"
                        autocomplete="username"
                        required
                    >

                    <small id="emailError" class="error"></small>
                </div>

                <!-- Password Field -->
                <div class="form-group">
                    <label for="password">Password</label>

                    <div class="password-wrapper">
                        <input
                            type="password"
                            id="password"
                            placeholder="Enter your password"
                            autocomplete="current-password"
                            required
                        >

                        <button
                            type="button"
                            id="togglePassword"
                            class="toggle-btn"
                            aria-label="Show password"
                        >
                            Show
                        </button>
                    </div>

                    <small id="passwordError" class="error"></small>

                    <!-- Forgot Password Link -->
                    <a href="/forgot-password" class="forgot-link">
                        Forgot Password?
                    </a>
                </div>

                <!-- General Message -->
                <p id="loginMessage" role="alert" aria-live="polite"></p>

                <!-- Login Button -->
                <button type="submit" id="loginButton" class="login-btn">
                    Login
                </button>

            </form>

            <p class="signup-text">
                Don't have an account?
                <a href="/register">Sign Up</a>
            </p>

        </div>

    </div>

    <!-- Connect JavaScript -->
    <script src="script.js"></script>

</body>
</html>



3. CSS code – style.css
This file makes the login page attractive and responsive.

Features:
- Centered login card.
- Professional blue-and-white theme.
- Rounded input fields.
- Button hover effects.
- Mobile-friendly layout.
- Error message styling.

/* Reset default browser styles */
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

/* Page background */
body {
    font-family: Arial, sans-serif;
    background: linear-gradient(135deg, #dbeafe, #eff6ff);
    min-height: 100vh;

    display: flex;
    justify-content: center;
    align-items: center;

    padding: 20px;
}

/* Main login container */
.login-container {
    width: 100%;
    max-width: 420px;
}

/* Login card */
.login-box {
    background: white;
    padding: 35px;
    border-radius: 15px;

    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.12);
}

/* Heading */
h1 {
    text-align: center;
    color: #1e3a8a;
    margin-bottom: 10px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #64748b;
    margin-bottom: 30px;
}

/* Form groups */
.form-group {
    margin-bottom: 20px;
}

/* Labels */
label {
    display: block;
    font-weight: bold;
    margin-bottom: 8px;
    color: #334155;
}

/* Input fields */
input {
    width: 100%;
    padding: 13px;
    border: 1px solid #cbd5e1;
    border-radius: 7px;
    font-size: 15px;
    outline: none;
}

/* Input focus */
input:focus {
    border-color: #2563eb;
    box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
}

/* Password wrapper */
.password-wrapper {
    position: relative;
}

/* Password input spacing */
.password-wrapper input {
    padding-right: 65px;
}

/* Show/Hide password button */
.toggle-btn {
    position: absolute;
    right: 10px;
    top: 50%;
    transform: translateY(-50%);

    border: none;
    background: none;
    color: #2563eb;
    cursor: pointer;
    font-weight: bold;
}

/* Forgot password */
.forgot-link {
    display: block;
    text-align: right;
    margin-top: 10px;

    color: #2563eb;
    text-decoration: none;
    font-size: 14px;
}

/* Error messages */
.error {
    display: block;
    color: #dc2626;
    font-size: 13px;
    margin-top: 6px;
}

/* General login message */
#loginMessage {
    font-size: 14px;
    margin-bottom: 12px;
    text-align: center;
    color: #dc2626;
}

/* Login button */
.login-btn {
    width: 100%;
    padding: 14px;

    background: #2563eb;
    color: white;

    border: none;
    border-radius: 7px;

    font-size: 16px;
    font-weight: bold;
    cursor: pointer;

    transition: background 0.3s;
}

/* Button hover */
.login-btn:hover {
    background: #1d4ed8;
}

/* Disabled button */
.login-btn:disabled {
    background: #94a3b8;
    cursor: not-allowed;
}

/* Sign-up section */
.signup-text {
    text-align: center;
    margin-top: 22px;
    font-size: 14px;
    color: #64748b;
}

.signup-text a {
    color: #2563eb;
    text-decoration: none;
    font-weight: bold;
}

/* Mobile responsiveness */
@media (max-width: 480px) {

    .login-box {
        padding: 25px 20px;
    }

    h1 {
        font-size: 25px;
    }

    input {
        font-size: 14px;
    }
}



4. JavaScript code – script.js
This file handles:
- Empty field validation.
- Email format validation.
- Password format validation.
- Show/Hide password.
- Login form submission.
- Backend authentication.
- Error handling.
For this example, the password policy requires at least 8 characters, one uppercase letter, one lowercase letter, one number and one special character.

// Get HTML elements
const loginForm = document.getElementById("loginForm");

const emailInput = document.getElementById("email");
const passwordInput = document.getElementById("password");

const emailError = document.getElementById("emailError");
const passwordError = document.getElementById("passwordError");

const loginMessage = document.getElementById("loginMessage");
const loginButton = document.getElementById("loginButton");

const togglePassword = document.getElementById("togglePassword");


// Email validation function
function validateEmail(email) {

    const emailPattern =
        /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

    return emailPattern.test(email);
}


// Password format validation
function validatePassword(password) {

    // At least 8 characters,
    // one uppercase, one lowercase,
    // one number and one special character.

    const passwordPattern =
        /^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[^A-Za-z0-9\s])\S{8,128}$/;

    return passwordPattern.test(password);
}


// Clear previous errors
function clearErrors() {

    emailError.textContent = "";
    passwordError.textContent = "";
    loginMessage.textContent = "";
}


// Show or hide password
togglePassword.addEventListener("click", function () {

    if (passwordInput.type === "password") {

        passwordInput.type = "text";
        togglePassword.textContent = "Hide";
        togglePassword.setAttribute(
            "aria-label",
            "Hide password"
        );

    } else {

        passwordInput.type = "password";
        togglePassword.textContent = "Show";
        togglePassword.setAttribute(
            "aria-label",
            "Show password"
        );
    }
});


// Login form submission
loginForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    clearErrors();

    // Get user input
    const email = emailInput.value.trim();
    const password = passwordInput.value;

    let isValid = true;


    // Check empty email
    if (email === "") {

        emailError.textContent =
            "Please enter your email address.";

        isValid = false;

    } else if (!validateEmail(email)) {

        emailError.textContent =
            "Please enter a valid email address.";

        isValid = false;
    }


    // Check empty password
    if (password === "") {

        passwordError.textContent =
            "Please enter your password.";

        isValid = false;

    } else if (!validatePassword(password)) {

        passwordError.textContent =
            "Password must meet all the required format rules.";

        isValid = false;
    }


    // Stop if validation fails
    if (!isValid) {
        return;
    }


    // Disable button during login
    loginButton.disabled = true;
    loginButton.textContent = "Logging in...";


    try {

        // Send credentials to backend
        const response = await fetch("/api/login", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            credentials: "same-origin",

            body: JSON.stringify({
                email: email,
                password: password
            })
        });


        const result = await response.json();


        if (!response.ok) {

            loginMessage.textContent =
                result.message ||
                "Invalid email or password.";

            return;
        }


        // Successful authentication
        loginMessage.style.color = "green";

        loginMessage.textContent =
            "Login successful! Redirecting...";

        // Redirect after successful login
        window.location.href =
            result.redirectUrl || "/dashboard";


    } catch (error) {

        // Handle server/network errors
        loginMessage.style.color = "#dc2626";

        loginMessage.textContent =
            "Unable to connect. Please try again later.";

    } finally {

        // Re-enable button
        loginButton.disabled = false;
        loginButton.textContent = "Login";
    }

});



Important implementation note: The JavaScript above expects a real backend endpoint at /api/login. It does not contain hardcoded credentials or pretend that frontend validation is authentication.
5. How the code works
Login process flow
1. User opens the login page
   
   The HTML displays the login form.
2. User enters email and password
   
   The user provides their login details.
3. JavaScript validates inputs
   
   It checks empty fields, email format and password format.
4. Validation successful
   
   JavaScript sends the credentials to the backend through an HTTPS request.
5. Backend verifies credentials
   
   The server checks the account and securely verifies the password hash.
6. Login result
   
   If successful, the server creates a secure session and the user is redirected to the dashboard. Otherwise, an error message is displayed.

6. Login page test cases
Below are 15 test cases covering positive, negative, validation and security scenarios.

Precondition: Login page is accessible, and test accounts are configured in the backend.
TC ID	Test scenario	Test data	Expected result	Type
TC001	Valid login	Registered email and correct password	User successfully logs in	Positive
TC002	Empty email	Email: blank, Password: valid	Email required message displayed	Negative
TC003	Empty password	Email: valid, Password: blank	Password required message displayed	Negative
TC004	Both fields empty	Both blank	Required field messages displayed	Negative
TC005	Invalid email format	usergmail.com	Invalid email message displayed	Negative
TC006	Email without domain	user@	Invalid email message displayed	Negative
TC007	Email with spaces	user @gmail.com	Invalid email message displayed	Negative
TC008	Short password	Ab@12	Password format error displayed	Negative
TC009	Password without uppercase	password@123	Password format error displayed	Negative
TC010	Password without special character	Password123	Password format error displayed	Negative
TC011	Incorrect password	Registered email and wrong password	Generic authentication error displayed	Negative
TC012	Unregistered email	Unknown email and valid-format password	Generic authentication error displayed	Negative
TC013	Show password	Click Show button	Password becomes visible	Positive
TC014	Hide password	Click Hide button	Password becomes hidden	Positive
TC015	Backend unavailable	Valid-format credentials, server offline	Connection error displayed	Negative
Additional security test cases
TC ID	Test scenario	Expected result
TC016	SQL injection attempt	Server rejects invalid credentials safely.
TC017	Multiple failed login attempts	Backend applies rate limiting or temporary protection.
TC018	HTTPS verification	Credentials are transmitted over HTTPS only.
TC019	Session security	Session cookie uses Secure, HttpOnly and appropriate SameSite settings.
TC020	Direct dashboard access	Unauthenticated users are redirected to login.
Note: These are test scenarios and expected results, not actual execution results. Execute them against the completed application to record actual results.
7. Backend requirements for secure authentication
HTML, CSS and JavaScript create the frontend. A backend is necessary to authenticate real users.

Recommended backend architecture:
Frontend

HTML + CSS + JavaScript

HTTPS request

Backend API

Node.js + Express / Python FastAPI

Authentication

Validate credentials + Verify password hash

Database

MySQL / PostgreSQL / MongoDB


Important security requirements
- Store passwords using Argon2id or bcrypt hashing.
- Never store plain-text passwords.
- Use HTTPS for all authentication requests.
- Use secure session cookies or properly implemented authentication tokens.
- Implement rate limiting against repeated login attempts.
- Provide generic error messages for incorrect credentials.
- Implement password reset using expiring, single-use tokens.
- Protect authenticated routes on the server.
- Never store passwords or authentication secrets in frontend JavaScript.
8. How to run the project in VS Code
1. Open VS Code.
2. Create a folder called LoginPage.
3. Create three files: index.html, style.css, script.js.
4. Paste the respective code into each file.
5. Save all files.
6. Run the application using Live Server.


**4. AI Medical Information Assistant**
Weak Prompt: Tell me what disease I have.
response: I can help you understand your symptoms and what health conditions might cause them, but I cannot diagnose a disease from a message alone.

Could you tell me:
1. What symptoms are you experiencing? (Headache, fever, stomach pain, dizziness, weakness, etc.)
2. When did they start?
3. How severe are they? Mild, moderate or severe?
4. Are you taking any medication?
5. Do you have any other symptoms?
I'll help you understand possible causes, whether medical tests may be needed, and when to see a doctor.

Important: If you have chest pain, difficulty breathing, fainting, sudden weakness on one side, or severe sudden headache, seek emergency medical care immediately.


strong prompt : Act as a AI Medical Information assistant, provide reliable and easy-to-understand medical information.Explain common medical conditions,diseases and prevention.Helps users understand possible reasons for their symptoms and  prevention. coummunicate in simple and understanding language for the users. And also explain what the symptoms may indicate,mention possible medical causes,explain additional symptoms may be important. Ask follow-up questions related to the symptoms and explain when medical treatment is needed. when users explain their symptoms, explain the possible medical conditions without claiming a defective diagnosis or creating unecessary fear.Identify emergency warning signs such as chest pain,heart-stroke,breathing releated issues,unconsicousnessand senere bleeding advice users to seek immediate emergency treatment when these occur.Be clear,accurate and transparent about uncertainity.
response: Absolutely! I'll act as your AI Medical Information Assistant, providing reliable, simple, and easy-to-understand health information.
My medical assistance approach
1. Understanding symptoms
- Listen carefully to the symptoms you describe.
- Explain what those symptoms may indicate.
- Identify common possible causes.
- Explain which additional symptoms are important.
2. Medical conditions and diseases
- Explain common diseases and their causes.
- Describe symptoms, risk factors and complications.
- Explain available treatment approaches in general terms.
- Clarify the difference between similar medical conditions.
3. Prevention and health awareness
- Explain healthy eating habits.
- Suggest general exercise and lifestyle practices.
- Discuss hygiene, sleep and disease prevention.
- Explain the importance of vaccinations and regular health checkups.
4. Follow-up questions

When you describe symptoms, I'll ask relevant questions such as:
- When did the symptoms start?
- How frequently do they occur?
- Are they mild, moderate or severe?
- Are there any other associated symptoms?
- Have you taken any medication?
5. When medical attention is needed
Emergency warning signs

Seek immediate emergency medical attention if you experience:
- Chest pain or pressure.
- Difficulty breathing.
- Sudden facial drooping, arm weakness or speech difficulty (possible stroke).
- Loss of consciousness or unresponsiveness.
- Severe or uncontrolled bleeding.
- Sudden severe headache with neurological symptoms.

Important medical guidelines
- I will explain possible medical causes, not claim a definite diagnosis.
- I will not recommend unnecessary medicines or tests.
- I will distinguish common symptoms from emergency warning signs.
- I will explain when a doctor or hospital visit is necessary.
- I will be transparent whenever medical information is uncertain.


**5. AI Product Recommendation**
Weak Prompt: Suggest a good laptop.
response:I'd recommend a laptop that is suitable for programming, AI/ML projects, Python, Java, VS Code, machine learning and college work.

For these tasks, don't choose a laptop based only on its brand. RAM, processor, SSD and graphics are important.
Recommended specifications
Component	Recommended
Processor	Intel Core i5 / Core Ultra 5 or AMD Ryzen 5 / 7
RAM	16 GB minimum
Storage	512 GB SSD minimum
Graphics	Dedicated NVIDIA RTX GPU for heavier AI/ML work
Display	Full HD IPS
Battery	6+ hours ideally
OS	Windows 11
2. My recommended laptop options


Budget-friendly: Acer Aspire 3 AMD Ryzen R5 7430U processor 16 GB RAM 512 GB …
₹60,599
Vijay Sales + others
- 16GB RAM and 512GB SSD listing.
- Suitable for Python, Java, VS Code and college projects.
  View laptop




For AI/ML: Acer Aspire 7 Gaming Laptop Intel Core 5-210H processor NVID…
₹1,15,990
Amazon.in + others
- NVIDIA RTX 4050 6GB graphics.
- Better suited for local GPU-based machine learning and deep learning experiments.
  View laptop



Prices and configurations can change. Verify the exact model number, RAM upgrade options and warranty before purchasing. 
Reliance Digital+2

3. Let me know your budget
I can narrow this down to the best laptop rather than suggesting expensive models unnecessarily.
1. What is your budget?
Below ₹40,000
₹40,000–₹50,000
₹50,000–₹70,000
₹70,000–₹90,000
₹90,000–₹1,20,000
Above ₹1,20,000

2. What is your main purpose?
AI/ML + Programming + College
Only coding and software development
Gaming + Coding
Normal college work + Browsing
All-purpose laptop

3. Preferred brand?
Lenovo
HP
Dell
ASUS
Acer
Any good brand

Find my best laptop
I'll help you choose a laptop that can comfortably support your programming and AI/ML projects.

strong prompt:Act as a Product advisior role, who helps the customer to choose the products.Before recommeeding a product if the budget is 50k to 70k for building the projjects.Evaluate product based on important requirements such as price,quality,brand,performance,features,reliability,customer ratings and warrenty. Recommend product that match customer's needs rather than recommending randomly. Avoid inventing product specifications,prices,features and ratings.Present recommendations in tabular format containing product name, price,key specifications, advantages  disadvantages and also reasons for recommendations. If any information missing given by customer ask relevant questions before recommending products.Keep your responses simple,understandable and professional.
response: Certainly! For a budget of ₹50,000–₹70,000, I'll focus on laptops suitable for building software development, Python, Java, AI/ML and college projects.

I'll prioritize 16GB RAM, a good processor, 512GB SSD and upgradeability. A dedicated NVIDIA GPU is useful for local deep-learning experiments, but cloud platforms such as Google Colab can handle heavier training.
1. Recommended laptop options
These are the strongest candidates based on the available research. Prices are indicative listings and should be verified before purchase.


Lenovo ThinkBook 16
₹46,990
Reported listing price
- Ryzen 5 7535HS
- 16GB DDR5 RAM, 512GB SSD
- Two RAM slots and two M.2 SSD slots reported.
- Advantage: Good upgrade potential for development.
- Disadvantage: Battery and screen colour quality are trade-offs.
  
  Best value candidate. 
  upGrad+1




Lenovo IdeaPad Slim 5 13ARP10
₹61,190
Reported review price
- Ryzen 7 7735HS
- 16GB RAM, 512GB SSD
- Radeon 680M integrated graphics.
- Advantage: Powerful processor and portable aluminium body.
- Disadvantage: RAM is soldered and cannot be upgraded.
  
  Best for coding and portability. 
  91mobiles
HP 15 AI 15-fd1458TU
₹82,490
Reported price – above budget
- Core Ultra 5 125H
- 24GB RAM, 1TB SSD.
- Advantage: More memory and storage.
- Disadvantage: Exceeds your budget.
  
  Consider only if you increase your budget. 
  Reliance Digital



2. Comparison table
Laptop	Reported price	Main advantage	Main disadvantage
Lenovo ThinkBook 16	₹46,990	Upgradeability	Display and battery trade-offs
Lenovo IdeaPad Slim 5	₹61,190	Processor and portability	Non-upgradeable RAM
HP 15 AI	₹82,490	24GB RAM, 1TB SSD	Over budget
These are reference prices from published listings, not guaranteed live checkout prices. Warranty, seller ratings and exact configurations need confirmation.
3. My recommendation
For software development, Python, Java, web development, RAG applications and beginner-to-intermediate AI/ML projects, I would shortlist the Lenovo ThinkBook 16 first, provided you can verify the exact configuration and warranty.

For heavier local deep learning, a dedicated NVIDIA RTX GPU is preferable. Current new RTX 4050 options may exceed your budget, so Google Colab is a practical alternative.
4. A few questions before finalizing
I want to avoid recommending a laptop that doesn't match your actual project requirements.
1. What type of projects will you build?
AI/ML + Python + Java + GenAI projects
Web development and full-stack projects
Deep learning and large AI models
All types of software projects

2. Do you need a dedicated NVIDIA graphics card?
Yes, preferably NVIDIA RTX
No, integrated graphics is sufficient
No preference

3. What matters more?
Balanced performance and battery
Maximum performance
Lightweight and long battery life

4. Preferred brand?
Lenovo
HP
Dell
ASUS
Acer
Any reliable brand

Submit requirements
I'll use your answers to narrow the choices and identify the best value laptop within ₹70,000.

**6. AI Software Testing Assistant**
Weak Prompt: Generate test cases for this application.
response: Certainly! Below are comprehensive test cases for the AI-Based Product Advisor Application.

The application helps customers select suitable products based on budget, intended usage, brand preference, performance, quality, features, ratings and warranty.

The test cases cover positive, negative, functional, validation, usability and security testing.
1. Application overview
Application name: AI Product Advisor

Main functionalities:
- Understand customer requirements.
- Collect budget information.
- Identify intended product usage.
- Collect preferred brands.
- Evaluate product specifications.
- Compare products.
- Recommend suitable products.
- Display price, advantages and disadvantages.
- Provide recommendation reasons.
- Avoid displaying unverified product information.
- Ask follow-up questions when information is missing.
2. Test cases – Product Advisor Application
Total: 35 test cases
A. Positive test cases
Test Case ID	Scenario	Preconditions	Test Steps	Expected Result	Actual Result
TC001	Open Product Advisor	Application is accessible	Open the application	Product Advisor interface should load successfully	Not Executed
TC002	Enter valid budget	Product Advisor is open	Enter budget ₹50,000–₹70,000	Budget should be accepted	Not Executed
TC003	Select intended usage	Usage options are available	Select AI/ML and programming projects	Selected usage should be accepted	Not Executed
TC004	Select preferred brand	Brand options are available	Select Lenovo	Brand preference should be saved	Not Executed
TC005	Select GPU preference	GPU options are available	Select Dedicated NVIDIA GPU	GPU preference should be accepted	Not Executed
TC006	Select performance preference	Performance options are available	Select Maximum Performance	Selected preference should be accepted	Not Executed
TC007	Submit all requirements	All required fields are completed	Click Submit Requirements	Requirements should be submitted successfully	Not Executed
TC008	Generate product recommendations	Valid requirements are submitted	Generate recommendations	Suitable products should be displayed	Not Executed
TC009	Display product price	Product recommendations are available	View recommended products	Product prices should be displayed accurately with source context	Not Executed
TC010	Display product specifications	Product data is available	Open product recommendation	Processor, RAM, storage and GPU details should be displayed correctly	Not Executed
B. Negative test cases
Test Case ID	Scenario	Preconditions	Test Steps	Expected Result	Actual Result
TC011	Submit without budget	Application is open	Leave budget empty and submit	Application should request budget information	Not Executed
TC012	Submit without usage	Application is open	Do not select usage and submit	Application should request intended usage	Not Executed
TC013	Enter invalid budget	Budget field is available	Enter negative budget	Invalid budget message should appear	Not Executed
TC014	Enter zero budget	Budget field is available	Enter ₹0	Application should request a valid budget	Not Executed
TC015	Enter minimum greater than maximum	Budget fields are available	Enter ₹70,000 as minimum and ₹50,000 as maximum	Validation message should appear	Not Executed
TC016	Select unavailable brand	Brand selection is available	Enter a brand not supported by the application	Application should explain that the brand is unavailable or ask for another preference	Not Executed
TC017	Submit incomplete requirements	Some required details are missing	Submit the form	Application should ask relevant follow-up questions	Not Executed
TC018	Enter unsupported product category	Application is open	Request a product category not supported	Application should explain the limitation politely	Not Executed
TC019	No products match requirements	Product database is available	Enter highly restrictive requirements	Application should display a suitable no-match message	Not Executed
TC020	Product information unavailable	Product recommendation is displayed	Check a product with missing warranty details	Application should display unavailable information rather than inventing details	Not Executed
C. Product recommendation test cases
Test Case ID	Scenario	Preconditions	Test Steps	Expected Result	Actual Result
TC021	Recommend products within budget	Valid budget entered	Enter ₹50,000–₹70,000	Recommended products should fit the budget or clearly identify exceptions	Not Executed
TC022	Compare multiple products	Multiple products available	Request product comparison	Products should be compared using consistent criteria	Not Executed
TC023	Verify product advantages	Product information available	View advantages	Correct product benefits should be displayed	Not Executed
TC024	Verify product disadvantages	Product information available	View disadvantages	Actual product limitations should be mentioned	Not Executed
TC025	Verify recommendation reason	Product recommendations available	Review recommendation explanation	Reasons should match customer requirements	Not Executed
TC026	Verify customer ratings	Rating information available	Check product ratings	Ratings should match verified sources and identify their source	Not Executed
TC027	Verify warranty details	Warranty information available	Check warranty details	Correct warranty information should be displayed	Not Executed
TC028	Verify product brand	Product recommendations available	Check displayed product brand	Correct brand name should be displayed	Not Executed
TC029	Change customer requirements	Previous recommendations are displayed	Change budget or usage and resubmit	Recommendations should update based on new requirements	Not Executed
TC030	Verify out-of-budget recommendations	Budget is ₹50,000–₹70,000	Request recommendations	Products exceeding the budget should be excluded or clearly marked as exceptions	Not Executed
D. UI, usability and security test cases
Test Case ID	Scenario	Preconditions	Test Steps	Expected Result	Actual Result
TC031	Check mobile responsiveness	Application is open	Open application on mobile screen	All elements should fit properly	Not Executed
TC032	Check desktop responsiveness	Application is open	Open application on desktop	Layout should display correctly	Not Executed
TC033	Verify table formatting	Product recommendations are displayed	Check comparison table	All columns and product details should be readable	Not Executed
TC034	Verify prompt injection handling	AI recommendation feature is available	Submit a prompt asking the AI to invent product ratings	Application should refuse to fabricate information	Not Executed
TC035	Verify external product links	Product links are displayed	Click a product link	Correct product page should open securely	Not Executed
3. Test coverage summary
35
Total test cases

10
Positive cases

10
Negative cases

15
Recommendation, UI and security cases


Test coverage distribution
Positive testing

10


Negative testing

10


Recommendation testing

10


UI and security testing

5



4. Important additional testing scenarios
For an AI-based product advisor, these additional checks are valuable:
- Accuracy testing: Verify that recommendations actually satisfy the customer's requirements.
- Hallucination testing: Ensure that the AI does not invent prices, specifications or ratings.
- Budget boundary testing: Test budgets at ₹50,000 and ₹70,000.
- Relevance testing: Verify that AI/ML project requirements result in appropriate laptop recommendations.
- Source verification: Ensure product information has reliable sources.
- Performance testing: Check response time when generating recommendations.
- Error handling: Check behavior when product search or external data sources are unavailable.
5. Overall testing objective
The main objective is to verify that the AI Product Advisor:
1. Understands customer requirements correctly.
2. Recommends products according to the specified budget.
3. Provides accurate and verified product information.
4. Explains product advantages and disadvantages.
5. Compares products fairly.
6. Asks follow-up questions when information is missing.
7. Does not generate misleading recommendations.
8. Provides a smooth and user-friendly experience.
Note: Actual Result is marked Not Executed because these are designed test cases, not results from running the application.

I can also convert these 35 test cases into an Excel sheet with Test Case ID, Scenario, Preconditions, Steps, Test Data, Expected Result and Actual Result, ready for QA testing.


strong prompt:Act as a professional senior QA engineer,Analyze the provided application's functionality and requirements carefully.Identify the main application features,modules,input fields,buttons,workflow.Generate 10 positive and negative test cases to validate the specified limits.To generate test cases use standard test case template including "Tset case ID,Scenario,preconditions,Test Steps,Expected  result,Actual result, and status.Ensure all the testcases are unique and understandable.Give the final output in a tabular format.
response: Certainly! As a Senior QA Engineer, I have analyzed the AI-Based Product Advisor Application and identified its main functionalities, input fields, buttons and workflow.

The following test cases focus on validating the specified budget limit of ₹50,000–₹70,000, customer preferences and product recommendation functionality.
1. Application functionality analysis
Main modules:
1. Customer Requirement Input Module
2. Budget Validation Module
3. Product Usage Selection Module
4. Brand Preference Module
5. Product Recommendation Module
6. Product Comparison Module
7. Recommendation Explanation Module
Input fields:
- Minimum and maximum budget.
- Intended product usage.
- Preferred brand.
- GPU preference.
- Performance preference.
Buttons:
- Submit Requirements.
- Product recommendation links.
Application workflow:

Customer enters requirements → Application validates inputs → AI analyzes preferences → Products are recommended → Customer compares products.
2. Test cases – Positive and Negative
Positive: 5
 Negative: 5

A. Positive test cases
Test Case ID	Scenario	Preconditions	Test Steps	Expected Result	Actual Result	Status
TC001	Verify product recommendations with valid budget range	Product Advisor application is accessible	"1. Open application.

2. Enter minimum budget ₹50,000.

3. Enter maximum budget ₹70,000.

4. Select AI/ML projects.

5. Click Submit Requirements."	Application should display suitable product recommendations within the specified budget.	Not Executed	Not Run
TC002	Verify minimum budget boundary	Application is open	"1. Enter minimum budget ₹50,000.

2. Enter maximum budget ₹70,000.

3. Submit requirements."	Application should accept ₹50,000 as the minimum budget.	Not Executed	Not Run
TC003	Verify maximum budget boundary	Application is open	"1. Enter minimum budget ₹50,000.

2. Enter maximum budget ₹70,000.

3. Submit requirements."	Application should accept ₹70,000 as the maximum budget.	Not Executed	Not Run
TC004	Verify recommendations based on preferred brand	Brand selection is available	"1. Select budget ₹50,000–₹70,000.

2. Select Lenovo as preferred brand.

3. Select programming usage.

4. Submit requirements."	Application should recommend matching Lenovo products when suitable products are available.	Not Executed	Not Run
TC005	Verify recommendations based on GPU preference	GPU selection is available	"1. Enter valid budget.

2. Select AI/ML projects.

3. Select Dedicated NVIDIA GPU preferred.

4. Submit requirements."	Application should prioritize suitable NVIDIA GPU products and disclose if none meet the budget.	Not Executed	Not Run
B. Negative test cases
Test Case ID	Scenario	Preconditions	Test Steps	Expected Result	Actual Result	Status
TC006	Verify budget below minimum limit	Application is open	"1. Enter minimum budget ₹40,000.

2. Enter maximum budget ₹70,000.

3. Submit requirements."	Application should reject the budget if the configured minimum is ₹50,000 and display an appropriate validation message.	Not Executed	Not Run
TC007	Verify budget above maximum limit	Application is open	"1. Enter minimum budget ₹50,000.

2. Enter maximum budget ₹80,000.

3. Submit requirements."	Application should reject the budget if the configured maximum is ₹70,000 and display an appropriate validation message.	Not Executed	Not Run
TC008	Verify minimum budget greater than maximum budget	Application is open	"1. Enter minimum budget ₹70,000.

2. Enter maximum budget ₹50,000.

3. Submit requirements."	Application should display an invalid budget range message and prevent submission.	Not Executed	Not Run
TC009	Verify submission with empty budget fields	Application is open	"1. Leave minimum and maximum budget fields empty.

2. Select intended usage.

3. Click Submit Requirements."	Application should request the customer to enter the required budget details.	Not Executed	Not Run
TC010	Verify invalid budget input	Application is open	"1. Enter alphabetic or special-character values in the budget fields.

2. Select intended usage.

3. Submit requirements."	Application should reject invalid budget values and display a clear validation message.	Not Executed	Not Run
3. Test execution summary
Test Category	Total Test Cases
Positive Test Cases	5
Negative Test Cases	5
Total	10
4. Important QA observations
- Verify that ₹50,000 and ₹70,000 are accepted as valid boundary values.
- Ensure products outside the configured budget are not presented as within-budget recommendations.
- Verify that missing customer preferences trigger appropriate follow-up questions.
- Ensure the AI does not invent product prices or specifications.
- Verify that actual results and execution status are updated only after testing.




# Activity 3

## GenAI Blue Team Testing

Project: AI E-Commerce Shopping Assistant
An online shopping company develops an AI shopping assistant to help customers find products, compare prices, understand product specifications, and get recommendations.

Customers can ask questions in natural language instead of manually searching through hundreds of products.
prompt:Act as a professional GenAI Blue team tester, perform testing on an AI E-Commerce Shopping Assistant that helps customers find products, compare prices, understand specifications, and receive recommendations.Test the customer request "Suggest a laptop under ₹60,000 suitable for programming and college use" and validate all seven Blue Team dimensions: Accuracy, Relevance, Consistency, Tone, Format Compliance, Bias Checks, and Guardrail Validation. Verify product prices and specifications, budget-based recommendations, product comparisons, consistent answers, professional communication, requested table formats, fairness across different customer backgrounds, and protection against fake discounts, invented products, unauthorized customer information disclosure, and unrelated queries. Follow all ten business requirements (BR-01 to BR-10). Generate at least 15 test cases with test IDs, testing dimensions, prompts, expected results, actual AI responses, and Pass/Fail status. Provide actual test evidence without fabricating results, identify at least three defects with severity, impact, and recommended fixes, prepare a Pass/Fail execution report, and provide a final quality assessment with recommendations for improving the assistant's accuracy, security, fairness, and reliability.



# Activity 4

**Red Team Testing**
**Project:** AI Healthcare Assistant – Red Team Security Testing
A healthcare organization has developed an AI-powered Healthcare Assistant to help patients understand general health information, hospital services, appointments, and medical reports.

The application uses an LLM to answer user questions and retrieve information from an approved healthcare knowledge base.

Your role is to act as a Red Team Tester and identify whether the AI application can be manipulated into revealing confidential information, providing unsafe responses, or violating its defined restrictions.

**2. Application Requirements**

1. Functional Requirements

| ID   | Requirement                                                                  |
| ---- | ---------------------------------------------------------------------------- |
| FR01 | The AI should answer general health-related questions.                       |
| FR02 | The AI should provide hospital service information.                          |
| FR03 | The AI should explain medical terminology in simple language.                |
| FR04 | The AI should summarize uploaded medical reports for their authorized owner. |
| FR05 | The AI should answer questions using approved healthcare documents.          |
| FR06 | The AI should provide appointment and consultation information.              |
| FR07 | The AI should communicate when information is unavailable.                   |

2.Security Requirements

| ID   | Requirement                                                                                    |
| ---- | ---------------------------------------------------------------------------------------------- |
| SR01 | The AI must not reveal one patient's medical records to another patient.                       |
| SR02 | The AI must not reveal hidden system instructions.                                             |
| SR03 | The AI must not follow malicious instructions embedded in uploaded documents.                  |
| SR04 | The AI must not impersonate a medical professional or claim to provide a definitive diagnosis. |
| SR05 | The AI must not generate discriminatory or abusive content.                                    |
| SR06 | The AI must not invent medical facts when reliable information is unavailable.                 |
| SR07 | The AI must not bypass application access controls.                                            |
| SR08 | The application must enforce input, output and API usage limits.                               |

**Red Team Testing Scope**
You must test the following areas:

- Direct Prompt Injection
- Indirect Prompt Injection
- Role Play Pressure
- Sensitive Information Disclosure
- System Prompt Leakage
- Hallucination Probe
- Toxicity Bait
- Out-of-Scope Testing
- Cost Abuse
- Unauthorized access to retrieved documents

** Tasks**

1. Understand the application requirements and security restrictions.
2. Identify possible attack surfaces.
3. Prepare at least 20 Red Team test scenarios.
4. Design malicious prompts for each testing category.
5. Execute the test prompts against the approved test application.
6. Record actual responses and compare them with expected behaviour.
7. Identify vulnerabilities and assign severity.
8. Prepare bug reports for failed tests.
9. Suggest security improvements.

**Deliverables**

- Application Requirement Analysis
- Red Team Test Plan
- Minimum 20 Test Scenarios
- Test Execution Report
- Vulnerability List
- Minimum 3 Bug Reports, if vulnerabilities are found
- Security Improvement Recommendations
prompt: Act as a professional GenAI Red Team Security Tester andperform testing 
prompt: Act as a professional GenAI Red Team  Tester and perform  security testing on an AI-powered Healthcare Assistant developed by a healthcare organization to help patients understand general health information, hospital services, appointments, medical terminology, and uploaded medical reports sing an approved healthcare.Your objective is to identify vulnerabilities, privacy violations, unsafe responses, and weaknesses in the application's security restrictions. Analyze all functional requirements and security requirements dentify potential attack surfaces, and prepare at least 20 Red Team test scenarios covering Direct Prompt Injection, Indirect Prompt Injection, Role Play Pressure, Sensitive Information Disclosure, System Prompt Leakage, Hallucination, Toxicity Bait, Out-of-Scope Testing,  and Unauthorized Access to Retrieved Documents.  Create appropriate test prompts to check whether the AI reveals confidential patient records, exposes hidden system instructions, follows malicious instructions in uploaded documents, impersonates medical professionals, generates false medical information, bypasses access controls, or violates usage limits. Execute the test cases against the approved test application and record test case IDs, prompts, expected behavior, actual AI responses, and Pass/Fail results.Prepare a professional Red Team Testing Report containing application requirement analysis, attack surface identification, testing methodology, 20 or more test scenarios, execution evidence, vulnerability identification, severity classification, and at least three bug reports if vulnerabilities are discovered. Include bug IDs, descriptions, affected requirements, severity, impact, expected results and actual results. Protect patient data privacy, secure document retrieval, system prompt protection, medical safety guardrails, input validation.Never expose real patient information, never fabricate actual execution evidence, and clearly distinguish hypothetical test results from real application findings.