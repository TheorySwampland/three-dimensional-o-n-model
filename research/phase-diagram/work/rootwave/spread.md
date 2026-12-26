# 由一根绕数排除整盒模长过度集中

研究推导，待复核。三维最近邻单位球面，$N\ge2$，任意 $\beta>0$，任意偶周期边长 $L\ge4$，严格零场。设 $V=L^3$，
$$
       M=V^{-1}\sum_x s_x,\qquad B=|M|^2,\qquad
       b=\mathbb E B=\chi_L/V .
$$
选时间轴 $e_1$ 与内部前两个坐标平面，记 $W$ 为一根整数绕数，$K=\mathbb E W^2$，约定同[立方绕数](../thermal/winding.md)。记 $\widehat G(k)$ 为点积谱。以下常数仅依赖 $N$。

## 反集中与最低格频

存在 $c_N>0$ 使每个 $a>0$ 都有
$$
 \boxed{\qquad
       \mathbb P\left(\left|\frac Ba-1\right|>
                               \frac{c_N}{1+K}\right)\ \ge\ c_N .
        \qquad}                                                     \tag{1}
$$
并有
$$
 \boxed{\begin{aligned}
  \frac{\operatorname{Var}B}{b^2}&\ge\frac{c_N}{(1+K)^2},\\
  \frac{\widehat G(2\pi e_1/L)}{\chi_L}
                                    &\ge\frac{c_N}{1+K}.
 \end{aligned}}                                                     \tag{2}
$$
第一式直接由 (1)。第二式控制给定大周期盒的**非零**最低格频。零磁化点有 $K=o(L)$，所以 (1) 中的相对宽度严格大于 $1/L$ 的阶。尤其
$$
     m_*(\beta)=0\quad\Longrightarrow\quad
           L^2\frac{\operatorname{Var}B}{b^2}\longrightarrow\infty,
       \qquad
           L\frac{\widehat G(2\pi e_1/L)}{\chi_L}
                                      \longrightarrow\infty .       \tag{3}
$$
这里沿全部偶边长。用[化学势上界](scale.md#化学势上界保留有限盒)在 $h=0$ 取值，$K/L=\mathcal K_{L,0}(0)\le C[g_\beta(\mu)+1/L]/\mu^2$，先送 $L$ 后送 $\mu\downarrow0$，零磁化时化学势的二次系数为零，见[剩余刚度与磁化同时消失](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md#三维球面模型中剩余刚度与磁化同时消失)。这一结论也允许 $\beta_L\to\beta$ 且 $m_*(\beta)=0$，因为固定 $\mu$ 时体压强连续，有限盒边界误差在正紧温区一致。

另一方面，正磁化点沿二次幂边长，
$$
 \begin{aligned}
       L^2\operatorname{Var}(B)/b^2
          &\longrightarrow 4d\mathcal S/\rho^2,\\
       L\widehat G(2\pi e_1/L)/\chi_L
          &\longrightarrow \frac{N-1}{4\pi^2\rho},\qquad
          K/L\longrightarrow 2\rho/N .
 \end{aligned}
$$
其中 $d=(N-1)/2$，$\mathcal S=\sum_{n\ne0}(4\pi^2|n|^2)^{-2}$，依次用[模长矩 (2)](shape.md#结论)、[带模式的整盒读数 (3)](packet.md#每个保留模式的整盒复振幅)和[绕数极限](../thermal/winding.md)。因此 (2) 两项中的 $1+K$ 幂次在实际有序格点上都是精确的。

## 从四段路径检测绕数

记 $T$ 为一层正自伴转移，层内作用各给端点一半，$Z=\operatorname{Tr}T^L$。全层转动 $R_\varphi$ 在层空间上给出酉表示，分解成整数荷空间，投影为 $\Pi_n$。$T$ 与这些投影交换。在一张时间切面插入全层转角，故
$$
                  \mathbb P(W=n)=\operatorname{Tr}(\Pi_n T^L)/Z .
$$
换定向只使 $n$ 反号。

把时间环按 $0,L/4,L/2,3L/4$ 切成四段。将各段所含自旋之和除以**全体积**，依次记为 $Q_0,Q_1,Q_2,Q_3$。在自旋层上切时，端点层的自旋各计一半。若 $L=4l+2$，第二、四刀在键中间，此处两段不共享任何自旋，代之以[高斯切面](../disorder/seam.md#两种切法)的共享记录。于是 $\sum_i Q_i=M$，且以下两种对半都在给定两端记录后独立同分布，
$$
       Q_0+Q_1,\ Q_2+Q_3;\qquad Q_1+Q_2,\ Q_3+Q_0 .                  \tag{4}
$$
第二种切法只在 $L=4l+2$ 时需要高斯记录。同分布由时间反射，且内部所有耦合都保留。

若 $f$ 为向量上的复函数，$|f|\le1,\ f(R_\varphi x)=e^{\mathrm i k\varphi} f(x)$，$k$ 为正整数，则
$$
 \boxed{\qquad
    \left|\mathbb E f(Q_i)\overline{f(Q_{i+2})}\right|
               \le 2\ \mathbb P(|W|\ge k/2)^{1/4},\qquad i=0,1 .
        \qquad}                                                     \tag{5}
$$
证法只用同一周期图上的四因子迹。若 $L=4l$，空白段核为 $A=T^l$，插入 $f$ 或 $\bar f$ 的核 $F$ 满足 $|F(x,y)|\le A(x,y)$，且只在两端荷相差 $\pm k$ 的相应空间之间有矩阵元。若 $L=4l+2$，在跨层的每条键上用
$$
        e^{\beta s\cdot t}=e^{-\beta}
                   \int e^{z\cdot(s+t)}\,d\gamma_\beta(z)
$$
分解，$\gamma_\beta$ 的协方差为 $\beta I_N$。把两端层内的各一半作用并入两边，写成 $T=GG^*$。$G$ 逐点非负且交织两侧的全层转动。此时空白段核交替为 $A=T^lG$ 和 $A^*$。插入后的核仍由各自空白段核逐点控制，荷差同上。

两种情形都有 $AA^*=T^{L/2}$，每个因子的 Schatten 四范数至多 $Z^{1/4}$。对插入段由 $\operatorname{Tr}(FF^*)^2$ 的四核积分取绝对值得到。空白段若把荷限制到 $|n|\ge k/2$，四范数精确为 $[Z\mathbb P(|W|\ge k/2)]^{1/4}$。四段首尾相接，因两个插入段各改变恰好 $k$ 单位的荷的绝对差，两空白段至少一段的荷的模不小于 $k/2$。先取第一空白段高荷，再取第一低荷、第二高荷。分别用四因子迹 Hölder 并除以 $Z$ 得 (5)。这一步不需比较不同尺寸的配分。

## 两个独立半环的几何约束

给定 (4) 的一对端点，令 $X,Y$ 为两份半环向量，$X+Y=M$。记
$$
         p=\mathbb P\big(\big||M|^2-a\big|>\delta a\big),
                  \qquad 0<\delta\le1/2 .
$$
有
$$
        \mathbb P\left(|X-Y|>C_N\sqrt{\delta a}\right)
                                      \le C_N p^{1/(N+1)}.           \tag{6}
$$
确实在同一端点下独立取 $2(N+1)$ 份半环 $X_i$，记 $D_i=X_{2i}-X_{2i-1}$。若任意两份不同样本之和的模平方均在 $[(1-\delta)a,(1+\delta)a]$，用四个模平方的交叉差，有 $|D_i\cdot D_j|\le 2\delta a$ 对 $i\ne j$ 成立。若所有 $|D_i|^2>2N\delta a$，这 $N+1$ 个向量的 Gram 阵将严格对角占优，违背秩至多 $N$。所以给定端点时，大差的概率的 $N+1$ 次方至多是坏对的概率和。去条件再用 Jensen 即得 (6)。

将 (4) 两个对半差相加减，得到除去概率至多 $C_N p^{1/(N+1)}$ 的集合外，
$$
         |Q_0-Q_2|+|Q_1-Q_3|\le C_N\sqrt{\delta a}.                   \tag{7}
$$
此处只约束**对面**两段，不要求四个向量彼此都近。

## 一个有界的角测试

以 $z(x)=x_1+\mathrm i x_2$ 表示内平面投影，置
$$
        f(x)=\min(1,|z(x)|/\sqrt a)\,
                                  e^{\mathrm i k\arg z(x)}
$$
并在 $z=0$ 置零。其 Lipschitz 常数至多 $C k/\sqrt a$，由径向差和沿圆弧差可得。若 $p$ 充分小，则因 $M$ 各向同性，$\mathbb P(|z(M)|\ge c_N\sqrt a)\ge c_N$。从 $M=\sum Q_i$ 得 $\sum_i\mathbb E|f(Q_i)|^2\ge c'_N$。另一方面，(7) 给
$$
       \sum_{i=0,1}\mathbb E|f(Q_i)-f(Q_{i+2})|^2
                             \le C_N(k^2\delta+p^{1/(N+1)}).
$$
故若 $p\le c''_N$ 且 $k^2\delta\le c''_N$，两项对面相关的实部之和至少 $c'''_N$。由 (5) 迫使 $\mathbb P(|W|\ge k/2)\ge c''''_N$。取 $k=\lceil C_N'\sqrt{1+K}\rceil$，常数足够大，则与二阶矩上界矛盾。再取 $\delta=c_N/(1+K)$ 即得 (1)。

## 最低非零格频

在角测试中取 $a=b$，仍有 $\sum_i\mathbb E|f(Q_i)|^2\ge c_N$。确实零场的 Lee–Yang 乘积使单分量的四阶累积量非正，于是由旋转平均
$$
          \mathbb E B^2\le\frac{N+2}{N} b^2 .
$$
Paley–Zygmund 给 $\mathbb P(B\ge b/2)\ge c_N$。本次直接用
$$
    \mathbb E|Q_i-Q_{i+2}|^2
                 \le C V^{-1}\widehat G(2\pi e_1/L).
$$
这是因差向量只含非零时间频率，时间权重模至多一，每点归一化仍取 $1/V$，Parseval 后用[单轴转移的频率比较](../../../ising-to-o-n/work/infrared/scale.md#频率比较)。也可直接展开 $T$ 的两个本征值，非零频处每一对相异本征值的贡献为非负常数除以 $\lambda^2+\mu^2-2\lambda\mu\cos k_1$，故最低非零频最大。于是 (5) 用同一个 $k=\lceil C_N'\sqrt{1+K}\rceil$，迫使 $C k^2\widehat G(2\pi e_1/L)/\chi_L\ge c_N$。这证明 (2)。
