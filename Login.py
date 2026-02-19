# page login
<?php
session_start();

// JIKA SUDAH LOGIN, LANGSUNG KE DASHBOARD
if (isset($_SESSION['login'])) {
    header("Location: index.php");
    exit;
}
?>
<!DOCTYPE html>
<html lang="id">


<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Login | TETEG - Tegal Travel Go</title>
    
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.1/font/bootstrap-icons.css">

    <style>
        body {
            font-family: 'Poppins', sans-serif;
            background: linear-gradient(135deg, #f1f4f9 0%, #d7e3f1 100%);
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0;
        }

        .login-card {
            background: white;
            padding: 40px;
            border-radius: 20px;
            box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
            width: 100%;
            max-width: 400px;
            border: none;
        }

        .brand-logo {
            background: linear-gradient(135deg, #0d6efd 0%, #0a58ca 100%);
            width: 60px;
            height: 60px;
            border-radius: 15px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 20px;
            box-shadow: 0 8px 15px rgba(13, 110, 253, 0.3);
        }

        .brand-logo img {
            width: 36px;
            height: 36px;
            object-fit: contain;
        }


        .login-title {
            font-weight: 700;
            color: #333;
            text-align: center;
            margin-bottom: 5px;
        }

        .login-subtitle {
            color: #6c757d;
            text-align: center;
            font-size: 0.85rem;
            margin-bottom: 30px;
        }

        .form-label {
            font-size: 0.8rem;
            font-weight: 600;
            color: #495057;
            margin-bottom: 8px;
        }

        .form-control {
            border-radius: 10px;
            padding: 12px 15px;
            font-size: 0.9rem;
            border: 1px solid #dee2e6;
            background-color: #f8f9fa;
        }

        .form-control:focus {
            box-shadow: 0 0 0 4px rgba(13, 110, 253, 0.1);
            border-color: #0d6efd;
            background-color: white;
        }

        .btn-login {
            background: linear-gradient(135deg, #0d6efd 0%, #0a58ca 100%);
            border: none;
            padding: 12px;
            border-radius: 10px;
            font-weight: 600;
            font-size: 0.95rem;
            margin-top: 10px;
            transition: all 0.3s;
        }

        .btn-login:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(13, 110, 253, 0.4);
        }

        .footer-text {
            text-align: center;
            margin-top: 25px;
            font-size: 0.75rem;
            color: #adb5bd;
        }
    </style>
</head>

<body>
    
    <div class="login-card">
        <div class="brand-logo">
            <svg width="35" height="35" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg">
                <path d="M30 70L50 30L70 70H30Z" stroke="white" stroke-width="8" stroke-linejoin="round" />
                <path d="M45 50L55 50" stroke="white" stroke-width="8" stroke-linecap="round" />
            </svg>
        </div>

        <h3 class="login-title">Selamat Datang</h3>
        <p class="login-subtitle">Silakan masuk ke akun admin TETEG</p>

        <!-- Form Login -->
        <form action="proses_login.php" method="POST" autocomplete="off">
            <div class="mb-3">
                <label class="form-label text-uppercase">Username</label>
                <div class="input-group">
                    <span class="input-group-text bg-light border-end-0" style="border-radius: 10px 0 0 10px;">
                        <i class="bi bi-person text-muted"></i>
                    </span>
                    <input type="text" 
                           name="username" 
                           class="form-control border-start-0" 
                           placeholder="Masukkan username" 
                           autocomplete="off  
                           required 
                           style="border-radius: 0 10px 10px 0;>
                </div>
            </div>

            <div class="mb-4">
                <label class="form-label text-uppercase">Password</label>
                <div class="input-group">
                    <span class="input-group-text bg-light border-end-0" style="border-radius: 10px 0 0 10px;">
                        <i class="bi bi-lock text-muted"></i>
                    </span>
                    <input type="password" name="password"
                     class="form-control border-start-0" 
                     placeholder="••••••••"
                     autocomplete="new-password" 
                     required
                     style="border-radius: 0 10px 10px 0;">
                </div>
            </div>

            <button type="submit" class="btn btn-primary w-100 btn-login">
                Masuk Sekarang
            </button>
        </form>

        <div class="footer-text">
            &copy; 2024 TETEG - Tegal Travel Go. All Rights Reserved.
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>

</html>
