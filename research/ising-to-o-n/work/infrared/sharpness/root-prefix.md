# 反演两种荷源后按根的前缀比较

## 全阶有符号估计

固定整数 $N\ge2$，写 $\alpha=N/2$。$A$ 为实对称正定逆 $M$ 矩阵，阶数任意。采用[径向积和式](../../dimer-hit/cubic/minor.md#一个只涉及标记行的不等式)的记号
$$
 p(A)=\operatorname{per}_\alpha A,\qquad
 M_{ij}=\partial_{A_{ij}}\log p,\qquad
 Q=Q_A(U)=\frac{MUU^\mathsf T M}{\alpha}
                                    -\partial_{UU^\mathsf T} M .
$$
一阶偏导按有向矩阵元独立计算，再回到对称点。$U$ 的所有坐标严格正，无须 $A^{-1}U\ge0$。对任意实列 $V$ 记
$$
 Q[V]=V^\mathsf T QV,\quad R=QU,\qquad
 D[V]=\sum_i R_i V_i^2/U_i,\quad
                     E[V]=(V^\mathsf T R)^2/Q[U] .
$$

**定理。** $R_i>0$。取 $\theta=(3N-2)/(N+2),\ \eta=2N/(N+2)$，则
$$
     \boxed{\quad
             -\theta(D[V]-E[V])\le Q[V]-E[V]
                         \le\eta(D[V]-E[V]).
           \quad}                                                     \tag{1}
$$
特别地，若 $V_i/U_i\in[m,M_*]$，$0<m\le M_*$，则
$$
             Q[V]\ \ge\
             \left[1-\frac{\theta(M_*-m)^2}{4m M_*}\right] E[V] .      \tag{2}
$$
故 $M_*/m\le3$ 时任意阶数的径向锐上界成立，且有严格余量。在 $N$ 固定时 (2) 的允许比值还可更大。这里的 (1) 控制整个实空间，未推出所有方向的 $Q[V]\ge0$。

## 球面版本

取任意有限零场铁磁单位球面图，$S_u=\sum u_i s_i$。固定非负非零列 $u$，实列 $v$ 支撑在 $u>0$ 的点上。写
$$
       \mathcal Q_u[v]=
          \frac2N\langle S_u\cdot S_v\rangle^2
            -\operatorname{Cov}(|S_u|^2,|S_v|^2),
       \qquad \mathcal R_i=\mathcal Q_u[u,e_i]
$$
最后一式表示极化。则 $\mathcal R_i\ge0$，$\mathcal Q_u[u]>0$，且 (1)、(2) 仍成立，把 $U,V,Q,R$ 对应换成 $u,v,\mathcal Q_u,\mathcal R$。在 $u_i=0$ 的位置，$D[v]$ 中的项取零。特别地对任意 $u$ 和 $m u\le v\le M_* u$，$0<m\le M_*\le3m$，都有
$$
               \operatorname{Cov}(|S_u|^2,|S_v|^2)
                         \le \frac2N\langle S_u\cdot S_v\rangle^2 .
$$
不同支撑的两列并不在这个正性范围内。末节给出取极限的说明。

## 齐次反演

先证矩阵结论。对 $A$ 作正对角合同，对 $U,V$ 作同一正对角变换，$Q$ 的二次型不变。故可设 $U=\mathbf1$，令矩阵阶数为 $n$。取 $N$ 列独立的实中心高斯，单列协方差为 $A$，行向量记为 $X_i$。以两套独立的复变量 $p,q$ 置
$$
 \Phi(p,q)=2^{-n}\mathbb E\prod_i
        \left|X_i+\tfrac{\mathrm i}2(p_i+q_i)e_1
                             +\tfrac12(p_i-q_i)e_2\right|^2 ,
$$
这里平方按复双线性延拓。本节的 $p$ 是源，与矩阵函数 $p(A)$ 以参数区分。由[标记高斯的波算子](../wave-root.md)和[两种荷源](../regression.md#任意一个中点)，$\Phi$ 是实稳定多项式。直接地，上半平面条件给
$\operatorname{Im}(p_i+q_i)>|\operatorname{Im}(p_i-q_i)|$，故在波算子的锥管内。$A$ 有非负向量外积的和式分解，足够施用该定理。每个因子对两种源分别仿射。由整体转动，每个非零单项式两套总次数相等。系数实且总次数 $2k$ 时符号为 $(-1)^k$，也可把前两个分量用共轭圆高斯表示，展开后以非负的 $A$ 元配对。于是
$$
       P(p,v)=\left(\prod_i v_i\right)\Phi(p,-1/v)                    \tag{3}
$$
是齐次 $n$ 次的实稳定多项式，系数非负。特别
$P(x\mathbf1,\mathbf1)=\Phi(-x\mathbf1,\mathbf1)$，其最高次系数为 $2^{-n}$，常数项 $p(A)>0$。

先取 $P(x\mathbf1,\mathbf1)$ 的根互异，写成 $-s_\nu$，$0<s_1<\cdots<s_n$。对实列 $V$，在 $(t,h)$ 的零邻域写
$$
 P(x\mathbf1+tV,\mathbf1+hV)
               =2^{-n}\prod_{\nu=1}^n(x+s_\nu(t,h)).
$$
最高次系数保持不变。记 $s_\nu=s_\nu(0,0)$，$b_\nu=\partial_t s_\nu(0,0)$。以下性质将同时使用：
$$
 \begin{aligned}
      b_\nu&=\sum_i q_{\nu i}V_i,\qquad
         q_{\nu i}\ge0,\qquad
         \sum_i q_{\nu i}=\sum_\nu q_{\nu i}=1,\\
      \partial_h s_\nu(0,0)&=s_\nu b_\nu,\qquad
     \Lambda_k=-\sum_{\nu=1}^k\nabla^2_{t,h} s_\nu(0,0)\succeq0
                                \quad(1\le k\le n),\qquad \Lambda_n=0.
                                                                   \tag{4}
 \end{aligned}
$$

第一行用实稳定性与齐次性。对 $V=e_i$，正虚的 $t$ 不能使 $x$ 根进入上半平面，因此 $q_{\nu i}\ge0$，这里 $v=\mathbf1$ 是实边界特化。$V=\mathbf1$ 给第一种求和。所有 $s_\nu$ 之和是 $t,h$ 的仿射函数，关于 $t$ 的导数为 $\sum_i V_i$，由 $P$ 中唯一的 $p$ 次数为 $n$ 的项得到。故第二种求和也成立。$h$ 导数由两种源的交换对称和 (3)，具体地
$$
 \left.\partial_h\log P(x\mathbf1,\mathbf1+hV)\right|_0
   =\sum_i V_i-x\sum_\nu\frac{b_\nu}{x+s_\nu}
              =\sum_\nu\frac{s_\nu b_\nu}{x+s_\nu}.
$$

最后一行的矩阵不等式可直接用双曲多项式的前缀和凹性。也可限于每条实直线 $(t,h)=(a z,b z)$，对三元多项式
$$
        2^n P(x\mathbf1+a zV,y\mathbf1+b zV)
$$
用 [Lewis、Parrilo 与 Ramana 的 Lax 定理](https://arxiv.org/abs/math/0304104)。确实它齐次，在 $(1,0,0)$ 取一。对任意实 $y,z$，关于 $x$ 的根都实，因为实稳定性的实边界特化仍实稳定或恒零，而最高次系数为一。这就给出沿该方向的双曲性。故可写为 $\det(xI+yB+zC)$，其中 $B,C$ 为实对称矩阵。取 $y=1$，最小 $k$ 个特征值之和是所有秩 $k$ 正交投影 $P_0$ 下 $\operatorname{tr}(P_0(B+zC))$ 的下确界，关于 $z$ 凹。这证明 (4)，不要求各直线共享一个行列式表示。

## 三个阶次的比较

对 $\log\Phi$ 取两种源的 Hessian，采用矩阵记号
$$
       H(x)=-\partial_p^2\log\Phi(x\mathbf1,\mathbf1),\qquad
       C(x)=-\partial_p\partial_q\log\Phi(x\mathbf1,\mathbf1).
$$
这里 $C$ 对称，由交换两源及两源次数相等可知。以方括号表示在 $V$ 上的二次型。写
$$
     B_0=\sum_\nu b_\nu^2/s_\nu^2,\qquad
     D_0=\sum_{\nu,i}q_{\nu i}V_i^2/s_\nu^2,\qquad
                   H_0=H(0)[V],\quad C_1=C'(0)[V].
$$
核心比较为
$$
     \boxed{\quad
       B_0\le H_0\le D_0,\qquad
       |C_1-2B_0|\le\frac{2}{\sqrt3}
              \sqrt{(H_0-B_0)(H_0+2D_0-3B_0)}
                    \le2(D_0-B_0).
     \quad}                                                         \tag{5}
$$

先核对 $H(0)$ 的行和。取 (3) 中关于 $p$ 的一阶对数导数，再对 $x$ 求导，得到
$$
       H(-x)\mathbf1=\left(\sum_\nu
                          q_{\nu i}/(x+s_\nu)^2\right)_i .
$$
由 $\Phi$ 的实稳定性，$H(0)$ 逐项非负。对角元用仿射性即可，对异点是实稳定多仿射的 Rayleigh 不等式，亦见[回归比较](../regression.md#任意一个中点)所述实点性质。故 $H_0\le\sum_i V_i^2(H(0)\mathbf1)_i=D_0$。

以 $J(x)$ 表示 $-\partial_h^2 \log P(x\mathbf1,\mathbf1+hV)$ 在 $h=0$ 的值。两种源的次数相等给
$$
  J(x)=x^2 H(-x)[V]
               +\sum_i V_i^2\left(1-2x\sum_\nu
                                  \frac{q_{\nu i}}{x+s_\nu}\right).
$$
因此 $J''(0)/2=H_0+2D_0$。另外，对 $\log P$ 所取的负的 $tt,th$ 导数分别为 $H(-x)[V],C(-x)[V]$。由根乘积，三项合起来给
$$
 \begin{pmatrix}H(-x)[V]&C(-x)[V]\\ C(-x)[V]&J(x)\end{pmatrix}
  =\sum_\nu\frac{b_\nu^2}{(x+s_\nu)^2}
                \begin{pmatrix}1&s_\nu\\s_\nu&s_\nu^2\end{pmatrix}
         -\sum_\nu\frac{\nabla^2 s_\nu}{x+s_\nu}.
$$
在第一对角元取常数项，非对角元取 $-x$ 的系数，第二对角元取 $x^2$ 系数。以 $u_i=1/s_i$，$\delta_k^{(j)}=u_k^j-u_{k+1}^j$，用 (4) 分部求和得到
$$
 \begin{aligned}
    H_0-B_0&=\sum_{k<n}\delta_k^{(1)}(\Lambda_k)_{11},\\
    C_1-2B_0&=\sum_{k<n}\delta_k^{(2)}(\Lambda_k)_{12},\\
    H_0+2D_0-3B_0&=\sum_{k<n}\delta_k^{(3)}(\Lambda_k)_{22}.
 \end{aligned}                                                       \tag{6}
$$
由 $\Lambda_k\succeq0$ 和
$(\delta_k^{(2)})^2\le(4/3)\delta_k^{(1)}\delta_k^{(3)}$，
带权 Cauchy 不等式给出 (5)。此步分别对三个 Hessian 项使用一、二、三次逆根权，故不需要最大根与最小根之比有上界。

## 还原径向二次型

有精确恒等式
$$
             Q=N^2 C'(0)-N(N-2)H(0).                                \tag{7}
$$
说明系数。令 $Z(y)$ 是 $\Phi$ 的高斯定义中，将各行的平移改为实向量 $y_i$ 所得的积分。沿 $V$ 的向量梯度记为 $\nabla_V$，即每行平移再加 $V_i w$ 后对 $w$ 求梯度。协方差的秩一导数是 $\partial_{VV^\mathsf T} Z=\Delta_V Z/2$。在全行共同平移 $y_i=r e_1$ 处，令 $x=-r^2$，有
$$
 \Delta_V\log Z=2(2-N)x H(x)[V]+2N C(x)[V] .
$$
事实上在 $p=q=-\mathrm i r\mathbf1$ 取导数，第一轴的 Hessian 是 $2x H(x)+2C(x)$，每个其余轴的 Hessian 是 $-2xH(x)+2C(x)$，由平移的定义及正交不变性得到。零处还有
$$
        \nabla_V\log Z=\frac{2r}{N}V^\mathsf T M\mathbf1\, e_1
                                                           +O(r^3).
$$
因为在零平移处向量 Hessian 的迹为两倍协方差导数，按旋转对称均分到每轴。将这两式代入
$$
 \partial_{VV^\mathsf T}\log Z
            =\tfrac12\Delta_V\log Z+\tfrac12|\nabla_V\log Z|^2 ,
$$
然后在 $r=0$ 用共同平移的半个 Laplace 算子，即 $N$ 倍的 $r^2$ 系数，得到
$$
  \partial_{\mathbf1\mathbf1^\mathsf T}
          \partial_{VV^\mathsf T}\log p
          =N(N-2)H_0-N^2 C_1+\frac2N(V^\mathsf T M\mathbf1)^2 .
$$
这证明 (7)。

对与 $\mathbf1$ 的极化，$C'(0)\mathbf1=2H(0)\mathbf1$，可对上面的 $h$ 一阶导数再关于 $x$ 求导。故
$$
       R=N(N+2)H(0)\mathbf1,\qquad
       D[V]=N(N+2)D_0,\qquad
                    E[V]\le N(N+2)B_0.
$$
末式用 Cauchy，不需要 $V$ 同号。由 (5) 还得到
$$
 \frac{Q[V]}{N^2}
    \ge4B_0-(3-2/N)D_0,\qquad
 \frac{Q[V]}{N^2}
    \le2D_0-(1-2/N) B_0 .
$$
代入即是 (1)。重根情形可取极限。明确地，先在精度非对角严格负的开集内取单根扰动，判别式为关于协方差元的非零多项式，因为取互异对角元的独立高斯时根不同。再取闭包到原矩阵。各 $q_{\nu i}$ 组成双随机矩阵，可沿子列取极限，所有根参数保持在正的有限区间内，故 $R_i>0$ 仍成立。

最后，回到一般 $U$ 后按 $R_i U_i/Q[U]$ 取概率，变量为 $V_i/U_i$。在区间 $[m,M_*]$ 上，二阶矩与一阶矩平方之比至多为 $(m+M_*)^2/(4m M_*)$，只需平均 $(v-m)(v-M_*)\le0$ 再优化均值。这给出 (2)。

## 固定半径极限

给高斯场在每个点都放至少一个平方标记，允许重复。其未重权精度记为 $D_*$，协方差为 $B_*=D_*^{-1}$。仍先取严格正 $u$ 和任意实 $v$。取 $U=B_*u,\ V=B_*v$，每个标记重复使用该点的值。由[抵消自由高斯项](../../dimer-hit/cubic/minor.md#抵消自由高斯项)，标记高斯的 $\mathcal Q_u[v]$ 等于 $4 Q_A(U)[V]$，$A$ 是 $B_*$ 按标记复制出的阵。这里等式按微分公式直接成立，不要求 $v$ 非负。复制后的奇异阵可用同文的[克隆极限](../../dimer-hit/cubic/minor.md#固定半径极限)处理。注意在高斯的测试坐标上，$D[V]$ 对应的量是
$$
              \mathcal Q_u[u,v_*],\qquad
                 v_*=D_*\left(\frac{(B_*v)^2}{B_*u}\right),
$$
括号内逐坐标运算。确实，在 $Q$ 的坐标中与 $U$ 极化的另一列是 $V^2/U$，而 $B_*v_*$ 正是这个列在原点集上的取值。左边由 $4D[V]$ 得到。在 (1) 中若担心分母趋于零，可先整体乘以 $Q[U]$ 再作克隆极限。

对所求球面图，按同一固定半径极限取 $D_*=2L I-J$ 和每点 $L$ 枚标记。此时 $2L B_*\to I$，故 $v_*\to v^2/u$。标记高斯四阶以内各矩收敛到球面相应矩，因而 (1) 中各项在乘过 $Q[U]$ 后都有所述的极限。并且 $R_i>0$ 和 $B_*$ 非负给出球面 $\mathcal R_i\ge0$。若 $u$ 有零坐标，先加 $\epsilon\mathbf1$，再令 $\epsilon\downarrow0$。在 $v$ 允许的支撑上 $v^2/(u+\epsilon\mathbf1)$ 收敛至规定值。

最后，球面律有 $\mathcal Q_u[u]>0$。事实上取第一轴，$X=e_1\cdot S_u$ 的四阶累积量为
$-3\mathcal Q_u[u]/[N(N+2)]$。由[单方向的实根逼近](../../continuity/cone-source.md)及有界性，实场矩母函数为有限指数型偶整函数，零点只在纯虚轴。Hadamard 乘积分解中配对相反根，得正常数乘各 $1+z^2/\rho^2$，其中 $\rho>0,\ \sum\rho^{-2}<\infty$，一次指数因子由偶性消失。$X$ 不恒为零，故至少有一对根，从而四阶累积量严格负。可将分母除回，完成 (1) 和 (2) 的球面版本。
