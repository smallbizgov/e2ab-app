import { useState, useRef, DragEvent, ChangeEvent } from "react";
import { Box, Button, Typography, Alert, Paper } from "@mui/material";
import { CloudUpload as CloudUploadIcon } from "@mui/icons-material";
import styles from "./FileUpload.module.css";

interface FileUploadProps {
  onFileSelect: (file: File) => void;
  acceptedFormats?: string[];
  maxSize?: number; // in bytes
}

function FileUpload({
  onFileSelect,
  acceptedFormats = [".md", ".txt"],
  maxSize = 10 * 1024 * 1024, // 10MB
}: FileUploadProps) {
  const [dragActive, setDragActive] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const fileInputRef = useRef<HTMLInputElement>(null);

  const validateFile = (file: File): boolean => {
    setError(null);

    // Check file type
    const fileExtension = "." + file.name.split(".").pop()?.toLowerCase();
    if (!acceptedFormats.includes(fileExtension)) {
      setError(
        `Invalid file format. Accepted formats: ${acceptedFormats.join(", ")}`
      );
      return false;
    }

    // Check file size
    if (file.size > maxSize) {
      setError(`File size exceeds ${maxSize / (1024 * 1024)}MB limit`);
      return false;
    }

    return true;
  };

  const handleFile = (file: File) => {
    if (validateFile(file)) {
      onFileSelect(file);
    }
  };

  const handleDrag = (e: DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    e.stopPropagation();
    if (e.type === "dragenter" || e.type === "dragover") {
      setDragActive(true);
    } else if (e.type === "dragleave") {
      setDragActive(false);
    }
  };

  const handleDrop = (e: DragEvent<HTMLDivElement>) => {
    e.preventDefault();
    e.stopPropagation();
    setDragActive(false);

    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      handleFile(e.dataTransfer.files[0]);
    }
  };

  const handleChange = (e: ChangeEvent<HTMLInputElement>) => {
    e.preventDefault();
    if (e.target.files && e.target.files[0]) {
      handleFile(e.target.files[0]);
    }
  };

  const onButtonClick = () => {
    fileInputRef.current?.click();
  };

  return (
    <Box>
      <Paper
        elevation={dragActive ? 6 : 2}
        className={`${styles.uploadArea} ${dragActive ? styles.dragActive : ""}`}
        onDragEnter={handleDrag}
        onDragLeave={handleDrag}
        onDragOver={handleDrag}
        onDrop={handleDrop}
        sx={{
          p: 4,
          textAlign: "center",
          border: "2px dashed",
          borderColor: dragActive ? "primary.main" : "grey.300",
          bgcolor: dragActive ? "action.hover" : "background.paper",
          cursor: "pointer",
          transition: "all 0.3s ease",
        }}
        onClick={onButtonClick}
      >
        <CloudUploadIcon sx={{ fontSize: 48, color: "primary.main", mb: 2 }} />
        <Typography variant="h6" gutterBottom>
          Drag and drop your manuscript here
        </Typography>
        <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
          or click to browse files
        </Typography>
        <Typography variant="caption" color="text.secondary">
          Supported formats: {acceptedFormats.join(", ")} (Max:{" "}
          {maxSize / (1024 * 1024)}MB)
        </Typography>
        <input
          ref={fileInputRef}
          type="file"
          accept={acceptedFormats.join(",")}
          onChange={handleChange}
          style={{ display: "none" }}
          title="File Upload"
        />
      </Paper>

      {error && (
        <Alert severity="error" sx={{ mt: 2 }}>
          {error}
        </Alert>
      )}
    </Box>
  );
}

export default FileUpload;
