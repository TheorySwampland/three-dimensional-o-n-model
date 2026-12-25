# 两张独立荷源表的逐根温度比较

研究推导，待复核。有限简单图，度数至多 $D$，$N\ge2$，铁磁标量键在固定正紧区间。令 $G_{ij}=\langle X_i X_j\rangle_0$，$\zeta_i=X_i+\mathrm iY_i$，把 $p_i\zeta_i+q_i\bar\zeta_i$ 加入指数，配分记为 $Z(p,q)$。$p,q$ 先取两张严格正的实表，不要求可比。以 $z$ 同时放大这两张表。以下把 $\partial_{p_i}\log Z$ 在 $(zp,zq)$ 取值记作 $m_i^+(z)$，对 $q_i$ 的偏导记作 $m_i^-(z)$。偏导先于代入，故不含额外的 $z$。

## 结论

$P(z)=Z(zp,zq)$ 的根全在虚轴，成对记为 $\pm\mathrm i\rho$，$\rho>0$。对不同正频率求和，每一处根的重数已计入留数。写
$$
      w^\pm_{i,\rho}=\operatorname{Res}_{z=-\mathrm i\rho}m_i^\pm(z)\ge0,
      \qquad
      H^\pm_r(p,q)=\sum_{i,\rho}\frac{w^\pm_{i,\rho}}{\rho^{2+r}} .
$$
令 $K_{ij}=\kappa^{d(i,j)}$，不同分支间取零，$0<\kappa<1/(2D+2)$ 固定。点乘在下文用 $\cdot$ 或矩阵乘法表示。则
$$
 \boxed{\quad
    \sum_e |\partial_{J_e}(p^{\mathsf T}G q)|
       \le C\left[\sqrt{H_1^+(p,q)H_1^-(p,q)}
                     +(Kp)^{\mathsf T}G q+(Kq)^{\mathsf T}G p\right] .
       \quad}                                                       \tag{1}
$$
常数与表的取值、图的大小无关。两表独立使[不等大小集合的估计](operator.md)比单表极化多一个小幂次，从而控制任意非均匀改键的二范数。

更细地，令 $Q_e(z)=\partial_{J_e}\log P(z)$。每个 $Q_e$ 的极点至多简单，且对每个 $\lambda>0$ 有
$$
  \sum_e |\operatorname{Res}_{-\mathrm i\rho} Q_e|
       \le C\sum_i\left[(\lambda^{-1}+\rho(Kp)_i)w^+_{i,\rho}
                         +(\lambda+\rho(Kq)_i)w^-_{i,\rho}\right].
                                                                    \tag{2}
$$
两种荷分别付出本身的虚场大小，权只需向邻点作指数平滑。若两表在远处各有大值，用统一的最大值代替平滑表，会在 (1) 中多收取一张大表的总和。

## 极点及次数

由[两荷稳定性](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，$P$ 为偶整函数，$P(0)>0$，全部根纯虚。各 $m_i^\pm$ 在右半平面实部非负，这是把[正实部证明](analytic.md#边界上的正实部)用于各单点同号导数。于是其在虚轴只有简单极点或可去奇点，留数非负。各 $m_i^\pm$ 是奇函数，由
$$
                P'/P=\sum_i(p_i m_i^++q_i m_i^-)
$$
得每一处的加权留数和等于根的重数。

固定实表 $|a_e|\le1$，把 $J$ 沿 $a$ 改动，参数为 $s$。给定一枚 $m$ 重根 $-\mathrm i\rho$，置
$$
       u=\lambda^{-1}\mathbf1+\rho Kp,\qquad
       v=\lambda\mathbf1+\rho Kq .
$$
在下式中把键表换为 $J+s a$，
$$
       F(t,\delta,s)=Z\big(-\mathrm i(\rho+t)p-\mathrm i\delta u,
                            -\mathrm i(\rho+t)q-\mathrm i\delta v\big).
$$
取一小圆只围住 $t=0$ 这枚根。邻近参数时，圆内诸根对应的首一多项式系数全纯。实 $\delta,s$ 时这些根全实，由开半平面无零和反射即得。因此根的平方和为非负实解析函数，在原点为零，从而为 $O((|\delta|+|s|)^2)$。对实参数每根为 $O(|\delta|+|s|)$。所以多项式中 $t^{m-j}$ 的系数在原点至少消失到 $j$ 阶，由 Taylor 展开这也适用于复参数。特别地对 $s$ 求导后除回 $F$，在 $t=0$ 至多有简单极点。

整个多项式的最低次齐次部分写为
$$
       P_m(t,\delta,s)
          =t^m+(A\delta+B s)t^{m-1}+\cdots ,
       \quad
       A=\sum_i(u_iw^+_{i,\rho}+v_iw^-_{i,\rho}) .
$$
$A,B$ 实。$A$ 的公式由对 $\delta$ 微分并取留数得到。$-\mathrm i B$ 同样是 $\sum a_e Q_e$ 在 $-\mathrm i\rho$ 的留数。

## 右边界的逐点平衡

取 $\Im t>0$，$t$ 固定。对一切充分小的 $\epsilon>0$ 和两个符号，将证明
$$
         F(\epsilon t,\mathrm i C_0\epsilon,\pm\mathrm i\epsilon)\ne0 ,
                                                                    \tag{3}
$$
其中 $C_0$ 只依赖度数、$\kappa$、键的紧区间和 $N$。使用[只改标量键的矩形](analytic.md#从三条实边到正场复耦合)。置 $h=C_0\epsilon$，矩形取
$$
             h/4\le\Re w\le B_0,\qquad |\Im w|\le1/2 .
$$
暂令两张荷源为
$$
      P_i(w)=w u_i-\mathrm i(\rho+\epsilon t)p_i,\qquad
      Q_i(w)=w v_i-\mathrm i(\rho+\epsilon t)q_i .
$$
下文带顶点下标的 $P_i,Q_i$ 只在本节表示外场。实部均严格为正。两表满足
$$
          u_i v_i\ge1,\qquad
          \rho p_i\le u_i,\quad \rho q_i\le v_i,\qquad
          \kappa\le u_i/u_j,\ v_i/v_j\le \kappa^{-1}
                    \quad(i\sim j),
$$
最后两个商各自在所写区间内。取 $\epsilon |t|\le\rho$。在右边界上，$P_i/u_i,Q_i/v_i$ 都位于以 $B_0$ 为中心、半径三的圆盘中。

逐点把 $\zeta_i$ 乘以 $d_i=\sqrt{Q_i/P_i}$，$\bar\zeta_i$ 乘以 $d_i^{-1}$，平方根分支取与正轴相容的延拓。此替换不改变球面积分。将指数展开为绝对收敛级数后，每个非零单项在各点正负荷数相同，因而所有因子恰好抵消。替换后的纵场为
$$
                2\sqrt{P_i Q_i}\,X_i,\qquad
                \Re(2\sqrt{P_i Q_i})\ge c B_0 .
$$
标量键的平面部分变为
$$
          \tfrac12(J_e+s a_e)
                    (d_i d_j^{-1}\zeta_i\bar\zeta_j
                       +d_i^{-1}d_j\bar\zeta_i\zeta_j).
$$
即使单点的 $d_i$ 很大或很小，邻点之比及倒数仍有统一上界。因此当 $|s|\le1$ 时，全部复双线性作用有统一上界。取 $B_0$ 为足够大的固定数，由[大纵场下的积分和连通边集估计](analytic.md#大正场的局部估计)得到右边界无零。该估计只用纵场实部有统一下界，每点可以不同。

最后用矩形上的
$$
      f(w)=\mathrm i\frac{\sinh(\pi(w-h/4))}
                              {\sinh(\pi(B_0-h/4))},\qquad
                          f(h)=\mathrm i\eta,\qquad \eta\ge c_{B_0}h .
$$
令 $s=\pm\epsilon f(w)/\eta$。取 $C_0$ 充分大使 $|s|\le1$，且在左、上、下三条边上所有键保持实铁磁。沿零到一同伦缩放这个 $s$，边界始终无零，故内部无零。取 $w=h$ 即得 (3)。

将 (3) 中的 $F$ 除以 $\epsilon^m$，极限是非零常数乘 $P_m(t,\mathrm i C_0,\pm\mathrm i)$，在上半平面局部一致。由 Hurwitz，这两个首一多项式的根全在闭下半平面。取根和的虚部得到
$$
                    C_0 A\pm B\ge0 .
$$
对各 $a_e$ 选符号，证得 (2)。这一论证直接包括重根，不用先将根分开。

## 用二阶系数合并所有频率

本节的增长控制允许常数依赖于整张有限图和两张严格正的表。对任一 $z$ 用上节的荷替换，此次 $d_i=\sqrt{q_i/p_i}$ 固定不动。得到各点纵场 $2z\sqrt{p_iq_i}$ 和一组固定的复双线性键。故在 $|\Re z|\ge B_1$，对足够大的 $B_1$，$m_i^\pm,Q_e$ 均有界，后者也可以在复键小圆盘上用[大场估计](analytic.md#大正场的局部估计)的同一边集展开，给一条键插入有界函数即可。

对任意固定 $B_2\ge B_1$，在 $|\Re z|\le B_2$，配分和所需导数的模至多为
$$
                C_{B_2}(1+|\Im z|)^{-(N-1)V/2},
$$
$V$ 为点数。这是沿该文的单点轮廓作变形得到的。每点扣除有界项后按 $\exp[-c|\Im z| x(2-x)]$ 积分，允许两端都作贡献。$\Re z=B_1$ 时配分的模还有同阶下界，由大场的单点下界及逐点删除时的因子至少为 $1/2$ 得到。因而
$$
           P(z+\mathrm i y)/P(B_1+\mathrm i y),\qquad y\in\mathbb R,
$$
在每一紧集上一致有界，且每个极限在 $B_1$ 处为一。由正规族及 Hurwitz，每个长度一的频率区间内的根数有一致上界，且在带内离开固定根邻域后，各 $m_i^\pm,Q_e$ 均有界。否则平移取极限，非零极限的根数或根的位置即产生矛盾。于是可选半径趋于无穷的一列圆周，使各商在整条圆周上一致有界。

在这些圆周上分别积分 $m_i^\pm(z)/z^2$ 和 $Q_e(z)/z^3$。由奇偶性，从 $z=0$ 和两侧极点的留数得到
$$
 \begin{aligned}
       \sum_{\rho>0}w^+_{i,\rho}/\rho^2&=(Gq)_i,&
       \sum_{\rho>0}w^-_{i,\rho}/\rho^2&=(Gp)_i,\\
       |\partial_{J_e}(p^{\mathsf T}G q)|
          &\le\sum_{\rho>0}\rho^{-3}
                     |\operatorname{Res}_{-\mathrm i\rho}Q_e| .
 \end{aligned}                                                       \tag{4}
$$
这里 $[z^2]\log P=2p^{\mathsf T}Gq$，因为 $\langle\zeta_i\bar\zeta_j\rangle_0=2G_{ij}$。第二行的绝对收敛也由 (2) 和第一行保证。将 (2) 代入，再对 $\lambda$ 取最小，得到 (1)。
