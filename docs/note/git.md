# Git cho nhóm

## Clone lần đầu

```powershell
git clone https://github.com/ThienNguyen62/project-ml.git
cd project-ml
```

Nếu đã clone và đang ở thư mục cha `ml-project`, chạy `cd .\project-ml` trước khi dùng Git.

## Cập nhật main và tạo nhánh

```powershell
git switch main
git pull --ff-only origin main
git switch -c feature/phong-do
```

## Commit và push

```powershell
git status
git add -- src/features.py
git commit -m "Cap nhat cach tinh phong do"
git push -u origin feature/phong-do
```

Thay tên nhánh, file và nội dung commit theo đầu việc. Các lần sau dùng `git push`. Mở pull request vào `main` trên GitHub.

## Xem, chuyển và xóa nhánh

```powershell
git branch -a
git switch feature/phong-do
```

Sau khi pull request được merge:

```powershell
git switch main
git pull --ff-only origin main
git branch -d feature/phong-do
```
