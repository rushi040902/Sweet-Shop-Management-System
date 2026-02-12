import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Button, Form, InputGroup, Badge } from 'react-bootstrap';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';

function Dashboard() {
  const [sweets, setSweets] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [category, setCategory] = useState('');
  const [minPrice, setMinPrice] = useState('');
  const [maxPrice, setMaxPrice] = useState('');
  const { user } = useAuth();

  useEffect(() => {
    fetchSweets();
  }, []);

  const fetchSweets = async () => {
    try {
      const response = await axios.get('/api/api/sweets/');
      setSweets(response.data.results || response.data);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching sweets:', error);
      setLoading(false);
    }
  };

  const handleSearch = async () => {
    try {
      const params = new URLSearchParams();
      if (searchQuery) params.append('q', searchQuery);
      if (category) params.append('category', category);
      if (minPrice) params.append('min_price', minPrice);
      if (maxPrice) params.append('max_price', maxPrice);

      const response = await axios.get(`/api/api/sweets/search/?${params}`);
      setSweets(response.data);
    } catch (error) {
      console.error('Error searching sweets:', error);
    }
  };

  const handlePurchase = async (sweetId, quantity = 1) => {
    try {
      await axios.post(`/api/api/sweets/${sweetId}/purchase/`, { quantity });
      alert('Purchase successful!');
      fetchSweets();
    } catch (error) {
      alert(error.response?.data?.error || 'Purchase failed');
    }
  };

  if (loading) {
    return <div className="text-center p-5">Loading...</div>;
  }

  return (
    <Container className="py-4">
      <div className="hero-section">
        <div className="container text-center">
          <h1 className="display-4 fw-bold mb-3">Welcome to Sweet Shop</h1>
          <p className="lead">Indulge in the finest traditional and modern sweets</p>
        </div>
      </div>

      <Row className="mb-4">
        <Col md={12}>
          <Card>
            <Card.Body>
              <Row>
                <Col md={3}>
                  <Form.Control
                    type="text"
                    placeholder="Search by name..."
                    value={searchQuery}
                    onChange={(e) => setSearchQuery(e.target.value)}
                  />
                </Col>
                <Col md={2}>
                  <Form.Control
                    type="text"
                    placeholder="Category"
                    value={category}
                    onChange={(e) => setCategory(e.target.value)}
                  />
                </Col>
                <Col md={2}>
                  <Form.Control
                    type="number"
                    placeholder="Min Price"
                    value={minPrice}
                    onChange={(e) => setMinPrice(e.target.value)}
                  />
                </Col>
                <Col md={2}>
                  <Form.Control
                    type="number"
                    placeholder="Max Price"
                    value={maxPrice}
                    onChange={(e) => setMaxPrice(e.target.value)}
                  />
                </Col>
                <Col md={3}>
                  <Button variant="primary" onClick={handleSearch} className="w-100">
                    Search
                  </Button>
                  <Button
                    variant="secondary"
                    onClick={fetchSweets}
                    className="w-100 mt-2"
                  >
                    Reset
                  </Button>
                </Col>
              </Row>
            </Card.Body>
          </Card>
        </Col>
      </Row>

      <Row>
        {sweets.map((sweet) => (
          <Col key={sweet.id} md={3} className="mb-4">
            <Card className="sweet-card">
              {sweet.image && (
                <Card.Img
                  variant="top"
                  src={sweet.image}
                  alt={sweet.name}
                />
              )}
              <Card.Body>
                <Card.Title>{sweet.name}</Card.Title>
                <Card.Text>
                  <small className="text-muted">{sweet.category}</small>
                  <br />
                  <strong>₹{sweet.price}</strong>
                  <br />
                  {sweet.quantity > 0 ? (
                    <Badge bg="success">In Stock ({sweet.quantity})</Badge>
                  ) : (
                    <Badge bg="danger">Out of Stock</Badge>
                  )}
                </Card.Text>
                <Button
                  variant="primary"
                  onClick={() => handlePurchase(sweet.id)}
                  disabled={sweet.quantity === 0}
                  className="w-100"
                >
                  {sweet.quantity === 0 ? 'Out of Stock' : 'Purchase'}
                </Button>
              </Card.Body>
            </Card>
          </Col>
        ))}
      </Row>
    </Container>
  );
}

export default Dashboard;