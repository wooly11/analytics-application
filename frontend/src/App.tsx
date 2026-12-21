import { useHealth } from "@/api/health"
import { Badge } from "@/components/ui/badge"
import { Button } from "@/components/ui/button"
import {
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
} from "@/components/ui/card"

function App() {
  const { data, isLoading, isError, refetch, isFetching } = useHealth()

  return (
    <main className="min-h-screen bg-background text-foreground flex items-center justify-center p-6">
      <Card className="w-full max-w-md">
        <CardHeader>
          <CardTitle>Analytics Application</CardTitle>
          <CardDescription>System status</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex items-center justify-between">
            <span>API</span>
            {isLoading ? (
              <Badge variant="secondary">Checking...</Badge>
            ) : isError ? (
              <Badge variant="destructive">Unreachable</Badge>
            ) : (
              <Badge>{data?.status}</Badge>
            )}
          </div>
          <div className="flex items-center justify-between">
            <span>Database</span>
            {isLoading ? (
              <Badge variant="secondary">Checking...</Badge>
            ) : isError ? (
              <Badge variant="destructive">Unknown</Badge>
            ) : (
              <Badge>{data?.database}</Badge>
            )}
          </div>
          <Button
            variant="outline"
            onClick={() => refetch()}
            disabled={isFetching}
          >
            Recheck
          </Button>
        </CardContent>
      </Card>
    </main>
  )
}

export default App
