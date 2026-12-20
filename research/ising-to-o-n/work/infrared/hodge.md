# 中段球面输运的距离平方下界

有限图上只需两个分离支撑和二次相互作用。把两端的线性响应限制到中段自旋的**边缘律**，该律在两个方向上的无穷小二次输运代价之和，至少为端到端横向响应乘上分离距离的平方，常数与横截面无关。两端分别使用错开的截断，不损失入口容量和实际传输之比。

在自由柱的应用中，可把两个方向都实现为真实的整体旋转。若精确中心出现异常，无穷小代价与任意有限转角的平方距离之间必须有发散的比值。以下没有排除这种发散。

## 中段边缘律

设 $s_i\in S^{N-1}$，$N\ge2$。有限图按层排列，边只在同层或相邻层。取连续的 $r$ 层为 $B$，在本节把它们从 $1$ 到 $r$ 编号。相邻层之间相互作用的指数为 $\sum_{ij}J_{ij}s_i\cdot s_j$，$J_{ij}\ge0$，各点与其它层的耦合度之和至多为 $D_0>0$。允许任意光滑层内势及端部延伸。对严格在 $B$ 左右外侧的实观测 $F,G$，取各自均值为零，并令
$$
 \mu=\text{中段边缘律},\qquad
 P=\mathbb E[F\mid s_B],\qquad Q=\mathbb E[G\mid s_B].
$$
$P,Q$ 分别只依赖首末层，且 $\gamma=\mathbb E(FG)=\mu(PQ)$。对球面乘积体积形式写 $d\mu=e^{-V}d\sigma$。积分掉外部只在首末层各增加一个光滑势，两层间没有新边。

用球面乘积的标准度量。定义
$$
 {\cal A}(P)=\sup_{\varphi}\frac{\mu(P\varphi)^2}
                         {\sum_{i\in B}\mu|\nabla_i\varphi|^2},
$$
取遍非常数光滑实函数，$Q$ 同理。则 $r\ge12$ 时有
$$
 \boxed{\qquad
      r^2|\gamma|\le C D_0\sqrt{{\cal A}(P){\cal A}(Q)} .
 \qquad}                                                            \tag{1}
$$
无场强或混合率假设。若观测只在首末层，直接取 $P=F,Q=G$ 也适用。

## 分开两段的截断

以 $d$ 为外微分，$d^*$ 为 $L^2(\mu)$ 伴随，$\mathcal L=d^*d$ 作用在函数上，$\mathcal H=dd^*+d^*d$ 作用在一阶形式上。令
$$
 \psi=\mathcal L^{-1}P,\qquad \xi=\mathcal L^{-1}Q,\qquad
 \alpha=d\psi,\qquad \delta=d\xi .
$$
紧连通流形上密度光滑严格正，均值零子空间的解存在唯一，由椭圆正则性光滑。分部积分给出
$$
 {\cal A}(P)=\|\alpha\|_2^2=\mu(P\psi),\qquad
 d^*\alpha=P,\quad d\alpha=0,\quad\mathcal H\alpha=dP .
$$
同理 $\|\delta\|_2^2={\cal A}(Q)$，$\mathcal H\delta=dQ$。也就是说，$\alpha$ 是所有满足 $d^*a=P$ 的切向量场中二阶范数最小的一个，这由它和无散场正交可见。

把一阶形式按自旋点写成分块，$f$ 表示第 $k$ 层乘常数 $f_k$，即 $(f\alpha)_i=f_{k(i)}\alpha_i$。$\mathcal H$ 在 $i\ne j$ 间的非对角块仅为 $\nabla_i\nabla_j V$。事实上用 $d^*=d^*_{\sigma}+\iota_{\nabla V}$，未加权的 Hodge 算子在乘积上保持一阶形式的各点分量，新项为沿 $\nabla V$ 的协变微分加 $\operatorname{Hess} V$。也可在各点法坐标下展开，$dd^*$ 和 $d^*d$ 的混合二阶导数互相消去。对于不同层的 $i,j$，该块在切向量 $a_i,b_j$ 上的双线性型为 $-J_{ij}a_i\cdot b_j$，这里内积在共同环境空间中取。

取 $f_1=0$。将二次型减去 $\langle f^2\alpha,\mathcal H\alpha\rangle=0$，同层项全部消去，得到
$$
 \|\mathcal H^{1/2} f\alpha\|_2^2
 = \sum_{k=1}^{r-1} (f_{k+1}-f_k)^2
       \sum_{i\in k,\,j\in k+1} J_{ij}\,\mu(\alpha_i\cdot\alpha_j).
                                                                    \tag{2}
$$
每个内和都非负，只须让 $f$ 在这一处跳一步。

令 $f$ 从零升至一，斜率只在前面三分之一内，令 $g$ 从一降至零，斜率只在后面三分之一内，两者都逐层线性，单步变化至多 $4/r$。由
$\mathcal H(f\alpha)=[\mathcal H,f]\alpha+f\,dP$，该形式的非零分量只出现在 $f$ 跳变的层对上。故
$$
 \begin{aligned}
 \gamma
 &=\langle\alpha,dQ\rangle=\langle f\alpha,\mathcal H\delta\rangle\\
 &=\langle\mathcal H(f\alpha),g\delta\rangle\\
 &\le\|\mathcal H^{1/2}f\alpha\|_2\,
        \|\mathcal H^{1/2}g\delta\|_2 .
 \end{aligned}
$$
对绝对值同样成立。分别用 (2) 和 $2a\cdot b\le|a|^2+|b|^2$ 即得 (1)。

还可写 $c_k^\alpha=\sum_{i\in k,j\in k+1}J_{ij}\mu(\alpha_i\cdot\alpha_j)$，用 $\delta$ 定义 $c_k^\delta$。任取两组非空层间截面 $I,J$，$I$ 全在 $J$ 前且不共用层。若 $\gamma\ne0$，则有
$$
 |\gamma|^2
   \left(\sum_{k\in I}1/c_k^\alpha\right)
   \left(\sum_{k\in J}1/c_k^\delta\right)\le1.                       \tag{3}
$$
取 $f,g$ 在指定截面上的步长分别正比于相应内和的倒数。分母若为零，则单次跳变已得 $\gamma=0$。

## 两个不同平面的整体旋转

沿用[齐次中间场](../ising-ii/prism/uniform.md)的三个区域和四张自由柱，三维，固定 $N\ge5$，$\beta>0$，$m_*=0$。横截面积为 $A$，两原端面 $S,V_0$ 相距 $n$，截面各边与 $n$ 同阶，$B$ 为中间三分之一。取五条正交单位轴 $X,T,U,Y,Z$，同一字母也表示相应自旋坐标。取 $a,b>0$，$a^2+b^2=1$，例如 $a=b=1/\sqrt2$。设
$$
 L=t\mathbf1_S,\quad R=s\mathbf1_{V_0},\quad
 W=w_n\mathbf1_B,\qquad w_n=b_n\log(2n)/n^2.
$$
$b_n\to\infty$ 是同页按零端场代价所选的慢增序列。给图加向量场
$$
           L(aX+bT)+R(aX+bU)+WX .                                    \tag{4}
$$
写 $K_{ij}=\langle Y_iY_j\rangle$，$u=KL$，$v=KR$，$\gamma=L^{\mathsf T}KR$。$K$ 逐项非负，由整体旋转有
$$
 m^X=K[a(L+R)+W],\qquad m^T=b u,\qquad m^U=b v.                        \tag{5}
$$

若精确中心有沿柱方向不平移不变的聚点，仍必沿某列 $n$ 选到单张实际图和 $n^{-2}\le t,s\le (1+\beta)n^2$，使
$$
 \boxed{\quad
      c\frac{A}{n\log(2n)}\le\gamma\le C\frac A n,\qquad
      \sum_{i\in B}(u_i+v_i)\le C\frac{A}{n w_n}
                                \le \frac{C n^2\gamma}{b_n}.
 \quad}                                                             \tag{6}
$$
这里的常数允许依赖 $a,b$。为说明场方向的改动，按[四图交比](../ising-ii/prism/obstacle.md)在所有图和所有积分端场上使用同一个 $W$。零端场的压强代价不变。端面锁定的方向依次改成 $aX+bT$ 和 $aX+bU$，固定任意一端后相应延伸的因子仍与另一端无关。端场混合导数的绝对值由[余维二支配 (6)](../ising-ii/lorentz.md#任意分量数的协方差支配)至多为 $\sum_{i\in S,j\in V_0}K_{ij}$，因为三条受场轴已够用。按 (5) 该和至多为 $\min(A/(at),A/(as))$。在 $X,Y$ 平面作逐点旋转，所有 $T,U$ 项不变，故分离面容量给
$$
                    a^2\gamma+a W^{\mathsf T}u\le C_\beta A/n,
 \qquad             a^2\gamma+a W^{\mathsf T}v\le C_\beta A/n.
$$
于是保持原来的对数积分和[中心采样](../ising-ii/prism/sampling.md#临界常数)，即得 (6)。这一步只用横核，无需在新场上重建开迹。

取 $F=L\cdot Y,G=R\cdot Y$，在 $B$ 边缘律上应用 (1)。令 $D_T,D_U$ 分别是在 $T,Y$ 和 $U,Y$ 平面同时转动 $B$ 中所有自旋的生成元，符号约定为旋转 $T$ 轴到 $Y$ 轴、$U$ 轴到 $Y$ 轴。对光滑实函数 $\varphi$，记
$$
 \mathcal V_T=\sup_\varphi
      \frac{|\mu(D_T\varphi)|^2}{\sum_i\mu|\nabla_i\varphi|^2},
 \qquad
 \mathcal V_U=\sup_\varphi
      \frac{|\mu(D_U\varphi)|^2}{\sum_i\mu|\nabla_i\varphi|^2}.
$$
把整图同时旋转，$T,Y$ 转动只改变左端的场，$U,Y$ 转动只改变右端的场。故
$\mu(D_T\varphi)=b\mu(P\varphi)$，$\mu(D_U\varphi)=b\mu(Q\varphi)$，特别地
$$
             \sqrt{\mathcal V_T\mathcal V_U}
                         \ge c_{\beta,b} n^2\gamma.                  \tag{7}
$$

两个量确为球面乘积二次 Wasserstein 距离下相应轨道的速率平方。以 $R_t$ 为第一组转动，$\mu_t=(R_t)_*\mu$。速度场 $b\alpha$ 求解零时连续性方程，其随旋转的推前求解各时刻的同一方程。光滑流的积分和 Cauchy 给 $W_2(\mu,\mu_t)\le |t|\sqrt{\mathcal V_T}$。反向在最优耦合的最短测地线上对 $\varphi$ 作 Taylor 展开，得到
$$
 |\mu_t(\varphi)-\mu(\varphi)|
 \le W_2(\mu,\mu_t)\|\nabla\varphi\|_{L^2(\mu)}
     +\tfrac12\|\operatorname{Hess}\varphi\|_\infty W_2(\mu,\mu_t)^2 .
$$
除以 $|t|$ 后取下极限再对 $\varphi$ 取上确界即得。

## 有限转角和零角

令 $d_T(t)=W_2(\mu,(R_t)_*\mu)$，$d_U(t)$ 同理。沿用[反射耦合 (1)](../continuity/mirror.md#单次翻转)，取反射法向为 $(T-R_tT)/|T-R_tT|$，整图上只有左源有非零法向场，且为正。反射推前的整图律就是旋转后的律，因为所有其它源均不变。耦合限制到 $B$ 后满足
$$
 \mathbb E |s_i-s'_i|=b u_i |T-R_tT|
                =2b u_i|\sin(t/2)| .
$$
单位球弧长平方至多为弦长的 $\pi^2/2$ 倍，故
$$
 d_T(t)^2\le \pi^2 b |\sin(t/2)|\sum_{i\in B}u_i,\qquad
 d_U(t)^2\le \pi^2 b |\sin(t/2)|\sum_{i\in B}v_i.                     \tag{8}
$$
同一耦合的无穷小一阶版本为
$$
          |\mu(D_T\varphi)|\le b\sum_{i\in B}u_i
                         \operatorname{Lip}_i(\varphi),              \tag{9}
$$
其中 Lipschitz 常数对弦长取值。

由 (6)–(8)，任何异常列必有
$$
 \frac{\mathcal V_T+\mathcal V_U}{\sum_{i\in B}(u_i+v_i)}
     \ge c b_n\longrightarrow\infty,\qquad
 \frac{\sup_t[d_T(t)^2+d_U(t)^2]}{\mathcal V_T+\mathcal V_U}
     \le C/b_n.                                                      \tag{10}
$$
换言之，证明两个整体旋转的瞬时速率平方之和受 $C\sum_B(u_i+v_i)$ 控制，或只在 (6) 的样本上受轨道直径平方的固定倍数控制，就能得到普通自由立方盒精确中心的平移不变性。三轴都成立时由[平移不变态的分类](../continuity/sphere.md)识别全列局部极限。

还可对 (9) 直接取 $\varphi=\psi$ 和 $\xi$。此时 (7) 给
$$
 \sum_{i\in B}\big[u_i\operatorname{Lip}_i(\psi)+
                    v_i\operatorname{Lip}_i(\xi)\big]\ge c n^2\gamma .
$$
此处的势解只在中段边缘律上定义，不要求在端场很强的层上有一致导数。有限角度上界 (8) 随角度只给一次幂，不能直接除以 $t^2$ 后取极限。
