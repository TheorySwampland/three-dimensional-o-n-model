# 近非负的正能级在角动量表上的上界

**原格推导，研究推导待复核。** 采用[正侧壁直筒](pillar.md)的 $T,\Omega,c_R,f_m,Z_m,C_m,H$。本页对[自由侧壁](../operator/return.md)也成立。两种情形均无 W 假设。用帽号表示整张横截面的 Fourier 系数，指数向量取遍 $\mathbb Z^{B_R}$，以 $\ell^2$ 记计数测度上的范数。令
$$
              a_m=f_m(0)/Z_m .
$$
这里的 $0$ 是整层全零角。首向量取为实正，$\widehat\Omega\ge0$，因为 $T$ 在 Fourier 基中的矩阵逐项非负，可先对常数用热转移再取长时极限。在没有侧壁场时，该向量的 Fourier 支撑可小于整表。

## 结论

设 $\psi_R$ 满足[正能级条件 (1)](pillar.md#传递和结论)，沿子列记
$$
                A=\lim_R\langle1,\psi_R\rangle/c_R .
$$
按固定能带上的[自由端投影界 (3)](../relative/rare.md#单带的自由端下界)可取这样的子列，$1\le A<\infty$。则
$$
     \boxed{\qquad
           \left\| \big(|\widehat\psi_R|-A\widehat\Omega\big)_+
                          \right\|_{\ell^2}\longrightarrow0 .
        \qquad}                                                     \tag{1}
$$
因此必有实函数 $g_R$，在角动量表上 $|g_R|\le A$，使对
$\omega_R(k)=\widehat\Omega(k)^2$ 有
$$
    \begin{aligned}
            \|\widehat\psi_R-g_R\widehat\Omega\|_{\ell^2}&\to0,\\
            E_{\omega_R}g_R&\to0,\qquad E_{\omega_R} g_R^2\to1 .
    \end{aligned}                                                    \tag{2}
$$
这里使用所列对称版本的 $\psi_R$，使 Fourier 系数实值。特别 $A=1$ 时 $g_R$ 可替换成均值趋零的符号。该条件并未判定这样的有界函数不存在。

## 定向热行与固定能带

写
$$
       W_m(y)=c_R T^m(0,y)/f_m(0).
$$
在固定截面上当 $m$ 增大，$a_m$ 不减。它是长 $m$ 步的自由端柱中左端全零角的密度。延长右端，相当于在原右端补足另半份层内键和非负场，添加若干自由层、非负场及非负耦合。全零密度可用积 Fejér 核逼近，逐项由 Ginibre 或按[正背景的上盖](../screen/ground.md#先把背景钉住)取全零处的最大密度比，均得该单调性。固定截面时 $a_m\to\Omega(0)/c_R$，因 $T$ 连续且多留一步热转移后可逐点评价。于是
$$
         \langle W_m,\Omega\rangle
          = c_R\Omega(0)/f_m(0)\ge c_R^2/Z_m .
$$
由[热对角 (2)](pillar.md#在正侧壁下取热对角)，
$$
        \|W_m\|_2^2\le C_m (Z_{2m}/Z_m)^2 c_R^2/Z_{2m}\le C_m .
$$
故取 $m=\lceil tR\rceil$，
$$
        \lim_{t\to\infty}\limsup_R\|W_m-\Omega\|_2=0 .              \tag{3}
$$

对任意非负 $v$，由[全对齐的相位比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)对右端任意 Fourier 指标使用，再按左端角作带权平均，
$$
         |\widehat{T^m v}(k)|
               \le \frac{\langle v,f_m\rangle}{c_R}
                                  \widehat W_m(k).                  \tag{4}
$$
取 $v=(\psi_R)_+$。固定 $t>0$ 后在二阶范数中 $T^m v=e^{-t\lambda}\psi_R+o(1)$，因负部二阶趋零且谱带宽趋零。同时
$$
           \langle v,f_m\rangle/c_R\longrightarrow e^{-t\lambda}A .
$$
负部误差用 $\|f_m\|_2/c_R$ 的固定界，谱带误差用 $1/c_R$ 在固定带上的投影范数。将两式代入 (4)，乘回 $e^{t\lambda}$，由 Parseval 得
$$
                \limsup_R\|(|\widehat\psi_R|-A\widehat\Omega)_+\|_{\ell^2}
                              \le A\limsup_R\|W_m-\Omega\|_2 .
$$
再送 $t\to\infty$，由 (3) 得 (1)。将 Fourier 系数比在 $[-A,A]$ 截断，分母零处取零，即得 (2)。没有在原能带向量上直接用负部一阶小量除以 $c_R$。

## 整数流上一份有界测试

以 $\widehat T$ 表 $T$ 在 Fourier 基中的矩阵。在 $\widehat\Omega>0$ 上取
$$
               P_R(k,l)=\widehat T(k,l)\widehat\Omega(l)/
                                                     \widehat\Omega(k) .
$$
这是 $\omega_R$ 可逆的 Markov 转移。因矩阵非负且 $\widehat T\widehat\Omega=\widehat\Omega$，首向量的支撑与其补集间没有非零矩阵元。由 (2) 及正能带条件，任意固定 $t>0$ 有
$$
                 \|P_R^{\lceil tR\rceil}g_R
                          -e^{-t\lambda}g_R\|_{L^2(\omega_R)}\to0 .
                                                                    \tag{5}
$$
若 $A=1$，取符号版本 $g_R$，则在此真实平稳整数链上，时间按 $R$ 放大后的该符号过程在任意有限时刻的联合分布趋于公平两态链，跳率为 $\lambda/2$。事实上最晚时刻的符号按 (5) 条件到前一时刻，余下早期因子都模至多一。用 $g_R^2=1$ 逐对递推即得所有联合矩，零步差直接合并即可。

还有一个必要的抵消。对任意整数向量 $l$，用 $\widehat\Omega(\cdot-l)$ 与 (2) 第一式作内积。由于 $\psi_R$ 与正首向量正交、且 $\|(\psi_R)_-\|_2\to0$，有
$$
           \sup_l\left|\sum_k g_R(k)\widehat\Omega(k)
                                         \widehat\Omega(k-l)\right|
                    \le \int|\psi_R|\Omega+o(1)=o(1).               \tag{6}
$$
上确界包括随 $R$ 改变、支撑在全部横截面的任意整数平移。这里只得每个带权和一致小，没有对全部平移取绝对值后求和。
