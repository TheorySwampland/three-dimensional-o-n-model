# 正整数割的幂尺度局部判据

**研究推导，待复核。** 固定有限 $N\ge3$，零场 $m_*=0$，在[正整数割](positive.md)和[盒内两种散度](torque.md)的记号下，令
$$
 \Delta_l=\sup_{0\le s\le1,\ -1\le t\le0}
       l^{-2}\mathbb E_\pi\mathcal X(\sigma,y,k),
$$
其中 $\pi$ 为全格零场平移不变态附上记录的联合律。存在固定 $\alpha_0,\epsilon>0$，对任意固定 $0<\alpha\le\alpha_0$ 取 $l=\lfloor\mu^{-\alpha}\rfloor$，体化学势增压满足
$$
       \boxed{\qquad g(\mu)/\mu^2
                  \lesssim \Delta_l+\mu^\epsilon
                         \qquad(\mu\downarrow0).\qquad}             \tag{1}
$$
因而若 $\Delta_l$ 有严格幂衰减，则体增压有严格幂改进。尚未证明此衰减。下列证明也适用于[盒内估计 (3)](torque.md#可逐项估计的二次项)中取另一份非负局部资料函数 $\mathcal X\le C l^6$，或将该估计第一项的系数换成 $l,M$ 的任意固定多项式，此时应相应缩小 $\alpha_0$。

## 只截计数

取边长 $L$ 为 $2l$ 倍数的有限周期截面。取使 $\mu q-E_q$ 最大的荷，故 $E_q\le\mu q\lesssim\mu^2 A$，见[截面拼接](../../continuity/density-energy.md)。用[两种梯度 (1)](positive.md#给定真自旋的记录)选择同一对 $s,t$ 使 $d+b_*\lesssim E_q$，记真空联合律为 $\mathbb P$，改权律为 $\nu=|u|^2\mathbb P$。

取 $M=l^2$。由逐点 Poisson 比值得
$$
     \sum_i\nu(k_i\ge M)\lesssim E_q + A e^{-cM}.
$$
确实，令 $b_i=\mathbb E_{\mathbb P}|\Delta_i u|^2$。由于 $k_i$ 的条件参数一致有界，移一格得到
$$
     m\,\nu(k_i\ge m)\le C b_i+C\nu(k_i\ge m-1)\qquad(m\ge1).
$$
从 $m=M$ 迭代到 $\lfloor M/2\rfloor$ 即可。

平铺割面。每个方形 $D_l$ 置 $\chi_D=\mathbf1_{\max_{i\in D_l}k_i\le M}$，一次只对这一方形取 $f_D=\chi_D u$。$d$ 部分不会增大，计数的乘法公式用
$\Delta_i f_D=\chi_D(k+\delta_i)\Delta_i u+u\Delta_i\chi_D$，
截断改变时 $k_i=M$。故[盒内估计 (3)](torque.md#可逐项估计的二次项)所用的 $\mathcal E(f_D)$ 在其它资料下平均后，总和至多 $C(E_q+A e^{-cM})$。

考虑
$q=\mathbb E_{\mathbb P}\mathcal J y\cdot\operatorname{Im}(\bar u\nabla_y u)$
中各方形 $\chi_D=0$ 的贡献。保留全部真自旋和计数，仅对正态噪声分部。$y=U+\xi$，$|U_{D_l}|\le C l$，$\xi$ 的贡献因 $\mathcal J$ 反对称只留两根一阶梯度。故遗漏部分的绝对值至多
$$
       C d+C l\sqrt{d\sum_D\nu(\chi_D=0)}
                   \le C l(E_q+A e^{-cM}).
$$
这样无须再截断实记录。

## 盒内估计和耦合

对每一方形给定对应 $\Lambda$ 外所有真自旋及其它记录，盒内记录恰服从 $P_k(y)\,dy$ 乘计数测度。用 (3) 并相加，得
$$
    q\le C l^3(E_q+A e^{-cM})
        +C\sqrt{(E_q+A e^{-cM})
                          \sum_D\mathbb E_\nu\mathcal X_D}.
$$
按[改权耦合 (2)](positive.md#局部资料的荷态改权)对包含外边界在内的 $2l+4$ 层耦合。每处资料只进入固定多个盒的外边界或记录。每盒 $\mathcal X_D\lesssim l^6$，故
$$
      \limsup_{L\to\infty}\frac1A
                  \sum_D\mathbb E_\nu\mathcal X_D
                      \le\Delta_l+C l^7\mu^{2\eta},
$$
其中 $\eta>0$ 为耦合中的固定指数。这里先固定 $\mu,l$ 令 $L\to\infty$，真空有限地方资料的全变差收敛按[分盒证明](../nullcone/local.md#分盒分部)，随后加同一记录核，估计关于 $s,t$ 一致。

取 $\alpha_0$ 充分小使 $\mu l^3=o(1)$、$l^7\mu^{2\eta}\le\mu^\eta$。用 $E_q\le\mu q$、两倍乘积不等式并吸收 $q$ 的线性项。$e^{-cM}$ 比任意 $\mu$ 正幂都小，故
$\limsup_L q/A\lesssim\mu(\Delta_l+\mu^\eta)$，得 (1)。
