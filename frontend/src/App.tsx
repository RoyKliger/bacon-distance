import React, { useState } from "react";
import { calculateBacon } from "./api";
import { Container, Row, Col, Form, Button, Alert } from "react-bootstrap";
import "bootstrap/dist/css/bootstrap.min.css";

function App() {
  const [actor, setActor] = useState("");
  const [result, setResult] = useState<any>(null);
  const [lastSearchedActor, setLastSearchedActor] = useState("");

  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const data = await calculateBacon(actor);
    setResult(data);
    setLastSearchedActor(actor);
  };

  return (
    <Container className="mt-5">
      <Row className="justify-content-center">
        <Col md={6}>
          <h2 className="text-center mb-5">Bacon Distance Calculator</h2>

          <Form onSubmit={handleSubmit} className="d-flex gap-2 mb-4">
            <Form.Control
              type="text"
              value={actor}
              onChange={(e) => setActor(e.target.value)}
              placeholder="Enter actor name..."
              required
            />
            <Button type="submit" variant="primary">
              Calculate
            </Button>
          </Form>

          {result?.distance !== undefined && (
            <Alert variant="success">
              {lastSearchedActor} has a Bacon distance of {result.distance}.
            </Alert>
          )}
          {result?.error && <Alert variant="danger">{result.error}</Alert>}
        </Col>
      </Row>
    </Container>
  );
}

export default App;
