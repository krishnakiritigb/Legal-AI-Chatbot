// Nav.js
import React from 'react';
import { AppBar, Toolbar, IconButton, Typography } from "@mui/material";
import MenuIcon from '@mui/icons-material/Menu';

const Nav = () => {
    return (
        <AppBar position="static">
            <Toolbar>
                <IconButton
                    edge="start"
                    color="inherit"
                    aria-label="menu"
                    // onClick={toggleLeftMenu} // Call toggleLeftMenu when MenuIcon is clicked
                >
                    <MenuIcon />
                </IconButton>
                <Typography variant="h6" sx={{ flexGrow: 1 }}>
                    Chat Bot Application
                </Typography>
            </Toolbar>
        </AppBar>
    );
};

export default Nav;
