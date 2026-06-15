import React, { useState } from 'react';
import 'bootstrap/dist/css/bootstrap.min.css';

const Register = () => {
    const [formData, setFormData] = useState({
        username: '',
        firstName: '',
        lastName: '',
        email: '',
        password: ''
    });

    const handleChange = (e) => {
        setFormData({ ...formData, [e.target.name]: e.target.value });
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        console.log("Registration Data Submitted:", formData);
        // Logic gọi API đăng ký sẽ được tích hợp ở các bước sau
    };

    return (
        <div class="container mt-5" style={{ maxWidth: '500px' }}>
            <div class="card p-4 shadow-sm">
                <h2 class="text-center mb-4">Sign-up</h2>
                <form onSubmit={handleSubmit}>
                    <div class="mb-3">
                        <label class="form-label">Username</label>
                        <input type="text" class="form-control" name="username" placeholder="Enter Username" value={formData.username} onChange={handleChange} required />
                    </div>
                    <div class="mb-3">
                        <label class="form-label">First Name</label>
                        <input type="text" class="form-control" name="firstName" placeholder="Enter Firstname" value={formData.firstName} onChange={handleChange} required />
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Last Name</label>
                        <input type="text" class="form-control" name="lastName" placeholder="Enter Lastname" value={formData.lastName} onChange={handleChange} required />
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Email</label>
                        <input type="email" class="form-control" name="email" placeholder="Enter Email" value={formData.email} onChange={handleChange} required />
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Password</label>
                        <input type="password" class="form-control" name="password" placeholder="Enter Password" value={formData.password} onChange={handleChange} required />
                    </div>
                    <button type="submit" class="btn btn-primary w-100">Register</button>
                </form>
            </div>
        </div>
    );
};

export default Register;