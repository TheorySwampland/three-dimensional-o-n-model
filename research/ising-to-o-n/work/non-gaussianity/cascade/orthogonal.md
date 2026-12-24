# 三分量中沿第一色的正输运固定垂直二荷

**研究推导，待复核。** 在[牛顿平台](../plateau/selector.md)和固定强度的[正秩一增边](../arrival/polemode.md#固定增边参数)下，第一色磁平方给出一份正的振幅输运。取第三色和第二色的平方差，它的整套固定光滑窗口在这份输运中可以当作常数求导。于是同一份输运在第一色恢复斜率趋一处、第二色恢复斜率趋零处承载。这里没有使用一般圆周角图在增边下的超模序。

## 有限图与窗口

取三维最近邻零场球面，三分量，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 使用 W 和可积二荷牛顿纪录。先取热力学极限再取纪录格距极限。许可在有限图上按磁极点的规定再乘 $\exp((1-\delta)|X_R(f)|^2/2)$ 并归一，$0<\delta\le1$ 固定，$X_R(f)$ 为该页的方差一向量。以下 $\mathbb E$ 是正在用的有限图期望，极限也取相应倾斜。写单位自旋为 $(X_i,Y_i,Z_i)$。设
$$
   x_i=3X_i^2-1,\quad y_i=3Y_i^2-1,\quad z_i=3Z_i^2-1,\quad
   d_i=\tfrac32(Y_i^2-Z_i^2),\qquad
        y_i=-x_i/2+d_i,\quad z_i=-x_i/2-d_i .
$$
取非负窗的格点磁腿 $M$，可用该页的 $\sqrt{\delta}X_R(f)$。写
$$
      B(x)=2\mathbb E[M_X^2\mid x] .
$$
给定整张 $x$ 后，第一色符号与另外两色的角图独立。按[两块振幅的格条件](../../os/vector/cluster.md#振幅单调差与正链权)，$x$ 有格条件，$B$ 逐坐标不减。取任一非负向量场 $u_i(x)$ 满足
$$
       \mathbb E\sum_i u_i\,\partial_i P(x)
                       =\operatorname{Cov}(B,P(x))                 \tag{1}
$$
对所有光滑 $P$ 成立，例如[三角输运](../plateau/stein.md#逐点分位也有一份热相关费用)对 $x$ 作仿射换元后给出的 $u^B$。本页不要求预先指定坐标次序，也不需要向量场为梯度。

固定有限张非负光滑紧支窗口 $a_j$，包括确定正倍数的缩放，记 $a_{ji}=a_j(i/R)/(R^3 b_R)$。令
$$
       L_j=\sum_i a_{ji} x_i,\quad D_j=\sum_i a_{ji}d_i,\quad
                   U_j=\sum_i a_{ji}u_i\ge0 .
$$
在所用极限次序下，$(M,L,D)$ 有联合矩收敛，极限为磁高斯及其无迹 Wick 平方的相应读数。依据是[纯张量联合律](../frequency/residual.md#等式)及磁极点的固定强度换律。有界次矩的一致性由[二荷矩](../../large-charge/tensorhardy.md#结论)、固定 $\delta$ 时换律密度某个高于一次的矩及 Hölder 给出。倾斜对三色仍分别相乘，所以 $M_X$ 在极限中独立于 $D$。

## 转移公式

若 $P(l,d)$ 为实连续函数，关于 $l$ 有连续一阶导数，函数和这些导数至多多项式增长，则
$$
 \boxed{\qquad
     \mathbb E\sum_j U_j\,\partial_{l_j}P(L,D)
           -\operatorname{Cov}\big(2M_X^2,P(L,D)\big)
                        \longrightarrow0 .
         \qquad}                                                    \tag{2}
$$
每一固定窗口表和每一固定函数的误差对 (1) 的非负解一致。左侧对 $D$ 不取导数，尽管有限图给定 $x$ 后的 $D$ 的律一般随 $x$ 变化。

先取 $P(l,d)=\psi(l)\prod_{r=1}^k d_{j_r}$，$\psi$ 光滑有界且导数有界。令
$$
       K(x)=\mathbb E\left[\prod_{r=1}^k D_{j_r}\,\middle|\,x\right].
$$
有 $K\ge0,\ \partial_i K\le0$。确实令 $Y_i+\mathrm i Z_i=\sqrt{(2-x_i)/3}\exp(\mathrm i\phi_i)$，则 $d_i=(2-x_i)\cos(2\phi_i)/2$。展开每个余弦，配上反角表后，每项都是非负半径因子乘一个整数线性组合的余弦均值。该均值非负且随每条非负角耦合不减，由[圆周 Ginibre](../reconnect/wired.md#固定两个方向块)。随 $x_i$ 增加时半径及相关耦合均不增。端点光滑性可先在分子分母分别按角作用展开，角积分留下每个半径的偶次幂，分母在闭盒严格正。

将 $\psi(L)K(x)$ 代入 (1)。由条件独立，右侧是 (2) 的协方差。左侧求导打在 $K$ 上的部分绝对值至多
$$
       \|\psi\|_\infty \mathbb E\sum_i u_i(-\partial_i K)
             =-\|\psi\|_\infty
                        \operatorname{Cov}\left(2M_X^2,\prod_r D_{j_r}\right)
                \longrightarrow0 .                                \tag{3}
$$
最后用极限的色间独立。这里将导数绝对值放入求和仍有效果，是由于所有窗口非负且 $u_i\ge0$。

## 正输运下的矩与逼近

用有限正测度 $d\nu_j=U_j\,d\mathbb P$，$\mathbb P$ 为有限图原来的概率。对所有固定整数 $r\ge0$，
$$
       \int |L_j|^{2r}\,d\nu_j
                =\frac1{2r+1}\operatorname{Cov}(2M_X^2,L_j^{2r+1}).
$$
其余 $\int |L_a|^{2r}\,d\nu_j$ 也有界，因为 $|L_a|\le |L_a+L_j|+|L_j|$，前一项可将测度换成 $\nu_a+\nu_j$ 再用同一公式。

对整数 $n$ 取光滑不减函数 $-3\le\chi\le0$，其导数在 $[n,n+1]$ 等于一。取 $K=\mathbb E[D_a^{2k}\mid x]$，用 $\chi(L_j)K$ 测 (1)，求导打在 $K$ 上的部分非负。因此
$$
   \int_{\{n\le L_j<n+1\}}D_a^{2k}\,d\nu_j
          \le \operatorname{Cov}(2M_X^2,\chi(L_j) D_a^{2k})
          \le C\|M_X\|_4^2\|D_a\|_{4k}^{2k}.                       \tag{4}
$$
右侧与 $n$ 无关。先在每个这样的区间上用 Cauchy，然后对 $n$ 求和。因 $\int(1+|L_j|^4)d\nu_j$ 有界，各区间质量开根的和有界。由 (4)，得
$$
          \int |D_a|^k\,d\nu_j\lesssim\|D_a\|_{4k}^k .
$$
这里的外部常数不随 $k$ 变化。送格距极限后，$\|D_a\|_{4k}$ 的上极限至多 $C_\delta k$，由极限为固定高斯二次型。具体将中心化形式在有限秩逼近中写成 $\sum_b c_b(N_b^2-1)$，系数的平方和一致有界，对充分小的正负实参数，乘积的对数由该平方和的常数倍上控。收敛后仍有双向指数矩。允许的确定常数平移不影响结论。

于是 $(L,D)$ 在各 $\nu_j$ 下的像有共同弱收敛子列，任意共同聚点在 $D$ 方向有小的双向指数矩。对 $\psi$ 光滑紧支时，(3) 已说明以 $\psi(L)$ 及其导数分别加权的 (2) 两边在极限中给出 $D$ 上矩相同的有号测度，所有矩都可由更高矩取限。两边均有小指数矩，故这两份有号测度相同。可将 $D$ 的多项式换成任意有界连续函数。由此得到 (2) 在紧支测试上的极限等式，例如用乘积分离的光滑核卷积后作有限 Riemann 和，函数及 $l$ 导数同时逼近。最后用大盒截断和已经得到的任意固定阶矩处理多项式增长。任一共同聚点上结果都成立，故无需固定子列。若对 (1) 的选择不一致，可预先取违反结论的一串正解，刚才的证明同样适用。

## 两个垂直方向的导数

特别给 $Y$ 色取任意固定光滑柱函数
$$
        A(y)=\Phi\big((\textstyle\sum_i a_{ji} y_i)_j\big)
$$
且函数和一阶导数至多多项式增长。直接用 $P(l,d)=\Phi(-l/2+d)$，
$$
      \boxed{\qquad
       \operatorname{Cov}(2M_X^2,A(y))
               =-\tfrac12\mathbb E\sum_i u_i^B(x)\partial_{y_i}A(y)
                   +o(1).
              \qquad}                                              \tag{5}
$$
将 $d$ 改成 $-d$ 就得到对 $z$ 的式子。还有一份加权的精确极限。在任一给定非负窗 $a$ 上，$L=\sum_i a_i x_i,\ U=\sum_i a_i u_i^B$，对光滑 $g$ 及其原函数 $G$，$G'=g$，各自至多多项式增长，任一固定的 $D$ 窗口表都满足
$$
   \mathbb E[U g(L)\psi(D)]
        =\operatorname{Cov}(2M_X^2,G(L)\psi(D))+o(1)
$$
其中 $\psi$ 为连续的至多多项式增长函数。这里允许 $g,\psi$ 有符号。

## 磁极点的三枚斜率

取[磁极点](../arrival/polemode.md)的 $M,w_i$，其中 $w_i$ 为该页的 $H_i$，写
$$
      H(x)=\sum_i w_i x_i,\qquad
      C(x)=-\mathbb E[M_Y^2+M_Z^2\mid x].
$$
$C$ 也不减。用[多层凸截断](../arrival/rectify.md#高矩与格点应用)给 $x$ 取 $F$，使
$$
      0\le\partial_iF\le w_i,\qquad
      F(x)=2M_X^2+o_{L^2}(1),\qquad
      F(y)=2M_Y^2+o_{L^2}(1),\qquad
      F(z)=2M_Z^2+o_{L^2}(1).
$$
这里允许给 $F$ 加常数。具体每次固定 $\delta$ 和一份有限柱函数以后先用 (2)，然后令柱函数逼近误差趋零，再令 $\delta\downarrow0$。改为一串有限图时，函数与图同时按这个顺序选取。由 $H(x)=2M_X^2-M_Y^2-M_Z^2+o_{L^2}(1)$ 可知 $B=2M_X^2+o_{L^2}(1)$ 且 $C=-(M_Y^2+M_Z^2)+o_{L^2}(1)$，因为两份真实量各有只读 $x$ 的二阶逼近。

令 $S_i^X=\partial_i F(x)/w_i$，$S_i^Y,S_i^Z$ 同理，零权处任取零。令 $u^C$ 满足将 (1) 中 $B$ 换为 $C$ 后的公式，仍要求非负。由 (1)、(5) 及各磁轴的极限独立，
$$
 \boxed{\begin{aligned}
      \mathbb E\sum_i w_i u_i^B &\to 8,\qquad
           \mathbb E\sum_i w_i u_i^C \to4,\\
      \mathbb E\sum_i w_i u_i^B
                    (1-S_i^X+S_i^Y+S_i^Z)&\to0,\qquad
      \mathbb E\sum_i w_i u_i^C S_i^X\to0 .
 \end{aligned}}                                                     \tag{6}
$$
任一固定数量的 $Y,Z$ 平面转角可同时使用，或对转角求 Haar 平均，因为 $u^B,u^C$ 只用 $x$。

上式不说明 $u^C$ 下的 $S^Y,S^Z$。相反，这份输运对垂直角得分有一个必要的发散。写 $p_x(\phi)$ 为给定 $x$ 后角图相对 Haar 测度的归一密度，置
$$
          W=\sum_i u_i^C\partial_i\log p_x(\phi),
                     \qquad V=F(y)+F(z).
$$
则
$$
       \boxed{\qquad
           \liminf\ \mathbb E W^2\cdot\mathbb E\operatorname{Var}(V\mid x)
                     \ \ge 16,\qquad
             \mathbb E\operatorname{Var}(V\mid x)\longrightarrow0 .
              \qquad}                                               \tag{7}
$$
对三角 $u^C$ 在各图上 $W$ 有限二阶矩，因各分量含 $(1+x_i)(2-x_i)$ 因子，足够消去角作用求导的端点奇性。若用一般正解，只在 $\mathbb E W^2$ 有限时需要论证第一式。

事实上 $V=-2C+o_{L^2}(1)$，故后一式成立。同时 $\operatorname{Cov}(C,V)\to-8$。将 $V$ 的角平均代入 (1) 的 $C$ 版本。平均后函数在闭盒光滑，可从有限图角展开得到，因为 $y_i=(2-x_i)\cos^2\phi_i-1$，$z_i=(2-x_i)\sin^2\phi_i-1$，$F$ 对 $\phi_i\mapsto\phi_i+\pi$ 不变。直接求导得
$$
      \operatorname{Cov}(C,V)=
        -\mathbb E\sum_i w_i u_i^C(\cos^2\phi_i\, S_i^Y+
                                       \sin^2\phi_i\, S_i^Z)
                     +\mathbb E[W(V-\mathbb E[V\mid x])] .
$$
显式导数的绝对值上极限至多为四。其余项用 Cauchy 得 (7)。这份发散涉及同一组非负系数的二次型，不能仅由[两组不同系数的交叉项](../plateau/stein.md#逐点分位也有一份热相关费用)排除。

## 四分量的一块与另两根轴

在同样的牛顿平台、固定强度增边及格距极限次序中，取 $N=4$，四根实轴为 $X,Y,Z,T$。将之前的 $x,y,z,d$ 换成
$$
  x_i=2(X_i^2+Y_i^2)-1,\quad
  y_i=4Z_i^2-1,\quad z_i=4T_i^2-1,\quad d_i=2(Z_i^2-T_i^2) .
$$
现在 $y=-x+d,\ z=-x-d$。用
$$
      B(x)=\mathbb E[M_X^2+M_Y^2\mid x],\qquad
      C(x)=-\mathbb E[M_Z^2+M_T^2\mid x].
$$
给定 $x$ 后，$B$ 所在的一块改为独立圆周角图，仍有 $B,C$ 不减。式 (2) 原样成立，协方差中将 $2M_X^2$ 换成 $M_X^2+M_Y^2$。这是因为整个证明只在第二块用 $d_i=(1-x_i)\cos(2\phi_i)$ 的角矩递减性，并在第一块用 $B$ 的单调性和两块给定 $x$ 后的条件独立。故 (5) 中的 $-1/2$ 换为 $-1$。

在磁极点图列上，对 $x$ 用两轴的凸逼近 $F_2(x)$，对 $y,z$ 用一轴的凸逼近 $F_1(y),F_1(z)$。三者梯度均在 $[0,w_i]$ 内，分别逼近 $M_X^2+M_Y^2,3M_Z^2,3M_T^2$。一轴逼近仅用[凸截断的格点形式](../arrival/rectify.md#高矩与格点应用)，未假定一轴对三轴的振幅有格条件。记 $S_i^X=\partial_i F_2(x)/w_i$，另两套用 $F_1$。则 (6) 仍成立，只将八换成四。交换两块再应用一次，可知 $u^C$ 所在处第一块两根实轴的一轴恢复斜率也趋零。确实换块后振幅为 $-x$，正源为 $-C$，将 $u^C$ 原样取在对应位置仍满足新的 (1)。

式 (7) 对 $V=F_1(y)+F_1(z)$ 和第二块角图也成立。现在 $V=-3C+o_{L^2}(1)$，$\operatorname{Cov}(C,V)\to-12$，显式导数多一倍，绝对值上极限至多为八。故缺少的四仍须由条件角得分给出。

这些斜率的选择都发生在指定的正输运下。三色中各自激活一根轴，或四色中各自激活一块，尚与上述限制相容。
