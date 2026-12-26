# 一张平面上两个二值报告的互信息判等

**研究推导，待复核。** 三维最近邻铁磁 XY，取 $\beta_\chi$ 的零场自由态。使用[薄层磁测试和真二荷](curve.md)的记号及其原格输入，不假设磁场全列收敛。先做空间上分开的两个有界观测，再给出一张格层上的实现。两个报告在给定该层后独立，允许各自读取整张层。有限版只用自由盒的整张截面。

## 双侧报告

沿用 $B_{j,R},H_R(t),\lambda_j,\Phi_R,U_R,\mathcal K$。在原点附近取小开球 $D$，闭包包含在 $\{|x|<1/4\}$ 中。取非负实 $\psi_j\in C_c^\infty(D)$，模至多一，线性张成在紧支连续测试中一致稠密，$\psi_1$ 非零。另选 $\lambda'_j\in(j,j+1/2)$，两张指数表合起来在有理数域上线性无关。即使 $\lambda_j$ 已经固定，仍可逐枚避开可数有理张成。写
$$
 V_R(t)=c\sum_{j\ge1}2^{-j}e^{-t\lambda'_j}
                   \operatorname{Re} U_R(\psi_j),\qquad c>0.
$$
$H_R^\perp(t)$ 将 $H_R(t)$ 中所有内部探测方向同时转 $\pi/2$。两表都可只保留前 $J(R)\to\infty$ 项。取 $0<\alpha,\beta<1$，在给定原自旋后，以独立私有随机数产生两个 $\{\pm1\}$ 值报告 $A,B$，其条件均值为
$$
    L_R(t)=\alpha\sin V_R(t),\qquad
    N_R(t)=\frac\beta2\big[\cos H_R(t)-\cos H_R^\perp(t)\big].
                                                                    \tag{1}
$$
自旋同时转 $\pi/2$ 使两个均值都变号，故两个报告都无偏。反演内角方向的选择不影响以下式子。记 $\rho_R(t)=E[AB]$。由同一旋转，
$$
 \begin{aligned}
   \rho_R(t)&=\alpha\beta E[\sin V_R(t)\cos H_R(t)],\\
   \Pr(A=a,B=b)&=(1+ab\rho_R(t))/4,\quad a,b=\pm1,\\
   I_R(t)&= I(A:B)=F(\rho_R(t)),\\
   F(u)&=\tfrac12\big[(1+u)\log(1+u)+(1-u)\log(1-u)\big].
 \end{aligned}                                                     \tag{2}
$$
无论 $R,t$，每格概率都至少为 $(1-\alpha\beta)/4$。

**结论。** 固定以上试验。沿磁场律趋于 $P\in\mathcal K$ 的每一列，$\rho_R,I_R$ 趋于实解析曲线 $\rho_P,I_P$。收敛在任意正参数紧段连同各阶导数成立。两张映射
$$
            P\longmapsto\rho_P,\qquad P\longmapsto I_P             \tag{3}
$$
均为到其像的同胚。任意两条不同的极限互信息曲线在充分大的 $t$ 上有严格的固定顺序。只比较任意给定的趋于正无穷的参数列也能判等。

## 从信息曲线恢复磁律

[联合指数矩 (2)](../companion.md#有界局部函数的指数矩)及[磁迹矩界](curve.md#联合场和远处的单点)给
$$
 \|\operatorname{Re} U_R(\psi_j)\|_k\lesssim k,\qquad
 \|B_{j,R}\|_k+\|B_{j,R}^{\perp}\|_k\lesssim\sqrt k
 \qquad(k\ge2).
$$
因此对正实紧段取充分薄的复邻域，虚部系数的绝对和足够小，(2) 的三角函数积有一致二阶矩界。有限截断按联合收敛取极限，余项以矩界求和消去。由局部一致有界和实轴上的收敛得到局部全纯收敛及各阶导数收敛。$|\rho_R|\le\alpha\beta<1$ 在实轴成立，缩小复邻域即能复合 $F$。同一论证及联合律随磁律连续，给 (3) 的连续性。

取 $t$ 充分大，两张表中全部系数绝对和都小。以幂级数展开 $\sin V\cos H$ 得绝对收敛的实指数级数。具体说，若 $V,H$ 的次数为 $k,l$，逐项取绝对值、按 Hölder 估计并求和，上界为
$$
          \frac{(C k \sum_j c2^{-j} e^{-t\lambda'_j})^k}{k!}
          \frac{(C\sqrt l \sum_j 2^{-j} e^{-t\lambda_j})^l}{l!}
$$
乘固定常数，零次按一。$k$ 为奇数，$l$ 为偶数，$l=0$ 的项全因旋转消失。故首项为
$$
      -\frac{\alpha\beta c}{16}
          E_P[\operatorname{Re} U(\psi_1)B_1^2]\,
                            e^{-t(\lambda'_1+2\lambda_1)} .        \tag{4}
$$
期望有一致严格正下界。对 $\psi_1$ 的正区及第一层测试的两块相隔正区用[分离三点](curve.md#一维参数上的系数)，其余部分非负。下一指数严格更大，故所有 $P$ 在同一尾段有 $\rho_P(t)<0$。此段上 (2) 中的 $F$ 严格单调，互信息恢复相关系数。

指数表的独立性和局部有限性允许逐个读出系数。保留恰含一枚 $V$ 的项，得到
$$
   c E_P[\operatorname{Re} U(\psi_j)B_{i_1}\cdots B_{i_{2l}}]
                \qquad (j,l\ge1) .                                 \tag{5}
$$
每个系数只须除去已知非零的乘数。将 $\psi$ 缩到 $D$ 中一点，按[磁腿的解析延拓](curve.md#一维参数上的系数)恢复带一枚固定 $U$ 的全部分离磁矩，各乘同一 $c$。此处二荷和磁腿支撑相隔，磁腿可先取横向互离的小测试，故缩点无碰撞。平移使二荷在原点。取总荷为 $-1$、在 $x_1>2$ 内的互离磁词 $Z$，有
$$
  \langle\Phi(0) Z\rangle_P
   =\lim_{\delta\downarrow0}
       \frac{c\langle U(0)\bar\Phi(\delta e_2) Z\rangle_P}
            {c\langle U(0)\bar\Phi(\delta e_2)\bar\Phi(e_1)\rangle_P}.
                                                                    \tag{6}
$$
这正是[相对降阶 (7)](curve.md#把二荷降成一个普通标签)证明中的普通矩版本。于是用磁核的解析性、无接触项和矩确定性恢复 $P$。给定 $P$ 后 (4) 还可恢复 $c$。因此也可让 $c$ 随 $R$ 在固定正紧段内变动，极限曲线分辨二元组 $(P,\lim c)$。固定 $c$ 时，紧性给 (3) 的逆连续。首个有差别的系数控制充分大参数上的差号，证明结论。

## 一层实现和有限误差

在无限格层 $\Pi_R=\{x_1=\lfloor R/2\rfloor\}$ 上给定所有原自旋。以
$$
                E[L_R(t)\mid\Pi_R],\qquad E[N_R(t)\mid\Pi_R]
$$
为两个新条件均值，独立产生报告。两原观测分属两边，由[整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，两个边缘和乘积均值不变，故 (2) 完全相同。

还可用一张**有限自由盒截面**。固定 $C_0$ 足够大使原观测支在 $Q_{C_0R}$。取 $M>16 C_0$，仅在自由盒 $Q_{\lfloor MR\rfloor}$ 试验。条件均值改为该盒中给定 $\Pi_R$ 截面的条件均值，即固定该截面后分别在两个半盒中积分，均用相同的 $a_R,b_R$。有限图的条件独立使此试验与该盒中 (1) 的两报告同律。以 $p,q$ 表全格和此盒在 $Q_{C_0R}$ 的原自旋边缘。有固定 $\xi>1/2$ 使
$$
     \log\sup dp/dq
       \le 2\log(2)\,T(Q_{C_0R},\partial Q_{\lfloor MR\rfloor})
       \le C M^{-\xi}.                                               \tag{7}
$$
首步用[删边比较 (9)](../../ising-ii/annulus/twist.md#任意记录与删边集合)和[扭转角压强 (1)](../../lee/phase/angle.md#定理)，第二步用[小接线 (1)](../smoothing/pin.md)及[标准柱上界](meeting.md#下游)。这里 $T$ 是盒上的相对转角曲率。于是两报告律的总变差及实轴上 $I_R$ 的误差均为 $O(M^{-\xi})$，后者用报告概率的统一正底。可预设 $M=M(R)\to\infty$ 任意慢。

(7) 比较在各自参考律下实现的报告。它没有把无限态的整层条件均值替换为给定该层某一片的条件均值。这里也未证明两个核在连续平面上有与格距无关的实现。

## 两份试验的一个信息差

取任一有内点的正实紧段 $J$，公开参数 $t$ 在其上均匀分布。以独立公平位 $D_0$ 选择用 $P$ 或 $Q$ 的极限报告律。由于二者边缘均匀，链式公式给
$$
 \begin{aligned}
  \mathcal J(P,Q)
     &= I(D_0:A,B\mid t)=I(A:B\mid D_0,t)-I(A:B\mid t)\\
     &=\frac1{|J|}\int_J
        \left[\frac{F(\rho_P)+F(\rho_Q)}2-
                      F\left(\frac{\rho_P+\rho_Q}2\right)\right]dt\\
     &\asymp \frac1{|J|}\int_J|\rho_P(t)-\rho_Q(t)|^2dt .
 \end{aligned}                                                     \tag{8}
$$
末行由 $F''(u)=1/(1-u^2)$ 及 $|u|\le\alpha\beta$。故 $\mathcal J$ 连续且仅在 $P=Q$ 时为零，其平方根和一个给出原紧拓扑的距离可比。若需要有限的参数表，可在固定精度下取足够细的等距网格。由一致一阶导数界，网格平均的误差对全部 $P,Q$ 一致。把两份试验换成不同格距的试验，(8) 沿相应两列趋向同一公式。若用 (7) 的有限版，误差对选出的格距和公开参数也是一致的。
