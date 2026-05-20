// LeftMenu.js
import React, { useState } from "react";
import {
  Accordion,
  Typography,
  Button,
  Modal,
  Box,
  Checkbox,
  AccordionDetails,
} from "@mui/material";
import AddIcon from "@mui/icons-material/Add";
import axios from "axios"

const LeftMenu = () => {
  const [isModalOpen, setIsModalOpen] = useState(false);
  const [files, setFiles] = useState([]);
  const handleAdd = () => {
    setIsModalOpen(true);
  };

  const handleCloseModal = () => {
    setIsModalOpen(false);
  };

  // const handleFileDrop = (event) => {
  //   const newFiles = Array.from(event.target.files);
  //   console.log("Dropped files:", newFiles);
  //   // const dropPath = "../../tempFiles"
  //   const customPath = "../../trempFiles";
  //   newFiles.forEach((file) => {
  //     const filePath = `${customPath}/${file.name}`;
  //     fs.copyFileSync(file.path, filePath);
  //   });
  //   setFiles([...files, ...newFiles]);
  //   setIsModalOpen(false);
  // };
  const handleFileDrop = (event) => {
    const selectedFiles = Array.from(event.target.files);
    setFiles([...selectedFiles]);
    setIsModalOpen(false);

    const uploadEndpoint = 'http://localhost:8000/tempFiles';

    if (selectedFiles.length > 0) {
        console.log("inside if");
        selectedFiles.forEach((file) => {
            console.log("inside for each");
            const formData = new FormData();
            formData.append('file', file);

            axios.post(uploadEndpoint, formData, {
                headers: {
                    'Content-Type': 'multipart/form-data',
                },
            })
            .then((response) => {
                console.log('File uploaded successfully:', file.name);
            })
            .catch((error) => {
                console.error('Error uploading file:', file.name, error);
            });
        });
    } else {
        console.log("Inside else");
    }
};

  return (
    <>
      <div style={{ width: 250, height: "80%" }}>
        <>
          <Button onClick={handleAdd}>
            {" "}
            <AddIcon />
            Add Files
          </Button>
        </>

        {files.length === 0 ? (
          <></>
        ) : (
          <>
            {files.map((file, index) => (
              <Accordion>
                <AccordionDetails>
                  <>
                    <Checkbox />
                    <Typography key={index}>{file.name}</Typography>
                  </>
                </AccordionDetails>
              </Accordion>
            ))}
          </>
        )}
      </div>
      <Modal
        open={isModalOpen}
        onClose={handleCloseModal}
        aria-labelledby="modal-title"
        aria-describedby="modal-description"
      >
        <Box
          sx={{
            position: "absolute",
            top: "50%",
            left: "50%",
            transform: "translate(-50%, -50%)",
            bgcolor: "background.paper",
            boxShadow: 24,
            p: 4,
            minWidth: 400,
          }}
        >
          <input type="file" onChange={handleFileDrop} multiple />
          <Button onClick={handleCloseModal}>Close</Button>
        </Box>
      </Modal>
    </>
  );
};

export default LeftMenu;
