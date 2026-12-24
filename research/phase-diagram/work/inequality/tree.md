# 树上一般径向权的有符号比较

研究推导，待复核。沿用[原单元的树热方程](../../../ising-to-o-n/work/dimer-hit/tree-heat.md)，这里直接用实场下的二次型演化证明其中的正源条件。这样可以去掉多项式和整数径向幂的限制，不要求复场零点全在一条轴上。

## 结论

取有限树，$N\ge2$，$\alpha=N/2$。每点 $X_i\in\mathbb R^N$，写 $z_i=|X_i|^2/2$。相对于 Lebesgue 测度，联合密度正比于
$$
              \exp\left(-\frac12\sum_{ij} D_{ij}X_i\cdot X_j
                              +\sum_i V_i(z_i)\right),                \tag{1}
$$
其中实对称阵 $D$ 在树边外非对角元为零，在树边上非正。对光滑 $V_i:[0,\infty)\to\mathbb R$，假设
$$
 \begin{gathered}
          \boxed{\qquad
             \big[\alpha V_i'(z)+z V_i''(z)\big]'\le0 ,
                                   \qquad z\ge0 .\qquad}              \tag{2}\\
  \text{存在实数 }l_i\text{ 使 }\quad
       \limsup_{z\to\infty} V_i'(z)<l_i,\qquad
                             D-\operatorname{diag}(l_i)\succ0 .
 \end{gathered}
$$
则对任意非负实列 $u,v$ 及任意**有符号**实列 $w$，若 $X_w=\sum_i w_i X_i$ 等，有
$$
 \boxed{\qquad
  \operatorname{Cov}(X_u\cdot X_v,|X_w|^2)
           \le \frac{2}{N}\,\mathbb E(X_u\cdot X_w)
                                 \,\mathbb E(X_v\cdot X_w).
      \qquad}                                                        \tag{3}
$$
这也是[两处径向幂](two.md)中 (1) 的矩阵序。可取任意多点，允许在不同点用不同的权。只要有同一可积控制并在极限保留非零配分，也允许以矩收敛取极限。例如：

* 任意实数 $m_i\ge0$ 的幂 $z_i^{m_i}$。此处若没有其它径向作用，要求 $D\succ0$。
* 势 $V_i(z)=-\lambda_i z^{p_i}+b_i z$，$\lambda_i>0,\ p_i>1$，$b_i$ 任意。包括四次单点势。可再乘上述径向幂。
* 在指定点用 $V_i(z)=-L(z-r_i^2/2)^2$，$r_i>0$，令 $L\to\infty$，可以固定这些半径。若其它点均为高斯点，只需其精度主子阵正定。

前两项可先把 $\log z$ 和 $z^p$ 的自变量换成 $z+\epsilon$。对 $m\log(z+\epsilon)$，(2) 左侧为
$$
           -m\frac{(\alpha-1)z+(\alpha+1)\epsilon}{(z+\epsilon)^3}.
$$
对 $-(z+\epsilon)^p$ 则为
$$
     -p(p-1)(z+\epsilon)^{p-3}
                         [(\alpha+p-1)z+(\alpha+1)\epsilon].
$$
线性项不给贡献。固定这些势后，对 $\epsilon\downarrow0$ 可用高斯或超二次衰减控制。第三项在每个固定 $L$ 时可把要固定的点上的 $l_i$ 取为绝对值充分大的负数，使第二个假设成立。先对其它高斯点积分，得到固定点上至多指数于 $\sum z_i$ 的权和各阶矩读数。对这些 $z_i$ 在 $r_i^2/2$ 处按 $L^{-1/2}$ 换元即可得到固定半径极限。

## 先把无穷远处理为二次势

将 $D$ 换成 $D-\operatorname{diag}(l_i)$，$V_i$ 换成 $V_i-l_i z$，不改变模型和 (2)。故可设 $D\succ0$，每个势在充分远处导数严格负。为避免不必要的增长限制，写
$$
        T(z)=\alpha V'(z)+zV''(z),\qquad
        V'(z)=\int_0^1 s^{\alpha-1}T(sz)\,ds .
$$
$T$ 不增，所以 $V'$ 也不增，$T$ 在充分远处为负。取光滑截断 $0\le\psi\le1$，在 $[0,1]$ 为一，$[2,\infty)$ 为零。保持 $T_R(0)=T(0)$，令 $T_R'=\psi(z/R)T'$，再用上式恢复 $V_R$，保持 $V_R(0)=V(0)$。那么 $V_R$ 在 $[0,R]$ 上与 $V$ 一致，导数不增，故大 $R$ 时势有共同上界。原模型的矩由高斯控制取极限。因此只须处理 $T$ 在远处为负常数的情形。

此时可写 $e^{V(z)}=e^{-\lambda z}P(z)$，$\lambda>0$，$P>0$。在充分远处 $\log P$ 是常数加上 $Cz^{1-\alpha}$，$\alpha=1$ 时为常数加上 $C\log z$。故 $P(|x|^2/2)$ 至多多项式增长，其任意固定阶实偏导数的绝对值均不超过该函数的常数倍。

## 公共热流

只需取 $u=e_p,v=e_q$，允许 $p=q$。先设所有树边严格正，零耦合由连续性。取未加径向权时的高斯协方差 $A=D^{-1}$，以 $p$ 为根。各点除以 $A_{ip}/\sqrt{A_{pp}}$，式 (3) 的列权相应乘以同一正数。势的自变量只作正倍缩放，保持 (2) 和上节尾部形式。于是可设 $A_{\cdot p}=\mathbf1$，高斯由根方差一加各边独立增量产生。这由树上给定父点后的高斯条件独立与 $A_{ip}=A_{i,\text{父}}A_{\text{父},p}/A_{\text{父},\text{父}}$ 得到。

从叶子向根，先取子树的独立直和，再对同一子树的全体点同时加方差 $t$ 的一份独立高斯。每个阶段的协方差亦记 $A$，允许退化。给每行平移变量 $Y_i$，定义
$$
      \Lambda(Y)=\log\mathbb E\exp\sum_i V_i(|X_i+Y_i|^2/2),
$$
其中期望使用未重权的高斯。$\nabla_W$ 表示沿 $Y_i\mapsto Y_i+W_i v$ 对 $v\in\mathbb R^N$ 的梯度，$\nabla=\nabla_{\mathbf1}$。先作各次微分，再在共同平移 $Y_i=y$ 处读取。置 $r=|y|$，$z=r^2/2$，$f=\partial_z\Lambda$，并写
$$
 \begin{gathered}
    \nabla_W\Lambda=y\,G,\quad \ell=G+2z G',\quad
    T[W]=\tfrac12\operatorname{tr}\nabla_W^2\Lambda,\qquad
    K[W]=-T[W]',\\
    \mathcal H=\tfrac12\Delta+\nabla\Lambda\cdot\nabla,\qquad
    \mathcal L=z\partial_z^2+(\alpha+2zf)\partial_z .
 \end{gathered}
$$
此处起撇号表示 $\partial_z$，点号表示公共方差导数。$G,\ell$ 都是 $W$ 的线性型。$\mathcal L$ 是 $\mathcal H$ 限制在径向函数上的算子。所有 $z=0$ 值取光滑延拓。

在任一有限流段，$\Lambda$ 对全部位移的二阶及以上各固定阶导数一致有界，一阶导数至多线性增长。事实上先把上节 $e^{-\lambda_i z_i}$ 合入高斯。记 $L=\operatorname{diag}(\lambda_i)$。完成平方后，原对数积分等于一个二次多项式加上某个 $P_i$ 乘积平均的对数。新高斯的均值为 $(I+AL)^{-1}Y$，协方差与 $Y$ 无关。此变换在线段上有界，也可在退化高斯的独立坐标上完成平方。各阶导数和原函数之比有界由上节 $P_i$ 的导数界直接得到。于是 $f,\ell,K$ 等在 $z\ge0$ 有统一界。原点的径向商只需用高一两阶位移导数及对称性。

## 迹导数的正性不需要谱展开

公共高斯热方程给
$$
   \dot\Lambda=\tfrac12\Delta\Lambda+\tfrac12|\nabla\Lambda|^2,\qquad
   \dot T[W]=\mathcal L T[W]+\tfrac12[\ell^2+(N-1)G^2].
$$
第二式因为 $\nabla\nabla_W\Lambda$ 在 $y$ 方向的特征值为 $\ell$，在横向为 $G$。再有 $2K[\mathbf1,W]=-\ell'-(N-1)G'$，左侧是 $K$ 的极化。对上式求负的径向导数并合并一次项，得到
$$
 \boxed{\quad
 \dot K[W]=(\mathcal L+\partial_z+2f+2zf') K[W]
                +2\ell K[\mathbf1,W]+2(N-1)z(G')^2 .
 \quad}                                                              \tag{4}
$$
因为 $-\ell\ell'-(N-1)GG'=2\ell K[\mathbf1,W]+(N-1)(\ell-G)G'$。特别末项始终非负。

单点还没有加入增量时 $T[W]=W_i^2(\alpha V_i'+zV_i'')$，故 (2) 正是 $K\succeq0$。各独立块作直和时 $K$ 直接相加。(4) 又在加入公共增量时保持正性。具体说，将 $K$ 加上 $\epsilon e^{Ct}(1+z)I$，由 $f,2zf',\ell$ 的一致界，可取 $C$ 足够大，使改后矩阵满足 (4) 右侧末项再加严格正定阵。若首次接触零方向 $W$，极化项必为零。在这个固定方向上，时间导数非正而空间算子给非负值，包括 $z=0$ 处一阶系数为 $\alpha+1$ 的右导数。矛盾。所加项保证接触在有界区间，最后令 $\epsilon\downarrow0$。

## 单点沿路径的 Jacobian

在含 $q$ 的块内令 $a=A_{\cdot q}$。加公共增量时 $\dot a=\mathbf1$。取
$$
           U=y+\nabla_a\Lambda=y k,\qquad
           P_*=\nabla U,\qquad p_\parallel=k+2zk'.
$$
$P_*$ 的纵横特征值为 $p_\parallel,k$。有
$$
          \dot U=\mathcal H U,\qquad
          \dot P_*=\mathcal H P_*+P_*\nabla^2\Lambda .               \tag{5}
$$
第一式来自 $\dot a=\mathbf1$ 给出的额外漂移，第二式直接求导。两个矩阵 $P_*,\nabla^2\Lambda$ 的纵横分解一致，故相乘仍对称。刚纳入 $q$ 而尚未加其父增量时，$a=0$，故 $P_*=I$。接到其它独立块时 $a$ 以零延拓，$P_*$ 不变。每段上若起始 $P_*\succeq cI$，则 $P_*\succeq c e^{-Ct} I$，其中 $C$ 可取大于 $\sup\|\nabla^2\Lambda\|$。对差阵在首次接触的方向应用 (5) 即可，严格化仍可加 $\epsilon e^{C't}(1+|y|^2)I$，因漂移至多线性增长而可取足够大的 $C'$。因此 $k,p_\parallel$ 有严格正下界，所用下界可以依赖图和截断。

## 从树上热方程取回混合比较

记 $\nabla_a\nabla_W\Lambda$ 的横向、纵向特征值为 $R_{aW},L_{aW}$，令 $d=N-1$，置
$$
 b[W]=\frac{R_{aW}-L_{aW}}{2z},\quad
 \nabla_a T[W]=-y D_*[W],\quad
 H[W]=D_*[W]-\frac{dz\, b[W]^2}{k}.
$$
$\nabla_a T[W]$ 在共同平移前求导。由[原单元的平方修正恒等式](../../../ising-to-o-n/work/dimer-hit/tree-heat.md#平方修正)，
$$
 \begin{aligned}
 \dot H[W]={}&(\mathcal L+\partial_z+f)H[W]
                    +2\ell H[\mathbf1,W] +p_\parallel K[W]\\
             &+\frac d k\left[\left(\alpha+\tfrac12\right)b^2+
                 2\left(z(b'-b k'/k)+\tfrac b2\right)^2\right].
 \end{aligned}                                                        \tag{6}
$$
所引计算仅用 $\Lambda$ 的公共热方程、$\dot a=\mathbf1$ 和旋转对称，在本页光滑截断下逐式适用。由 (4)、(5)，(6) 的两项源都半正定。$H$ 由位移导数界及 $k$ 的正下界一致有界。在 $a=0$ 时为零，接独立块时保持，故与 (4) 相同的首次接触证明给 $H\succeq0$。特别 $D_*[W]\ge0$。

最后记 $p(A)$ 为零位移的重权因子平均，$R=\nabla_A\log p$。置 $u=A e_p=\mathbf1$、$v=A e_q=a$、$J_*=(uv^{\mathsf T}+vu^{\mathsf T})/2$。高斯微分有
$$
  T[W]=\partial_{WW^{\mathsf T}}\Lambda-\tfrac12|\nabla_W\Lambda|^2,
 \qquad R_{ij}=\alpha\,\partial_{Y_i^1}\partial_{Y_j^1}\Lambda(0).
$$
在第一式沿 $u,a$ 作一次混合导数，取同一内部坐标并回到零位移，得
$$
       \alpha^2 D_*[W]
          =W^{\mathsf T}(R J_* R-\alpha\,\mathrm dR[J_*])W .
$$
这一步只用零场一阶导数为零、二阶导数在内部各轴一致，以及 $\nabla_a T=-yD_*$。由[高斯精度微分](two.md#只保留带幂点)式 (2) 取 $W=A w$ 即得 (3)。

在一般图上，给定外部场方向的公共热流仍有 (4)，但不能按本文的直和及公共增量从各单点建起任意逆 $M$ 矩阵。从不同方向的场合并而来时，式 (4) 的纵横分解不再适用。
