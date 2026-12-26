# 三点稳定子与通量余项的各向同性

**条件推导，待复核。** 采用[四点共形、非零应力](flux.md)的设定，$D_j=Q_j+\partial_j\Phi$，$E=\operatorname{tr}R+\Delta\Phi$。这里不假设六点通量范数取等。固定一种磁分量，记两点位置为 $0,y=a e$，$a>0$，$|e|=1$，$J_e=I-2ee^t$。本页证明以下矩阵是标量阵：
$$
        \boxed{\quad
         \left\langle \left(D_i(0)-\frac{2e_i}{a}E(0)\right)
                  \left((J_e D(y))_j-\frac{2e_j}{a}E(y)\right)
                         \right\rangle=\beta(a)\delta_{ij}.\quad}     \tag{1}
$$
它关于中垂面是反射 Gram，故 $\beta(a)\ge0$。以下对插入点作一次反演只作守恒方程的变量替换，不假设含两个通量余项的核有反演协变性。

## 固定三枚磁点

对四点构形 $x,y,z,w$，用 $D_i(x)$ 或 $E(x)$ 换掉一枚磁点，其余三个保留原分量。若 $x$ 在其余三点的凸包外，配对由[平面向量](four.md)定义，实解析且与合用的分隔面无关，说明见[四点伸缩余项](flux.md#由四个仿射无关点消去伸缩余项)。对仿射无关的四点，逐个点均可作这个定义。

以 $v$ 表共形 Killing 向量场，$\sigma_v=\operatorname{div}v/3$。由[穿过凸包的散度积分](slab.md#选择一片开集并积分)、[转动通量的消失](rotation.md)和原来的四点共形律，有
$$
       \sum_{u=x,y,z,w}
               \left\langle [v(u)\cdot D(u)+\sigma_v(u) E(u)]
                         \prod_{u'\ne u}\Phi(u')\right\rangle=0.     \tag{2}
$$
式中不同腿可有不同颜色。该式先在近等时凸四边形点表的一个开集成立，再由实解析性传到所有仿射无关四点。后一空间按定向有两个连通分支，上述开集同时遇到两支。

令 $c$ 为四点的外接球心。取非零 $v$ 固定 $y,z,w$，由十维空间中至多九个齐次约束得到。由
$$
       2(u-u')\cdot(v(u)-v(u'))=
                     (\sigma_v(u)+\sigma_v(u'))|u-u'|^2
$$
先知 $\sigma_v$ 在固定三点为零，再知 $v(x)=\sigma_v(x)(x-c)$。且 $\sigma_v(x)\ne0$，否则仿射函数 $\sigma_v$ 在四点为零，$v$ 只是刚体速度，固定四点只能为零。因此
$$
        \left\langle (E(x)+(x-c)\cdot D(x))
                           \Phi(y)\Phi(z)\Phi(w)\right\rangle=0 .    \tag{3}
$$

## 外接球面上的切向剪切

取 $x=0$，$p_*$ 与 $0,y$ 不共线。固定任一通过 $0,y,p_*$ 的球，球心 $c$。让 $z,w$ 在这球上以切向 $b$ 对称趋于 $p_*$，即
$$
            z,w=c+\sqrt{1-h^2/|c|^2}\,(p_*-c)\ \pm h b,
                     \quad b\perp(p_*-c),\quad |b|=1 .
$$
可先对使四点仿射无关的稠密方向用 (3)，再用连续性。将 $z,w$ 同色求和，在两条正交切向上作差，乘 $(2h)^{q-3}/2$ 和应力定标常数。极限给
$$
       \operatorname{TT}_{p_*-c}
        \left\langle [E(0)-c\cdot D(0)]\,T(p_*)\Phi(y)\right\rangle=0 . \tag{4}
$$
这里 $\operatorname{TT}_v$ 指限制到 $v^\perp$ 后取二维无迹部分。说明取极限的理由。可选一条时间轴使 $0,y,p_*$ 严格依次排列。先把 $0$ 的通量向量与其余腿分开。在另一端，点对本身位于最远处，按[二腿径向定标](six.md#应力向量与一腿乘积)的真空强极限取剪切，中心的 $O(h^2)$ 平移也允许。中间一枚磁点有两端正热隙。这一步不用六点共形，也不用任意取向点模板乘任意磁点的无条件收敛。

## 反演后的线性代数

令 $b_0=I(y)=e/a$，$I(u)=u/|u|^2$，改变量为 $p_*=I(p+b_0)$。对张量槽写
$$
          T'(p)=|p+b_0|^{-6}\,J_{p+b_0}T(I(p+b_0))J_{p+b_0},
             \qquad J_v=I_{\rm mat}-2vv^t/|v|^2 .
$$
对 $0<|p|<|b_0|/3$ 定义
$$
          F_{i;kl}(p)=
              \left\langle (D_i(0)-2b_{0,i} E(0))
                               T'_{kl}(p)\Phi(y)\right\rangle .     \tag{5}
$$
这里 $p_*$ 始终靠近 $y$，故可把 $0$ 与另一端两点严格隔开，以[四点给出的合成向量](four.md#反射平方恰好共面)定义。$F$ 实解析，后两指标对称无迹且 $\partial_k F_{i;kl}=0$。这是因为无迹守恒二张量按上述权作变量替换后仍然守恒。直接用 $dI=|p+b_0|^{-2}J_{p+b_0}$ 微分，导数落在两份 $J$ 和幂权的各项由对称、无迹消去。

球面变成平面 $c\cdot p=0$，其中 $2c\cdot b_0=1$，其法向正是 $c$。因此由 (4)
$$
                  \operatorname{TT}_{n}(n_i F_i(p))=0
                                      \qquad (0\ne n\perp p).
$$
先对 $p$ 不平行于 $b_0$ 及 $n\cdot b_0\ne0$ 成立，再取连续极限。于是有唯一向量 $U$ 及对称无迹矩阵 $H$ 使
$$
       F_{i;kl}=\delta_{ik}U_l+\delta_{il}U_k
                        -\tfrac23\delta_{kl}U_i+p_i H_{kl}.          \tag{6}
$$
取 $p^\perp$ 的两个正交单位基 $n_1,n_2$。每个 $(n_j)_i F_i$ 已能按右边表示，允许有各自的 $U^{(j)}$。再取单位组合 $n=n_1\cos\theta+n_2\sin\theta$，切面中用 $n'(\theta)$ 与 $p/|p|$ 做对角差和非对角配对，分别得到 $U^{(1)}-U^{(2)}$ 与 $n'(\theta)$、$p$ 正交。故两向量相同，剩下部分只沿 $p_i$，得到 (6)。

## 守恒方程不允许通量的自旋二部分

由 (6) 及守恒，
$$
       \partial_i U_l+\delta_{il}\operatorname{div}U
            -\tfrac23\partial_l U_i+H_{il}+p_i\partial_k H_{kl}=0.   \tag{7}
$$
记 $r=|p|$，$n=p/r$。矩阵
$$
              K_{il}(e)=r^2\int_{S^2} n_k F_{i;kl}(r n)\,d\omega(n)
$$
与 $r$ 无关。它随 $e$ 共同正交协变，必为标量阵加 $ee^t$ 的倍数。为消去后一项，对 $e$ 乘任一固定实对称无迹矩阵 $S$ 的二次型 $e^t S e$ 作球面积分。下文 $U,H,F$ 暂指这个积分后的量。

写 $m=S n,\ s=n^t S n$。按保留 $n$ 的正交群分解线性于 $S$ 的张量，必有径向函数 $A,B_1,C,D_1,G$ 使
$$
 \begin{split}
       U&=A m+B_1 s n,\\
       rH&= C S+D_1(nm^t+mn^t-\tfrac23s I_{\rm mat})
                      +G s(nn^t-I_{\rm mat}/3).
 \end{split}                                                       \tag{8}
$$
的确 $S$ 在切面上分为无迹二张量、法切向量和标量，三类各出现一次。令 $L=r\partial_r$。将 (8) 代入 $r$ 乘 (7)，按
$S_{il}, m_i n_l,n_i m_l,s\delta_{il},s n_i n_l$
取系数，得到一个常系数多项式矩阵 $M(L)$ 乘五个径向函数为零。只需算 $M(-2)$。为便于核算，把五个函数均换成常数乘 $r^\lambda$，去掉共同幂后有
$$
 \begin{split}
     r\partial_i U_l&=A[S_{il}+(\lambda-1)n_i m_l]
          +B_1[s\delta_{il}+2m_i n_l+(\lambda-3)s n_i n_l],\\
     r^2\partial_k H_{kl}
        &=\left[(\lambda-1)C+(\lambda+2/3)D_1-2G/3\right]m_l\\
        &\quad+\left[\lambda D_1/3+(2\lambda/3+2)G\right]s n_l .
 \end{split}
$$
故在 $\lambda=-2$ 时各行乘非零常数后为
$$
 \begin{pmatrix}
    1&0&3&0&0\\
    2&2&0&1&0\\
    -9&-4&-9&-1&-2\\
    -9&1&0&-2&-1\\
    0&-5&0&-2&5
 \end{pmatrix}.
$$
零向量方程的第一、二、四行依次给 $C=-A/3,\ D_1=-2A-2B_1,\ G=5B_1-5A$，余两行给 $6A-12B_1=24B_1-21A=0$。故 $\det M(-2)\ne0$。

以伴随矩阵左乘，五个实际径向函数分别被 $(\det M)(L)$ 湮灭。按 (6)、(8)，加权后的 $r^{-2}K$ 只是这五个函数的常系数线性组合。但 $K$ 与半径无关，代入得 $(\det M)(-2)\,K=0$。故对所有 $S$ 的加权通量均为零，原 $K(e)$ 只能是标量阵。这一步不要求任何一个磁矩在额外的伸缩下协变。

## 读回原来的通量

将 $p$ 的球面通量变回原坐标。单位平移速度 $e_j$ 变为 $v_j(u)=|u|^2 e_j-2u_j u$，因为逆变换的微分把该向量这样推前，张量权与曲面 Jacobian 给出同一通量。在 $u=y$，速度为 $a^2 J_e e_j$，$\sigma_{v_j}(y)=-2a e_j^{\rm coord}$，这里 $e_j^{\rm coord}$ 是轴向量 $e$ 的第 $j$ 坐标。像球包住 $y$，可用守恒任意缩小。转动项及二次项由[转动通量](rotation.md)与[余速度估计](four.md#尺度界与通量余项)消失。把平移、伸缩通量分别换成 $D,E$，多出的磁点及其导数与左端正交。故原 $K_{ij}$ 正是 (1) 左边乘 $a^2$，完成证明。
