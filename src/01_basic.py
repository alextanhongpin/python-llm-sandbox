from llm_sandbox import SandboxSession

# Image: ghcr.io/vndee/sandbox-python-311-bullseye
# Create and use a sandbox session
with SandboxSession(lang="python", verbose=True, keep_template=True) as session:
    result = session.run("""
print("Hello from LLM Sandbox!")
print("I'm running in a secure container.")
    """)
    print(result.stdout)
