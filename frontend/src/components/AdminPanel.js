import React, { useState, useEffect } from 'react';
import { Container, Row, Col, Card, Button, Form, Modal, Table, Badge } from 'react-bootstrap';
import axios from 'axios';

function AdminPanel() {
  const [sweets, setSweets] = useState([]);
  const [showModal, setShowModal] = useState(false);
  const [editingSweet, setEditingSweet] = useState(null);
  const [formData, setFormData] = useState({
    name: '',
    category: '',
    price: '',
    quantity: '',
  });

  useEffect(() => {
    fetchSweets();
  }, []);

  const fetchSweets = async () => {
    try {
      const response = await axios.get('/api/api/sweets/');
      setSweets(response.data.results || response.data);
    } catch (error) {
      console.error('Error fetching sweets:', error);
    }
  };

  const handleAdd = () => {
    setEditingSweet(null);
    setFormData({ name: '', category: '', price: '', quantity: '' });
    setShowModal(true);
  };

  const handleEdit = (sweet) => {
    setEditingSweet(sweet);
    setFormData({
      name: sweet.name,
      category: sweet.category,
      price: sweet.price,
      quantity: sweet.quantity,
    });
    setShowModal(true);
  };

  const handleSave = async () => {
    try {
      if (editingSweet) {
        await axios.put(`/api/api/sweets/${editingSweet.id}/`, formData);
      } else {
        await axios.post('/api/api/sweets/', formData);
      }
      setShowModal(false);
      fetchSweets();
    } catch (error) {
      alert(error.response?.data || 'Error saving sweet');
    }
  };

  const handleDelete = async (id) => {
    if (window.confirm('Are you sure you want to delete this sweet?')) {
      try {
        await axios.delete(`/api/api/sweets/${id}/`);
        fetchSweets();
      } catch (error) {
        alert('Error deleting sweet');
      }
    }
  };

  const handleRestock = async (id, quantity) => {
    const restockQty = prompt('Enter quantity to restock:');
    if (restockQty) {
      try {
        await axios.post(`/api/api/sweets/${id}/restock/`, {
          quantity: parseInt(restockQty),
        });
        fetchSweets();
      } catch (error) {
        alert(error.response?.data?.error || 'Error restocking');
      }
    }
  };

  return (
    <Container className="py-4">
      <Row className="mb-4">
        <Col>
          <h2>Admin Panel - Sweet Management</h2>
          <Button variant="primary" onClick={handleAdd}>
            Add New Sweet
          </Button>
        </Col>
      </Row>

      <Table striped bordered hover>
        <thead>
          <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Category</th>
            <th>Price</th>
            <th>Quantity</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {sweets.map((sweet) => (
            <tr key={sweet.id}>
              <td>{sweet.id}</td>
              <td>{sweet.name}</td>
              <td>{sweet.category}</td>
              <td>₹{sweet.price}</td>
              <td>
                <Badge bg={sweet.quantity > 0 ? 'success' : 'danger'}>
                  {sweet.quantity}
                </Badge>
              </td>
              <td>
                <Button
                  variant="warning"
                  size="sm"
                  onClick={() => handleEdit(sweet)}
                  className="me-2"
                >
                  Edit
                </Button>
                <Button
                  variant="info"
                  size="sm"
                  onClick={() => handleRestock(sweet.id, sweet.quantity)}
                  className="me-2"
                >
                  Restock
                </Button>
                <Button
                  variant="danger"
                  size="sm"
                  onClick={() => handleDelete(sweet.id)}
                >
                  Delete
                </Button>
              </td>
            </tr>
          ))}
        </tbody>
      </Table>

      <Modal show={showModal} onHide={() => setShowModal(false)}>
        <Modal.Header closeButton>
          <Modal.Title>
            {editingSweet ? 'Edit Sweet' : 'Add New Sweet'}
          </Modal.Title>
        </Modal.Header>
        <Modal.Body>
          <Form>
            <Form.Group className="mb-3">
              <Form.Label>Name</Form.Label>
              <Form.Control
                type="text"
                value={formData.name}
                onChange={(e) =>
                  setFormData({ ...formData, name: e.target.value })
                }
              />
            </Form.Group>
            <Form.Group className="mb-3">
              <Form.Label>Category</Form.Label>
              <Form.Control
                type="text"
                value={formData.category}
                onChange={(e) =>
                  setFormData({ ...formData, category: e.target.value })
                }
              />
            </Form.Group>
            <Form.Group className="mb-3">
              <Form.Label>Price</Form.Label>
              <Form.Control
                type="number"
                step="0.01"
                value={formData.price}
                onChange={(e) =>
                  setFormData({ ...formData, price: e.target.value })
                }
              />
            </Form.Group>
            <Form.Group className="mb-3">
              <Form.Label>Quantity</Form.Label>
              <Form.Control
                type="number"
                value={formData.quantity}
                onChange={(e) =>
                  setFormData({ ...formData, quantity: e.target.value })
                }
              />
            </Form.Group>
          </Form>
        </Modal.Body>
        <Modal.Footer>
          <Button variant="secondary" onClick={() => setShowModal(false)}>
            Cancel
          </Button>
          <Button variant="primary" onClick={handleSave}>
            Save
          </Button>
        </Modal.Footer>
      </Modal>
    </Container>
  );
}

export default AdminPanel;