# 连续点单极在任意稀释速度上的质量和动量

**研究定理，推导待复核。** 使用[单点连续谱](spectral.md#谱读数)的模型和记号。先在 GG 的固定质量参数处取连续单侧或热压强可微点的真空及真实单极二点。荷数 $k\to\infty$，物理时间 $D/\sqrt k\to\infty$，相对速度任意。记 $h=h_*$ 为恒源平台半宽，允许为零。

## 任意距离序列

在荷 $k$ 单点距反射面 $D/2$ 的单位向量中，$(E/k,P/k)$ 满足速度 $kD$ 的好大偏差，
$$
 \boxed{\qquad J(y,p)=
     \begin{cases}
        y-h,& y\ge \sqrt{h^2+|p|^2},\\
        +\infty,&\text{其它}.
     \end{cases}\qquad}                                            \tag{1}
$$
能量 $E/k$ 与不变质量 $m/k$ 都有率 $x-h$ 于 $x\ge h$，其余为无穷。$E/k,m/k,P/k$ 的全部固定阶矩趋于常数 $h,h,0$ 对应的矩。取[逐点定标](../determinant/absolute.md#结论)，有
$$
       \lim -\frac{\log S_k(D)}{kD}
          =\lim -\frac{\partial_D\log S_k(D)}{k}=h .               \tag{2}
$$

## 证明

由[连续恒源平台半宽](../current/width.md#结论)和[点词谱底](../current/visible.md#点词与谱底)，$E\ge kh$。[正谱分解 (4)](spectral.md#只用分离点的正谱)还给 $m\ge kh$，因每个质量壳都有任意接近其质量的能量。故
$$
          S_k(D)\le S_k(\sqrt k)e^{-kh(D-\sqrt k)}.
$$
参考项的对数为 $O(k^{3/2})$。反向任取 $x>h$，[不除以二点的能带](spectral.md#不除以二点的能带)给能量 $E\le kx$ 的绝对谱质量至少 $\exp(-C_x k^{3/2})$，故 $S_k(D)\ge\exp(-kxD-C_x k^{3/2})$。送 $x\downarrow h$ 得 (2) 第一式。

置 $s=kD$。对 $X=E/k$ 或 $m/k$，任取 $\theta<1$，由[时间平移公式 (5)](spectral.md#只用分离点的正谱)即得
$$
      \lim s^{-1}\log \mathbb E_{k,D}e^{s\theta X}=\theta h .
$$
令 $\theta\uparrow1$ 的 Markov 估计及支撑下界给两个变量的大偏差上界。开集下界不能单靠线性矩母函数得出。取 $x>h$ 和邻域 $(x-\delta,x+\delta)$，$\delta<x-h$。能量和不变质量的绝对谱在此归一带都有至少 $\exp(-C_{x,\delta} k^{3/2})$ 的质量。乘热权、除以 $S_k(D)$，质量读数另有因子 $D^{-1}$，均给下指数至少 $h-x-\delta$。送 $\delta\downarrow0$，再由右侧逼近 $h$。联合率即由[动量换算 (8)](spectral.md#从质量到动量)得 (1)。取正 $\theta<1$ 控制所有矩的尾部，(2) 的第二式由 $-\partial_D\log S_k(D)=\mathbb E_{k,D} E$ 得证。

## 横向动量的中心极限

对同一份谱分解，令 $s\to\infty$。只要 $Dm/s$ 概率集中于 $x_*>0$，有
$$
   \left(D(E-m),\ \frac{D P}{\sqrt s}\right)
         \ \Longrightarrow\
               (Z,\sqrt{2x_* Z}\,\omega) ,                        \tag{3}
$$
其中 $Z$ 为参数一的指数变量，$\omega$ 是独立均匀单位向量。若 $Dm/s$ 的所有固定阶矩有界，还得到所有混合矩收敛。确实原点谱的比例趋零。非原点谱中 $D(E-m)$ 就是 $Z$，动量的模为 $\sqrt{Z(2Dm/s+ Z/s)}$，方向为 $\omega$。由独立性和矩界可传极限。故动量单独是 $\mathcal N(0,x_* I_2)$。$x_*=0$ 时，动量仍有退化的同一结论，$D(E-m)$ 可能另有原点质量。

应用于 (1)，$s=kD$，$x_*=h$，即 $\sqrt{D/k}\,P$ 的极限。用[正谱式 (3)](spectral.md#只用分离点的正谱)等价写出横向平移读数，
$$
    \frac{S_k(D\sqrt{1+|z|^2/s})}{S_k(D)}
                     \longrightarrow e^{-h|z|^2/2}.
$$
