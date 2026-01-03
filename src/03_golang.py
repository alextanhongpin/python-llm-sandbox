from llm_sandbox import SandboxSession

with SandboxSession(lang="go", verbose=True, keep_template=True) as session:
    result = session.run("""
package main
import "fmt"

func main() {
    fmt.Println("Hello from Go!")
}
    """)
    print(result)
