// 获取书籍重点内容
async function getBookSummary() {
    const bookName = document.getElementById('bookName').value.trim();
    const submitBtn = document.getElementById('submitBtn');
    const btnText = document.getElementById('btnText');
    const btnLoader = document.getElementById('btnLoader');
    const resultSection = document.getElementById('resultSection');
    const errorSection = document.getElementById('errorSection');
    
    // 验证输入
    if (!bookName) {
        showError('请输入书籍名称');
        return;
    }
    
    // 显示加载状态
    submitBtn.disabled = true;
    btnText.style.display = 'none';
    btnLoader.style.display = 'inline-block';
    resultSection.style.display = 'none';
    errorSection.style.display = 'none';
    
    try {
        const response = await fetch('/api/summarize', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ book_name: bookName })
        });
        
        const data = await response.json();
        
        if (data.success) {
            // 显示结果
            document.getElementById('resultTitle').textContent = `《${data.book_name}》重点内容`;
            document.getElementById('resultContent').textContent = data.summary;
            resultSection.style.display = 'block';
            errorSection.style.display = 'none';
        } else {
            showError(data.error || '获取书籍重点内容失败');
        }
    } catch (error) {
        showError('网络错误，请稍后重试');
        console.error('Error:', error);
    } finally {
        // 恢复按钮状态
        submitBtn.disabled = false;
        btnText.style.display = 'inline';
        btnLoader.style.display = 'none';
    }
}

// 显示错误信息
function showError(message) {
    const errorSection = document.getElementById('errorSection');
    const errorMessage = document.getElementById('errorMessage');
    const resultSection = document.getElementById('resultSection');
    
    errorMessage.textContent = message;
    errorSection.style.display = 'block';
    resultSection.style.display = 'none';
}

// 复制到剪贴板
async function copyToClipboard() {
    const content = document.getElementById('resultContent').textContent;
    
    try {
        await navigator.clipboard.writeText(content);
        
        // 显示复制成功提示
        const copyBtn = event.target.closest('.copy-btn');
        const originalText = copyBtn.textContent;
        copyBtn.textContent = '✓ 已复制';
        copyBtn.style.background = '#4caf50';
        copyBtn.style.color = 'white';
        
        setTimeout(() => {
            copyBtn.textContent = originalText;
            copyBtn.style.background = '';
            copyBtn.style.color = '';
        }, 2000);
    } catch (error) {
        alert('复制失败，请手动复制');
    }
}

// 支持回车键提交
document.addEventListener('DOMContentLoaded', function() {
    const bookNameInput = document.getElementById('bookName');
    
    bookNameInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            getBookSummary();
        }
    });
});

