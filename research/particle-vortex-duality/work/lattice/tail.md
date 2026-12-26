# 时间零磁通的高能谱与联合密度

**研究推导，待复核。** 用[格动量系数](coefficient.md)计算 [时间零磁通双交换子](commutator.md)以上的第一个发散矩。所用测度均为原 GG 配平点的连续真空谱。通过[局部等价](normal.md)可把联合分布的绝对连续性传到每个整数磁荷。

## 截断二阶能量

设 $c_e=e/(2\pi)$，$f\in C_c^\infty(\mathbb R^2;\mathbb R)$，$q_f=Q(f)\Omega$，$d\nu_f(E)=\|P_H(dE)q_f\|^2$，$\Omega$ 为真空。写
$$
         \sigma(f,h)=c_e^2(\nabla f,\nabla h),\qquad
         \sigma_f=\sigma(f,f).
$$
已知 $\int E\,d\nu_f=\sigma_f/2$。有
$$
  \boxed{\quad
     \int_{[0,L]} E^2 d\nu_f(E)
        =\frac{e^2\sigma_f}{16\pi}\log L+o(\log L),\qquad
         \int_{[L,\infty)} E\,d\nu_f(E)\le C_f/L .
        \quad}                                                     \tag{1}
$$
特别 $f\ne0$ 时 $q_f$ 属每个 $0\le s<1$ 的 $\operatorname{Dom}H^s$，不属 $\operatorname{Dom}H$。在[交换子式 (6)](commutator.md)中把第二向量取为 $\Omega$ 后，$B(f)[\,\cdot\,,\Omega]$ 不能由一个 Hilbert 空间向量代表。

**证明。** 时间差 $\tau$ 的真空相关为 $\int e^{-E|\tau|}d\nu_f(E)$。由间隙没有零能量原子，其时间 Fourier 变换是
$$
          S_f(\omega)=\int\frac{2E}{E^2+\omega^2}\,d\nu_f(E).
$$
水平测试按时间平滑后等于时空中的时间分量测试。事实上在原格对水平切片取 Riemann 和就是该时空读数，按[闭性 (4) 和二阶界](sector.md#原格的板范数)两片之差的二阶矩至多 $C_f$ 乘时间差。故先固定时间分割再取极限，最后把分割变细即可。

令 $p=(k,\omega)$，$\int_k$ 表 $d^2 k/(2\pi)^2$。对大 $|\omega|$，
$$
  S_f(\omega)
   =c_e^2 \int_k|\widehat f(k)|^2
      \frac{|k|^2}{|k|^2+\omega^2}
      \left(1-\frac{e^2}{16\sqrt{|k|^2+\omega^2}}
                  +\frac{o(1)}{\sqrt{|k|^2+\omega^2}}\right).      \tag{2}
$$
说明余项的来历。以所用格角约定，面协方差的物理乘子是 $c_e^2\Sigma_N(\epsilon p)$ 再取两次星号。对每个紧动量集由[全格动量界 (2)](momentum.md#结论和参数)弱星紧，极限是连续真空协方差乘子。对紧频测试先用 Schwartz 物理测试的采样和 Fourier 折回，超幂下降消去其它频带，$L^2$ 一致界允许用紧支物理测试逼近。由[格动量公式 (1)–(2)](coefficient.md#结论)，在任一固定有界环带 $A e^2<|p|<B$ 上，余项矩阵的二次型在极限被
$$
                \frac{\delta(A)}{|p|}P_{\mathrm{tr}}(p),\qquad
                    \delta(A)\to0
$$
上下夹住，负下界取上式的负号。这里 $\xi(\epsilon p)/\epsilon\to p$，$g^2=e^2\epsilon$，误差可与投影相乘是因为在格上两边都仅作用于恰当面空间。$B$ 可取任意大数。取时间分量即有 (2)，其积分不等式先对几乎处处 $\omega$ 成立，按 $S_f$ 连续性可用于各大频率。

因此
$$
    D(s)=\sigma_f-s^2 S_f(s)
         =\int\frac{2E^3}{E^2+s^2}\,d\nu_f(E)
         =\frac{e^2\sigma_f}{16s}+o(1/s).
\tag{3}
$$
在 (2) 中纯 Maxwell 项的差额为 $O_f(s^{-2})$。$E\ge s$ 时核至少为 $E$，故 (3) 给 (1) 的尾。将 (3) 对 $0<s<L$ 积分得
$$
      \int 2E^2\arctan(L/E)\,d\nu_f(E)
                       =\frac{e^2\sigma_f}{16}\log L+o(\log L).
$$
在 $E>L$ 的贡献至多 $2L\int_{E>L}E\,d\nu_f=O(1)$。$E\le L$ 时把反正切换为 $\pi/2$ 的误差至多 $2L^{-1}\int_{E\le L}E^3d\nu_f=O(1)$，直接用 $D(L)$。这就给出 (1)。

## 真空的等时能量型

取实线性无关的 $f_1,\ldots,f_k\in C_c^\infty(\mathbb R^2)$，$Z=(Q(f_i))_{i=1}^k$，$M=(\sigma(f_i,f_j))_{ij}$ 正定。以 $\mu$ 表 $Z$ 在 $\Omega$ 的联合律。对光滑有界函数 $\phi,\psi$ 及其有界的一、二阶导数，或一方为线性函数，有
$$
 \boxed{\qquad
   \mathcal E(\phi(Z)\Omega,\psi(Z)\Omega)
          =\tfrac12 \int \overline{\nabla\phi}^{\,\mathsf T}
                                         M\nabla\psi\,d\mu .
        \qquad}                                                     \tag{4}
$$
在 Euclidean 真空中写 $\Delta Z=Z_t-Z_0$。由[切片守恒](sector.md#原格的板范数)，$t^{-1/2}\Delta Z$ 是[强脉冲](pulse.md#结论)在空间方向 $\nabla f_i$ 上的板，联合二阶矩插入强趋于 $M$ 乘恒等，固定阶绝对矩有界。特别有界的时间零乘子 $A(Z_0)$ 在一端时
$$
      t^{-1} E A(Z_0)\Delta Z_i\Delta Z_j
                                  \longrightarrow M_{ij}\int A\,d\mu .
$$
对连续柱函数可先取相位，再对 $A$ 用 Cauchy–Schwarz 和四阶矩逼近。时间反射和真空平移不变给
$$
 \big(\phi(Z)\Omega,(1-e^{-tH})\psi(Z)\Omega\big)
             =\tfrac12 E\,\overline{\Delta\phi(Z)}\,\Delta\psi(Z).
$$
Taylor 后余项为 $O(t^{3/2})$。先取两方相同由单调收敛进入型域，再极化即得 (4)。本式不要求水平磁通生成的时间零子空间在 $e^{-tH}$ 下不变。

## 从截断到 Lebesgue 密度

$\mu$ 有 Lebesgue 密度 $\rho$，且欧氏平移 $0<|h|\le1/2$ 时
$$
                \|\rho(\cdot+h)-\rho\|_1
                       \le C |h|\sqrt{1+|\log |h||}.
                                                                    \tag{5}
$$
这一结论对任意有限维数成立。常数依赖所选测试及 $M^{-1}$。

对光滑有界函数 $\psi$，在 (4) 一方取坐标函数。将 $q_{f_i}$ 按 $[0,L]$ 和其余两段分解，第一段把整个 $H$ 放在 $q_{f_i}$ 一侧，第二段各取平方根。由 (1) 及 $M$ 的可逆性，
$$
   \left|\int\nabla\psi\,d\mu\right|
       \le C\left(\sqrt{1+\log L}\,\|\psi\|_\infty+
                                  L^{-1/2}\|\nabla\psi\|_\infty\right)
                           \qquad (L\ge2).
\tag{6}
$$
令 $p_s$ 为标准差 $s$ 的各向同性高斯核，$\rho_s=\mu*p_s$。取 $\psi=p_s*\chi$、$|\chi|\le1$、$L=s^{-2}$，用对偶得
$\|\nabla\rho_s\|_1\le C\sqrt{1+|\log s|}$。又 $\partial_s\rho_s=s\Delta\rho_s$。将 $p_s$ 拆为两份 $p_{s/\sqrt2}$，一个导数放在已平滑的密度，另一个导数放在核，得 $\|\partial_s\rho_s\|_1\le C\sqrt{1+|\log s|}$。故 $\rho_s$ 在 $L^1$ 中趋向 $\rho$，误差至多 $C s\sqrt{1+|\log s|}$，弱极限识别其测度为 $\mu$。取 $s=|h|$ 即得 (5)。

由[有界区域的谱测度](normal.md#有限能量的态)，任意整数荷中的任意向量对这些时间零磁通的联合谱测度也有 Lebesgue 密度。这里没有把 (5) 的定量速率传给任意向量。
