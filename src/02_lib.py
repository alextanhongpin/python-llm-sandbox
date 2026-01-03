from llm_sandbox import SandboxSession

with SandboxSession(lang="python") as session:
    result = session.run(
        """
import numpy as np

# Create an array
arr = np.array([1, 2, 3, 4, 5])
print(f"Array: {arr}")
print(f"Mean: {np.mean(arr)}")
    """,
        libraries=["numpy"],
    )

    print(result.stdout)
