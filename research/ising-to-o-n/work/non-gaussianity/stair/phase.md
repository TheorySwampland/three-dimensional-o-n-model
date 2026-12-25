# 有横向动量间隙时的标签频率

**研究推导，待复核。** 采用[整层反号检验](../positive/oscillation.md#一个静态条件)的三维最近邻球面原态，任意固定有限 $N\ge3$。以 $x,y,z$ 为格轴，$U,V,Z$ 为各自的正移，$\xi,\eta,t$ 为相应频率，环面上的频率均用 $(-\pi,\pi]$ 代表。本页只用 $y$ 的整层 Markov 性、正转移和[谱锥](../../ward/flux/cone.md#联合谱的下界)，在原态上的使用同[矩阵谱](../reconnect/frequency.md#奇偶两份长距离谱)。

## 结论

固定 $D<\infty,\ a>0$。取 $|s|\le1$ 及有限个整数 $j$。每份读数 $G_j$ 可使用一个有限整数区间 $I_j$ 中各个 $y$ 层的全部自旋，满足
$$
                |j-s b|\le D\qquad(b\in I_j).
$$
没有对区间长度的上界。设 $0<r\le1$，已对各读数同时施加 $U,Z$ 的某个谱投影，落在
$$
                          |\xi|\vee |t|\ge a r .
$$
这保持所给 $y$ 支撑。记
$$
      G(p)=\sum_j e^{\mathrm i jp} G_j .
$$
则在每个 $p$ 上有相对均值界
$$
  \boxed{\qquad
         \|G(p)\|^2\le C_{D,a}
            \int_{-1}^1\|G(p+r u)\|^2\,du .
               \qquad}                                             \tag{1}
$$

这里的 $p$ 只用于标记读数，没有代入物理平移。特别不要求各个 $G_j$ 的方差之和受控。下面的证明允许不同读数的区间重叠以及非有理斜率。

## 按第二轴的区间分解

将每张 $y$ 层的全部自旋记作 $Y_b$。用 $\mathcal H_I$ 表只读 $I$ 内各层且带上述谱限制的二阶空间，单点区间简写作 $\mathcal H_b$。所有给定一段 $y$ 层的投影都和 $U,Z$ 对易。对 $I=[b,c]$，$b<c$，取
$$
       \mathcal R_I=\mathcal H_I\ominus
               \overline{\mathcal H_{[b+1,c]}+
                          \mathcal H_{[b,c-1]}} .
$$
由[整层 Markov 性](../cascade/markov.md#结论)，$\mathcal R_I$ 还与只读 $y\ge b+1$、或只读 $y\le c-1$ 的函数正交。因此不同的 $\mathcal R_I$ 两两正交，也与所有单层读数正交。

令 $T$ 为 $\mathcal H_0$ 上的第二轴一步转移。谱锥给出
$$
                   0\le T\le e^{-c_a r}I .
$$
于是对 $h_b\in\mathcal H_0$ 的任意有限列，
$$
  \begin{aligned}
     \|h\|_*^2
        &:=\Big\|\sum_b V^b h_b\Big\|^2
        = \int\langle \widehat h(\eta),P_T(\eta)
                          \widehat h(\eta)\rangle\,d\eta,\\
       P_\lambda(\eta)
        &=\frac{1-\lambda^2}{1-2\lambda\cos\eta+\lambda^2},
              \qquad
       \widehat h(\eta)=\sum_b e^{\mathrm i b\eta} h_b .
  \end{aligned}                                                     \tag{2}
$$
此处 $d\eta$ 为归一化 Haar 测度。不同层的内积由 $T^{|b-b'|}$ 计算，故可用 $T$ 的谱定理逐点求和。

特别有
$$
 c'_a r\sum_b\|h_b\|^2 \le \|h\|_*^2
             \le C_a r^{-1}\sum_b\|h_b\|^2 .                       \tag{3}
$$
所以有限多层上的单层空间之和闭。逐一扩大区间长度使用 $\mathcal R_I$ 的定义和正交性，就知道每个 $\mathcal H_{I_j}$ 是其所含的所有 $\mathcal R_I$ 及单层空间之和。确实每次取去首、去尾两空间的和，已出现的各 $\mathcal R_I$ 与单层之和合计仍闭。

## 有界个频率的近似

先作一个 Hilbert 空间中的初等估计。设
$$
      h(u)=\sum_{k=0}^{d} e^{\mathrm i(\alpha+k)r u}\,a_k,
        \qquad |\alpha|\le d+1,\qquad |u|\le1 .
$$
若 $P$ 为在零点的 $d$ 次 Taylor 多项式，则
$$
       \sup_{|u|\le1}\|h(u)-P(u)\|
             \le C_d r\left(\int_{-1}^1\|h(v)\|^2\,dv\right)^{1/2}.
                                                                    \tag{4}
$$
为此取 $d+1$ 个等长且相隔至少 $1/(2d+2)$ 的小区间，长度 $1/(2d+2)$。每段取一点 $v_l$ 使 $\|h(v_l)\|$ 至多右侧的积分平方根乘 $C_d$。将 $e^{-\mathrm i\alpha r v_l} h(v_l)$ 视为在 $e^{\mathrm i r v_l}$ 的多项式值，插值节点间距至少为 $c_d r$。Lagrange 公式给全部系数上界 $C_d r^{-d}\|h\|_{L^2[-1,1]}$。再用指数函数的 Taylor 余项即可。

将 $d$ 取为 $\lceil2D\rceil+2$。在任一 $\mathcal R_I$ 上取 $b\in I$，凡有贡献的 $j$ 都满足 $|j-s b|\le D$。所以 $G(p+r u)$ 在此空间的分量，乘 $e^{-\mathrm i s b r u}$ 后正是上述形式。Hilbert 空间值的次数至多 $d$ 的多项式在零处的值由 $[-1,1]$ 上二阶范数乘 $C_d$ 控制，由 (4) 即得该空间上的 (1)。

## 处理单层之间的相关性

单层的贡献写成
$$
       \sum_b e^{\mathrm i s b r u} V^b h_b(u),\qquad
       h_b(u)=\sum_{j:b\in I_j}
                 e^{\mathrm i jp} e^{\mathrm i(j-s b)r u}h_{b,j}.
$$
这里 $V^b h_{b,j}$ 是 $G_j$ 的单层分解中位于 $Y_b$ 的部分。因 $|s r u|\le r$ 及 $1-\lambda\ge c'_a r$，有 $P_\lambda(\eta+s r u)\asymp_a P_\lambda(\eta)$。由 (2) 得以上贡献的范数与 $\|h(u)\|_*$ 一致可比。

逐个 $b$ 取 (4) 的 $P_b$。对任一 $u\in[-1,1]$，
$$
 \begin{aligned}
      \|h(u)-P(u)\|_*^2
        &\le C_a r^{-1}\sum_b\|h_b(u)-P_b(u)\|^2\\
        &\le C_{a,d} r\int_{-1}^1\sum_b\|h_b(v)\|^2\,dv
         \le C'_{a,d}\int_{-1}^1\|h(v)\|_*^2\,dv .
 \end{aligned}
$$

首尾用了 (3)。现在 $P$ 是取值于带 $\|\cdot\|_*$ 范数的 Hilbert 空间的多项式，且 $P(0)=h(0)$，再用一次多项式的点值估计即得 (1) 的单层部分。两种部分按正交性相加，证毕。

此法保留了每个标签的整段 $y$ 位置。若只知标签所在区间的长度、而没有 $|j-s b|\le D$ 一类约束，则同一 $\mathcal R_I$ 可能收到任意多种标签，(4) 所用的固定次数便无从取定。
