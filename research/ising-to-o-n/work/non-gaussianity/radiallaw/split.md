# 按颜色分拆时，两个径向读数的条件均值可以负关联

**研究推导，待复核。** 任意两个正整数 $d,e$，$N=d+e$。若想把[两块振幅的格条件](../cascade/switch.md#两个相反方向的开关)推广到更高分量数，一个自然办法是将 $N$ 个坐标分成 $d,e$ 两块，在较小块上先用角图的两键正关联，再处理两个条件均值的协方差。本页给出后一步的严格反例，对每一种分块都成立。即使改用[逆 $M$ 矩阵的积和式](../../continuity/permanent.md#等价定理)，两个新标记的条件均值也有同样的障碍。

## 球面的四点例子

四点完全图，$s_i\in S^{N-1}$，先验为独立均匀球面，乘权
$$
              \exp\left(\beta\sum_{i<j}s_i\cdot s_j\right).
$$
令 $A=s_1\cdot s_2,\ B=s_3\cdot s_4$，$P$ 为投影到前 $d$ 个坐标的矩阵，$\mathcal R$ 记录全部 $r_i=|P s_i|$。有
$$
   \boxed{\qquad
        \operatorname{Cov}\big(\mathbb E[A\mid\mathcal R],
                                   \mathbb E[B\mid\mathcal R]\big)<0
        \quad\text{对一切充分大的 }\beta .
      \qquad}                                                       \tag{1}
$$
原来的 $\operatorname{Cov}(A,B)$ 为正，固定每个 $r_i$ 后两块各自的对边协方差也为正。两块之间的同一张 $\mathcal R$ 表仍满足格条件，因为在四点上各有[任意两键正关联](../../dimer-hit/cubic/tetrahedron.md#结论与范围)。这里 $A,B$ 都是完整点积，两个条件均值各自含两个反向变化的部分。

### 秩一耦合时对边的协方差

先取 $p\ge1$ 个实分量，四个单位自旋 $u_i$，取半径 $a_i>0$，记 $T=\sum_i a_i$。耦合为 $\beta a_i a_j$，测量两条边 $a_1 a_2 u_1\cdot u_2,\ a_3 a_4 u_3\cdot u_4$，协方差记 $C_p(\beta,a)$。则
$$
 \begin{aligned}
    C_p(\beta,a)&>0\qquad(\beta>0),\\
    \lim_{\beta\to\infty}\beta^3 C_p(\beta,a)
       &= \frac{(p-1)^2(a_1+a_2)(a_3+a_4)}{4T^4}.
 \end{aligned}                                                       \tag{2}
$$
收敛在正象限紧集上一致。特别地，若各 $a_i=a$，右端为 $(p-1)^2/(256a^2)$。

证明用高斯辅助变量 $y$。将自旋权改写为
$$
     \int_{\mathbb R^p} \exp\left(-\tfrac\beta2 |y|^2+
                                  \beta y\cdot\sum_i a_i u_i\right)dy
$$
乘与这些自旋无关的常数。写 $t=|y|$，$\Phi_p(h)=\int e^{h u^1}d\sigma(u)$，$L_p=\Phi_p'/\Phi_p$。给定 $y$ 后两边独立，条件均值分别为
$$
          M_{ij}(t)=a_i a_j L_p(\beta t a_i)L_p(\beta t a_j).
$$
$L_p$ 在正半轴为正且严格递增，导数等于第一坐标在该场下的方差。因此以 $t$ 的密度
$$
             \mathrm{const}\ t^{p-1}e^{-\beta t^2/2}
                               \prod_i\Phi_p(\beta t a_i),\qquad t>0,
$$
计算 $\operatorname{Cov}(M_{12},M_{34})$，立即得到严格正号。

设 $q=p-1$。当 $h\to+\infty$，
$$
 \Phi_p(h)\sim c_p e^h h^{-q/2},\qquad
          L_p(h)\to1,\qquad h^2 L_p'(h)\to q/2 .
$$
$p=1$ 用 $\cosh$。其余情形把 $u^1\le0$ 部分按指数小量处理，在 $0<u^1<1$ 的密度 $(1-(u^1)^2)^{q/2-1}$ 中代入 $v=h(1-u^1)$，得到形状 $q/2$、率一的 Gamma 极限及头两阶矩收敛。故在 $t$ 靠近 $T$ 时，$\beta M_{ij}'(t)\to q(a_i+a_j)/(2t^2)$ 一致成立。同时 $\sqrt{\beta}(t-T)$ 趋于标准高斯并有全阶矩收敛。在 $T/2<t<2T$ 内，将因子 $e^{\beta T^2/2}\beta^{-2q}$ 提出，剩下的是 $e^{-\beta(t-T)^2/2}$ 乘趋于光滑正函数的有界因子。区间外用 $\Phi_p(h)\le e^h$ 即知指数可略。以上均对所述紧集一致。因而将 $M_{ij}(t)-M_{ij}(T)$ 乘 $\beta^{3/2}$ 后，其与 $q(a_i+a_j)\sqrt{\beta}(t-T)/(2T^2)$ 的差趋于二阶范数零。相乘取协方差得 (2)。

### 条件化后留下的量较大

原模型即 $p=N,\ a_i=1$，所以 $\beta^3\operatorname{Cov}(A,B)\to(N-1)^2/256$。给定 $\mathcal R$，两块的角变量独立，故
$$
   \operatorname{Cov}(A,B\mid\mathcal R)
          = C_d(\beta,r)+ C_e\big(\beta,(\sqrt{1-r_i^2})_{i=1}^4\big).
                                                                    \tag{3}
$$
当 $\beta\to\infty$ 时，$(r_i)$ 依分布趋于 $(r,r,r,r)$，其中 $r^2$ 服从 $\operatorname{Beta}(d/2,e/2)$。确实第一个自旋均匀，其余自旋向它集中。将第一个方向固定后也可直接用
$$
           \sum_{i<j}(1-s_i\cdot s_j)
                       =\tfrac12\sum_{i<j}|s_i-s_j|^2 .
$$
先截到 $r_i$ 及 $\sqrt{1-r_i^2}$ 均有正下界的紧区，用 (2)，再用正性撤截断。若 $d,e\ge2$，
$$
  256\liminf_{\beta\to\infty}
           \beta^3\mathbb E\operatorname{Cov}(A,B\mid\mathcal R)
    \ \ge\ (d-1)^2\mathbb E r^{-2}
                      +(e-1)^2\mathbb E(1-r^2)^{-1}.
$$
有一个分量数为二时右侧无穷。若 $d,e\ge3$，右侧等于
$$
       (N-2)\left(N+\frac1{d-2}+\frac1{e-2}\right)>(N-1)^2 .
$$

若 $d=1$，考虑事件 $1\le\sqrt\beta\,r_i\le3$ 对四点同时成立。其概率至少 $c\beta^{-1/2}$。确实先让 $\sqrt\beta\,r_1\in[3/2,5/2]$，再给定 $s_1$，其余三点落在半径 $1/(2\sqrt\beta)$ 的球冠内有统一正概率。球冠积的体积至少 $c\beta^{-3(N-1)/2}$，相对最大值的能量权有正下界，归一积分也至多 $C\beta^{-3(N-1)/2}$，只保留三条接第一点的距离平方即可。在此事件上由尺度变换及 (2) 的严格正性，
$$
        C_1(\beta,r)=\beta^{-2} C_1(1,\sqrt\beta\,r)
                         \ge c\beta^{-2}.
$$
最小值取在固定紧集上。故 (3) 的期望至少 $c\beta^{-5/2}$。$e=1$ 同理。上述各情形用全协方差公式即得 (1)。

## 逆 $M$ 矩阵上分拆积和式

对正定逆 $M$ 矩阵 $G$，记 $p_a(S)=\operatorname{per}_a(G_{S,S})$，空集值为一。置 $a=d/2,\ b=e/2$。给定指标集 $K$，以
$$
       \Pr(S)=\frac{p_a(S)p_b(K\setminus S)}{p_{a+b}(K)},
                       \qquad S\subseteq K
$$
随机分颜色。这个恒等式可由每个置换圈独立选色得到。对任意 $v\notin K$ 记
$$
 R_v(S)=\frac{p_a(S\cup\{v\})}{p_a(S)}
     +\frac{p_b((K\setminus S)\cup\{v\})}{p_b(K\setminus S)} .
$$
则存在有限的上述 $G,K$ 和两个不同的 $v,w\notin K$，使得
$$
                \boxed{\qquad
                   \operatorname{Cov}_S(R_v,R_w)<0 .
                        \qquad}                                     \tag{4}
$$
所有标记均可取不同指标。这一项在原来的两点比较中有确切位置。取 $N$ 列独立中心高斯，单列协方差 $G$，第 $i$ 行为 $X_i$，$U_i=|X_i|^2/2$。在密度中乘 $\prod_{i\in K}U_i$ 后归一。给定 $X$，各标记以概率 $|P X_i|^2/|X_i|^2$ 独立进入 $S$。则 $S$ 有上式的律。给定 $S$ 后两块各自独立，且 $\mathbb E[U_v\mid S]=R_v(S)$，直接用[高斯矩公式 (4)](../../continuity/permanent.md#从键到半径再到矩)。因此两枚新标记的协方差恰为两份较小参数的条件协方差均值加 (4) 的协方差。后者不能直接舍去。

### 将球面例子搬到两个新点

固定使 (1) 严格成立的 $\beta$。先在四个原点取对角 $2L$、非对角 $-\beta$ 的单列高斯精度，$L$ 为充分大的整数。各原点乘 $U_i^L$ 重权，先允许每点重复 $L$ 份标记。增加两点
$$
           X_v=\lambda(X_1+X_2)+Z_v,\qquad
           X_w=\lambda(X_3+X_4)+Z_w,
                     \qquad 0<\lambda^2<\beta ,
$$
其中 $Z_v,Z_w$ 为独立标准高斯，独立于原变量。未重权的总精度仍为正定 $M$ 矩阵，增加两枚回归只使原对边的非对角各增加 $\lambda^2$，新点连到原点的项为 $-\lambda$。

给定四个原向量时，各点的 $L$ 枚标记独立选色，记入第一块的比例为 $D_i$。给定原点的总长度和各块长度，颜色不再提供角度信息。故 $\mathbb E[U_v\mid S]$ 等于下式再给定 $S$ 的条件均值，
$$
   \frac N2+\frac{\lambda^2}{2}\left(
      |X_1|^2+|X_2|^2+
         2\mathbb E[X_1\cdot X_2\mid(|X_i|,|P X_i|)_{i=1}^4]\right).
$$
$w$ 同理。在 $L\to\infty$ 时，各 $|X_i|$ 趋于一，角律趋于最初的球面例子，且各固定阶矩收敛。确实在乘边作用前，各长度平方独立服从形状 $L+N/2$、率 $L$ 的 Gamma 律，边作用至多 $\exp(C_\beta \sum_i|X_i|^2)$，二阶及任意固定阶一致可积。又 $D_i-|P X_i|^2/|X_i|^2$ 的二阶矩至多 $1/(4L)$。

记球面例子中 $\mathbb E[A\mid\mathcal R]$ 关于半径平方的函数为 $A_0$。角图有限积分比在所有半径上连续，任意零半径也允许。因此上一显示式与 $N/2+\lambda^2(1+A_0(D))$ 的差在二阶范数趋零，先对长度截紧再撤去即可。后一项只用 $S$，故将前者换成给定 $S$ 的条件均值后仍成立。$B_0$ 同理。于是 (4) 左侧趋于 (1) 左侧乘以 $\lambda^4$，在有限的充分大 $L$ 便严格为负。

最后固定这样的 $L$，给每个重复标记添一枚独立的高斯叶子 $X_{i,j}=X_i+\epsilon Z_{i,j}$。改在这些互异叶子上各用一次平方标记。总精度仍满足要求。对每个颜色方案，其未归一权和各带一枚新标记的权均为高斯多项式矩，$\epsilon\downarrow0$ 时回到重复标记的值。所有方案的极限分母严格正，方案总数有限，故 (4) 对某个 $\epsilon>0$ 成立。这里没有得到球面两键、径向格条件或积和式主子矩阵比较的反例。
