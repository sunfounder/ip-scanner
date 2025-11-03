import enlighten
import socket
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed

# 要搜索的端口列表
PORTS = ["22"]
# 要搜索的网段
IPS = ["192.168.18.1", "192.168.100.1"]

class IPScanner:
    def __init__(self, ports: list = PORTS, ips: list = IPS, raw_output: bool = False, max_workers: int = 50):
        self.finished_count = 0
        self.result = []  # 保持列表类型
        self.ports = ports
        self.ips = ips
        self.raw_output = raw_output
        self.manager = None
        self.progress_bar = None
        self.max_workers = max_workers
        logging.basicConfig(level=logging.INFO, format='%(message)s')
        self.log = logging.getLogger(__name__)
        self.log.info(f"初始化扫描器，端口: {self.ports}, 网段: {self.ips}, 最大线程数: {self.max_workers}")
        
        if not self.raw_output:
            self.manager = enlighten.get_manager()
            # 测试管理器是否正常工作
            self.log.info("初始化扫描器完成，准备开始扫描...")

    def test_port(self, ip: str, port: str):
        """测试指定IP上的指定端口是否开放"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex((ip, int(port)))
            sock.close()
            
            if result == 0:  # 端口开放
                try:
                    hostname = socket.gethostbyaddr(ip)[0]
                except (socket.herror, socket.gaierror):
                    hostname = "Unknown"
                
                # 打印结果（确保执行到这里）
                output = f"{ip:>18} : {port:<5} | {hostname}"
                self.log.info(output)
                
                # 存储结果（列表append，与初始化一致）
                self.result.append({
                    "ip": ip,
                    "port": port,
                    "hostname": hostname
                })
                return True
            return False
        except Exception as e:
            # 捕获并显示错误，便于调试
            error_msg = f"扫描 {ip}:{port} 出错: {str(e)}"
            if self.raw_output:
                print(error_msg)
            else:
                self.log.info(error_msg)
            return False
        finally:
            # 更新进度条
            if not self.raw_output and self.progress_bar:
                self.progress_bar.update()

    def get_ip_list(self):
        """获取指定网段的IP列表（增加调试输出）"""
        ip_list = []
        for ip in self.ips:
            parts = ip.split(".")
            if len(parts) != 4:
                if self.manager:
                    self.log.info(f"跳过无效IP格式: {ip}")
                continue
            
            try:
                # 验证IP各部分是否为数字
                for part in parts:
                    int(part)
                
                # 生成网段内所有IP（x.x.x.1 到 x.x.x.254）
                base_ip = ".".join(parts[:3])
                new_ips = [f"{base_ip}.{i}" for i in range(1, 255)]
                ip_list.extend(new_ips)
                if self.manager:
                    self.log.info(f"生成网段 {base_ip}.0/24 的IP列表，共{len(new_ips)}个IP")
            except ValueError:
                ip_list.append(ip)
                if self.manager:
                    self.log.info(f"IP格式非标准网段，直接添加: {ip}")
        
        # 去重并返回
        unique_ips = list(set(ip_list))
        if self.manager:
            self.log.info(f"最终IP列表共 {len(unique_ips)} 个IP")
        return unique_ips

    def start(self):
        """开始扫描"""
        ips = self.get_ip_list()
        total_tasks = len(ips) * len(self.ports)
        self.result = []  # 重置为列表（与初始化一致）
        self.finished_count = 0
        
        if not self.raw_output and self.manager:
            self.progress_bar = self.manager.counter(
                total=total_tasks, 
                desc="扫描进度", 
                unit="任务",
                color="green"
            )
            self.log.info(f"开始扫描，总任务数: {total_tasks}")
        
        # 使用线程池执行任务
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = [
                executor.submit(self.test_port, ip, port)
                for ip in ips
                for port in self.ports
            ]
            
            # 等待所有任务完成
            for future in as_completed(futures):
                pass
        
        if not self.raw_output and self.manager:
            self.progress_bar.close()
            self.log.info("扫描完成!")
            self.manager.stop()
        
        return self.result
