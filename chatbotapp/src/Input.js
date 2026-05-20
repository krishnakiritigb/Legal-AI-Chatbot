import React, { useState } from 'react';
import { Button, TextField, Grid } from '@mui/material';

const Input = ({ onSend }) => {
    const [message, setMessage] = useState('');

    const handleSend = () => {
        if (message.trim() !== '') {
            onSend(message);
            setMessage('');
        }
    };
    return (
        <>
        <Grid container spacing={2} alignItems="center">
            <Grid item xs={7}>
                <TextField
                    label="Type your message..."
                    variant="outlined"
                    fullWidth
                    value={message}
                    onChange={(e) => setMessage(e.target.value)}
                />
            </Grid>
            <Grid item xs={3} display={'flex'}>
                <Button variant="contained" onClick={handleSend}>Send</Button>
            </Grid>
        </Grid>
        </>
    );
};

export default Input;
