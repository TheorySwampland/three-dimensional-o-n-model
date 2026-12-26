# 调和及二阶混合判据给出的高斯自由场

**研究推导，待复核。** 在[有限二阶矩和调和性 (1)](regression.md#输入)的全部条件下，$\Phi$ 必有中心高斯自由场律
$$
             E e^{i\Phi(f)}=\exp\{-a(f,Gf)/2\} .                    \tag{1}
$$
常数 $a$ 由该律本身的协方差确定。要在另一个格距极限中识别 $a$ 与格距前二阶矩的极限，还需二阶矩的一致可积性。本页不需要原场的四阶矩。

## 短增量不能包含跳跃方差

沿用[切片 (4)–(6)](regression.md#厚板的创新)。固定实横向窗 $h$，先在离零有界的 Fourier 频带工作，取 $0<u\le1$。记
$$
      X_j=X_{ju}(h),\qquad
      \Delta_1=X_1-X_0,\quad
      \Delta_2=X_2-X_1,\quad D=X_2-X_0 .
$$
由协方差，$E D^2+E\Delta_i^2\le C_h u$。对固定 $\eta>0$，有
$$
                  E[D^2\mathbf1_{\{|D|>\eta\}}]
                                       \le C_{h,\eta} u^2 .         \tag{2}
$$
常数在固定频带的有界窗集上一致。

确实给定 $s\le0$ 或 $s\ge2u$ 的两块外部合成的代数，$\Delta_1-D/2$ 的条件方差由 (6) 至多 $C_h u$，条件均值的二范数为 $O_h(u^2)$。后者用 $(2\cosh(uA))^{-1}-1/2=O_h(u^2)$ 乘端点。故
$$
      E[(\Delta_1-D/2)^2\mathbf1_{\{|D|>\eta\}}]
                                 \le C_h u\,P(|D|>\eta)+C_h u^4
                                 \le C_{h,\eta}u^2 .
$$
另一方面，给定 $s\ge u$，反向用 (5)，$\Delta_1$ 的条件方差至多 $C_h u$，条件均值的二范数至多 $C_h u$。因而
$$
     E[\Delta_1^2\mathbf1_{\{|\Delta_2|>\eta/4\}}]\le C_{h,\eta}u^2.
$$
在 $|D|>\eta$ 上，或 $|\Delta_1-D/2|\ge|D|/4$，或 $|\Delta_1|,|\Delta_2|>|D|/4$。合并即得 (2)。同样的估计适用于从任意起点读出的长度 $2u$ 的增量。

## 条件特征函数

记 $\mathscr F_s$ 为截至时间 $s$ 的读数。给定 $\delta>0$，写
$$
        I=X_{s+\delta}(h)-X_s(e^{-\delta A}h),\quad
        V_\delta(h)=a\left(h,\frac{1-e^{-2\delta A}}{2A}h\right).
$$
则
$$
        \left\|E(e^{iI}\mid\mathscr F_s)-e^{-V_\delta(h)/2}\right\|_1
                                                   =o(\delta)       \tag{3}
$$
在时间起点和同一频带的有界窗集上一致。由 (5)，零次、一次和二次矩项已给出 $1-V_\delta(h)/2$。由 (2)，$E[I^2\mathbf1_{\{|I|>\eta\}}]=O_{h,\eta}(\delta^2)$，因为 $I$ 与普通增量只差一个二范数 $O_h(\delta)$ 的项。具体当普通增量模小于 $\eta/2$ 而 $|I|>\eta$，后者模最多为这一个差的两倍。故在指数的二阶 Taylor 余项中，先按 $|I|\le\eta$ 付 $O(\eta\delta)$，再付 $O_{h,\eta}(\delta^2)$，先送 $\delta\downarrow0$ 再送 $\eta\downarrow0$ 即得 (3)。

固定 $t>0$，把 $[s,s+t]$ 分成 $n$ 段，$\delta=t/n$。从末段开始用 (3)，每步将 $h$ 换成 $e^{-\delta A}h$。条件期望在一范数中压缩，且指数及确定因子模至多一，故总误差 $n\,o(\delta)\to0$。方差逐段相加为
$$
             \sum_{j=0}^{n-1} V_\delta(e^{-j\delta A}h)=V_t(h).
$$
得到
$$
        E(e^{i X_{s+t}(h)}\mid\mathscr F_s)
                 =\exp\{iX_s(e^{-tA}h)-V_t(h)/2\}.                 \tag{4}
$$
送 $s$ 到过去无穷并保持 $s+t$ 为给定时刻，首项的二范数趋零，得单片为高斯。对多个时刻从后向前用 (4)，所有有限组切片均为联合高斯。由[切片协方差](regression.md#厚板的创新)去掉频带限制。光滑紧支时空测试可用按时间的切片 Riemann 和在负一范数内逼近，故 (1) 成立。
