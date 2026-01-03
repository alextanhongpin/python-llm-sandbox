from llm_sandbox import SandboxSession

with SandboxSession(lang="javascript") as session:
    result = session.run(
        """
const greeting = "Hello from Node.js!";
console.log(greeting);

const axios = require('axios');
console.log("Axios loaded successfully!");
    """,
        libraries=["axios"],
    )
