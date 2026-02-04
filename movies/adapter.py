from allauth.account.adapter import DefaultAccountAdapter

class MyAccountAdapter(DefaultAccountAdapter):
    def add_message(self, request, level, message_template, message_context=None, extra_tags=''):
        
        # Chuyển tên file template thành chuỗi để kiểm tra
        # Ví dụ nó sẽ là: 'account/messages/logged_in.txt'
        template_name = str(message_template)

        # 1. Bắt trường hợp Đăng nhập
        if "logged_in.txt" in template_name:
            msg = "Đăng nhập thành công!"
            
        # 2. Bắt trường hợp Đăng xuất
        elif "logged_out.txt" in template_name:
            msg = "Bạn đã đăng xuất thành công. Hẹn gặp lại!"
        
        # 3. Bắt trường hợp Đổi mật khẩu
        elif "password_changed.txt" in template_name:
            msg = "Mật khẩu của bạn đã được thay đổi thành công!"
            
        # 4. Bắt trường hợp Đăng ký thành công / Gửi mail
        elif "email_confirmation_sent.txt" in template_name:
            msg = "Email xác thực đã được gửi. Vui lòng kiểm tra hộp thư."
            
        # 5. Các trường hợp khác: Giữ nguyên mặc định hoặc dịch chung chung
        else:
            # Nếu muốn giữ nguyên nội dung gốc (tiếng Anh) thì dùng dòng dưới:
            # return super().add_message(request, level, message_template, message_context, extra_tags)
            
            # Hoặc muốn đổi hết thành tiếng Việt:
            msg = "Thao tác thành công!"

        # Gửi thông báo tiếng Việt ra màn hình
        # Lưu ý: Ở đây ta truyền 'msg' (chuỗi đã dịch) thay vì 'message_template'
        from django.contrib import messages
        messages.add_message(request, level, msg, extra_tags=extra_tags)