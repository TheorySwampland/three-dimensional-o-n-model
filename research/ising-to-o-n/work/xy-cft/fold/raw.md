# 确定稀疏位置的整张真角表

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。先取[正下密度纪录或全格距下的全部大半径](../coboundary/tape.md)及该文式 (1)、(4)。这里去掉[真角表的随机掩膜](../channel/angle.md)，同时保留全部角谐波的任意固定指数权。下文不加柱曲率、单盒恢复或格距收敛速度。

## 位置和结论

取该文的 $a^2=X_R/R^3$，$\ell=X_R^{1/3}=R a^{2/3}$，$1<p<3/2$ 为二点上幂。正整数 $N\asymp a^{-2}$ 用于计数。$\Lambda$ 为 $Q_{C R}$ 内的任意确定格点集，点距至少 $c\ell$。因此 $|\Lambda|\le C'N$。在 W 下也可用 $a^2=E s_0^1s_{R e_1}^1$，因二点正规变化只改固定倍数。写 $z_x=s_x^1+\mathrm i s_x^2$，
$$
       S_B^b=\sum_{m\in(\mathbb Z\setminus\{0\})^B}
              e^{b\sum_{x\in B}|m_x|}\,E\prod_{x\in B} z_x^{m_x},
              \qquad B\subset\Lambda,\quad b\ge0,\quad S_\varnothing^b=1 .
$$
各项非负。令 $P$ 为 $\Lambda$ 上真角的联合密度，相对于各点独立的归一 Haar 角律 $\nu$。对任意固定 $A,b,u>0$ 有
$$
 \boxed{\qquad
     \sum_{B\subset\Lambda} e^{A |B|}(S_B^b)^2\le C_{A,b},
            \qquad \int (P^u+P^{-u})\,d\nu\le C_u .
       \qquad}                                                     \tag{1}
$$
常数可依赖固定几何及已有幂界。每点再独立通过任意概率核，相对于独立 Haar 分别经这些核得到的乘积参考，正负矩仍成立。第一个估计容许任意固定指数权，不声称这里的尾界有[逐格真号](../coboundary/tape.md#结论)的阶乘形。

## 相对全零角的稀疏正场

先证对任何固定 $D>0$，存在 $c_D>0$，使
$$
           \sum_{|B|=k} S_B^0
                      \le C_D e^{-Dk}(N/k)^{k/2}
                       \qquad(1\le k\le c_D N).                    \tag{2}
$$
以 $\delta_0$ 表相对 Haar 的零角点质量，$X_x=s_x^1$，$I_0(h)=E e^{hX_x}$。对 $0\le v\le c_0$ 可逐点上盖
$$
 \begin{aligned}
       \sum_{B\subset\Lambda} v^{|B|}S_B^0
         &= E\prod_{x\in\Lambda}(1-v+v\delta_0(\theta_x))\\
         &\le E\prod_{x\in\Lambda}\frac{e^{hX_x}}{I_0(h)},
                           \qquad h=C_0 v\le1 .                   \tag{3}
 \end{aligned}
$$
确实，使用[逐点正钉扎](../channel/angle.md#用正钉扎估一阶矩)时其余点均为真实钉扎、非负纵场或零场。待处理点未加本点场，此点磁化 $m_x$ 满足 $0\le m_x\le1-c$，对所有其它钉扎一致。因高次同号荷至多为此点磁化的相应次幂，零角密度至多 $1+C m_x$。另一方面归一化的 $e^{hX_x}/I_0(h)$ 的 Fourier 系数非负，一次余弦系数至少 $c' h$。取 $C_0$ 大，随后 $c_0$ 小，即得 (3)。保留 $I_0(h)$ 是为避免另付各点自身的增压。

令 $H=T a\mathbf1_\Lambda$，$T\ge1$，$H^{(-x)}$ 为删掉本点的场。[去对角的 Ward 行证明](../coboundary/tape.md#去对角的-ward-行)已给
$$
                m_{H^{(-x)}}(x)\le C a T^{1-\epsilon}
$$
于某个 $\epsilon>0$。该证明对任意上述稀疏位置成立，也可先把 $\Lambda$ 平移入正半空间，增加镜像再用单调性。取 $T<1$ 时直接用 $C a T$。由[磁化次可加](../../lee/response.md#正场与分离源)，
$$
   0\le m_H(x)-(\log I_0)'(Ta)\le m_{H^{(-x)}}(x).
$$
故对右端的归一化乘积求对数，沿 $h$ 积分得到至多 $C(1+(h/a)^{2-\epsilon})$。在 (3) 中取 $v=M\sqrt{k/N}$，先按 $D$ 固定足够大的 $M$，再限 $k\le (c_0/M)^2 N$。上界中的增压为 $o_M(k)$，得 (2)。

## 剩余大阶及带权平方和

对每个固定 $b$，存在 $\delta_R\to0$ 使
$$
             S_B^b\le \delta_R^{|B|}.                               \tag{4}
$$
取各点周围两两不邻接、半径为 $c'\ell$ 的微盒。给定盒外所有角，各中心条件独立。按[任意外角的双角比较](../../ising-ii/chirality.md#双角展开)及[同号矩比较](../../large-charge/ghost.md)，每点 $j$ 次非零角谐波的条件均值模至多 $m_+^{|j|}$，$m_+$ 为该微盒正钉边界下的中心磁化。由[零磁化](../../continuity/onset.md#定理)及 $\ell\to\infty$，有 $m_+\to0$。对带权谐波逐点求和即得。此处只需定性趋零。

在 $\Lambda^k$ 上以每个指标质量 $1/N$ 作有序求和，重复位置置零，记所得范数为 $\|\cdot\|_{r,k}$。取 $2<r<3/p$。按[极小星形边覆盖](../channel/angle.md#用极小边覆盖估高阶矩)有
$$
             \|S_B^b\|_{r,k}\le C_b^k (k/N)^{k/2}.                  \tag{5}
$$
说明适用范围。逐条抽星形边，余角荷用该文 (2) 的任意指数权版本，所选边带来的额外权至多 $e^{2b k}$。每个叶只付一条二点边。对任何固定 $x\in\Lambda$ 都有
$$
        \left(\sum_{y\in\Lambda\setminus x} G(x,y)^r/N\right)^{1/r}
                                      \le C a^2\le C'/N ,
$$
由打包和 $p r<3$。若有 $j$ 个星心，则有 $k-j$ 条边，叶分配计数抵消每个中心的度阶乘后，至多付 $C_b^k (k/N)^{k-j}$。用 $j\le k/2$、$k\le C'N$ 即得 (5)。

在 $k\le c_D N$ 时，由 (2) 及 $k!\le k^k$，
$$
             \|S_B^0\|_{1,k}
                         \le C_D e^{-Dk}(k/N)^{k/2}.
$$
取 $1/2=\theta+(1-\theta)/r$，在谐波上先用
$S_B^b\le (S_B^0)^\theta(S_B^{b/(1-\theta)})^{1-\theta}$，再对位置用同一次插值。于是
$$
        \sum_{|B|=k} (S_B^b)^2
             =\frac{N^k}{k!}\|S_B^b\|_{2,k}^2
                     \le C_D'(C_b'e^{-2\theta D})^k .
$$
这里 $C_b'$ 不依赖 $D$。取 $D$ 足够大即得 (1) 中所需小阶尾。若 $k>c_DN$，直接用 (4) 以及 $\binom{|\Lambda|}{k}\le (C''/c_D)^k$，代价也可小于任意固定底数的指数。有限个剩余半径可由有限能量及[任意谐波指数权](../channel/angle.md#全部非零角荷)的上界吸收。

## 固定放大及负矩

对任一固定 $L>1$，令 $P_L$ 为 $P$ 的每枚非零傅里叶系数乘以 $L^{|\operatorname{supp}m|}$ 后的函数。半径足够大时，$P_L$ 是概率密度，给定其余坐标后任一坐标的条件密度均在 $[1/2,2]$ 内。事实上给出上述微盒外部时，每个中心的条件密度为 $1+u_x$，$\|u_x\|_\infty\le\delta_R$，各点独立。$P_L$ 正是各点改为 $1+L u_x$ 后再平均。不改变微盒外部的先验。由 (1) 的首式及 Parseval，$\int P_L^2\le C_L$。

每点以概率 $1/L$ 保留该角，否则换成独立 Haar，所得密度恰为 $P$。对 $u\ge2$，将 $L$ 取到只依赖 $u$ 的充分大常数，则幂均值满足
$$
           M_u(P)\le M_2(P_L),\qquad
          M_{-u}(P)\ge M_{1/2}(P_L).
$$
这里 $M_\alpha(f)=(\int f^\alpha)^{1/\alpha}$。逐点将条件密度写为 $1+v$，其平均为一且 $v\in[-1/2,1]$。单点比较直接由 $\int(1+v/L)^{\pm u}=1+O_u(L^{-2}\int v^2)$、$\int(1+v)^2=1+\int v^2$ 及 $1-\int\sqrt{1+v}\gtrsim\int v^2$。张量化如[逐点幂均值比较](../channel/erasure.md#逐点比较)，中间每步未处理坐标的条件密度仍在同一区间，因为已有的刷新只作独立平均。$M_{1/2}(P_L)$ 由均值一及二阶上界有一致正下界。这证明 (1) 第二式。最后任意逐点通道只取原密度对输出的条件均值，结论由 Jensen 得到。
