# 三、四分量中负的半径导数只付一枚同点二荷

**研究推导，待复核。** [固定投影比例的双向导数 (1)](../traceaxis/slope.md#普通两点和一枚标记)已给三、四分量都取一次幂的加强，且无需有界度和有界耦合。本页保留按局部能量拆开的另一条证明。 有限零场球面图，$N=3,4$，每点度数至多 $D$，耦合非负且每点入边强度和至多 $K$，平方半径 $0<q_i\le1$。所有自旋坐标均已乘 $\sqrt{q_i}$。取 $X,X'$ 在第一块的两个实轴，$Y$ 在第二块的一个实轴，块维数为 $2,e=N-2$。写
$$
 V_q(g,h)=\langle X_g X_h\rangle_q,\quad z=X+\mathrm iX',
 \quad U_i^q(g,h)=\langle\bar z_i^2 z_g z_h\rangle_q.
$$
取 $0\le g,h\le f$，$V=V_q(f,f)$。以下常数允许依赖 $D,K$。若 $N=3$ 取 $\theta=1$，若 $N=4$ 可取任意固定 $0<\theta<1$。则
$$
 \boxed{\quad
       \big(-\partial_{q_i} V_q(g,h)\big)_+
       \le \frac{C_\theta} {q_i}
            V^{1-\theta}\left(\frac{U_i^q(f,f)}{q_i}\right)^\theta .
 \quad}                                                             \tag{1}
$$
零窗时右边取零。左边是**删小半径时二点反而增大**的部分，对任意分拆 $f=\sum f_j$，也可以先把 $g=f_j,h=f_k$ 的左边按全部有序对求和。三分量的估计无需磁场高斯性。它不预设球面二点在增边下单调。

## 振幅条件化

写 $B_x$ 为第二块的平方振幅，$A_x=q_x-B_x$，比例 $b=B_i/q_i$。沿用[两块振幅](../traceaxis/color.md#上下界与最大误差)的条件独立和 FKG 格条件。给定 $B$ 后，令
$$
 T(B)=\mathbb E[X_g X_h\mid B],\qquad
 R(B)=\mathbb E\Big[\sum_j J_{ij} s_i^{(2)}\cdot s_j^{(2)}\ \Big|\ B\Big]
$$
其中 $s^{(2)}$ 是第二块的全部实际坐标。$T$ 非负递减，$R$ 非负递增。把 $q_i$ 放大时，磁腿的显式导数非负。与第一块相邻键能的协方差也非负，先条件于振幅用平面 Ginibre，再用振幅 FKG。故
$$
        (-2q_i\partial_{q_i} V_q(g,h))_+
                        \le -\operatorname{Cov}(T,R).               \tag{2}
$$
右侧关于两窗逐项非负且双线性，以下直接取 $g=h=f$。共同转动及各向同性给
$$
   d:=-\operatorname{Cov}(T,b)=
                      \frac{e}{4N q_i} U_i^q(f,f).
                                                                    \tag{3}
$$
确实 $\operatorname{Cov}(X_f^2,X_i^2-Y_i^2)=U_i^q(f,f)/4$，对第二轴取 $X'$ 即可按两荷展开。各轴平方之和是固定的 $q_i$，故 (3) 成立。

## 单点平均后的比较

令 $\zeta=B_{\ne i}$。给定 $\zeta$ 时 $b$ 相对于 $\operatorname{Beta}(e/2,1)$ 的密度，由两块角度配分相乘给出。记条件均值 $\bar b(\zeta),\bar T(\zeta),\bar R(\zeta)$。只看含 $i$ 的边，这两个角度配分除以删去 $i$ 后各自的配分，可写为
$$
             L_\zeta(1-b),\qquad H_\zeta(b),\qquad
      H_\zeta(b)=\mathbb E_{\ne i}\exp(\sqrt b\, W),\quad |W|\le K .
$$
$W$ 是第二块中 $i$ 的独立单位方向乘 $\sqrt{q_i}$，与删点图给它的邻点场的点积。$W$ 对称。第一块类似。实区间内两函数介于一和 $e^K$。$R(b,\zeta)=2b(\log H_\zeta)'(b)$，在 $[0,1]$ 上对 $b$ 的一阶导数一致有界。因此固定 $\zeta$ 时
$$
        -\operatorname{Cov}(T,R\mid\zeta)
              \le C[-\operatorname{Cov}(T,b\mid\zeta)]             \tag{4}
$$
由一变量作差即可。

对 $\zeta'\ge\zeta$，两套 $b$ 律的对数密度比 $\ell$ 递增，两块各自给递增项，尤其有
$$
     2b\,\ell'(b)\ge R(b,\zeta')-R(b,\zeta)=:D_*(b)\ge0 .
$$
因为对外振幅增加，第二块的局部入边能量递增，第一块按 $1-b$ 的相应入边能量递减。两密度对原 Beta 律一致上下有界。取两者的几何插值并归一，沿插值参数求均值 $\bar b$ 的导数为 $\operatorname{Cov}(b,\ell(b))$。该量由独立双份之差，限制一份在 $[0,1/4]$、另一份在 $[3/4,1]$，可知
$$
       \bar b(\zeta')-\bar b(\zeta)
                      \ge c\int_{1/4}^{3/4}D_*(b)\,db .             \tag{5}
$$
比较 $\bar R$ 时，改变 $b$ 的分布这一项至多为 $C(\bar b(\zeta')-\bar b(\zeta))$，由随机序与 Lipschitz 界。余项至多 $\sup D_*$。下节证明
$$
          \sup_{[0,1]} D_* \le
                     C_\theta\Big(\int_{1/4}^{3/4}D_*(b)\,db\Big)^\theta .
                                                                    \tag{6}
$$

因而对外振幅的偏序有
$0\le\bar R(\zeta')-\bar R(\zeta)\le C_\theta(\bar b(\zeta')-\bar b(\zeta))^\theta$。
$\bar T$ 递减，故在外振幅上按 $\bar T/V$ 倾斜后的律被原律随机支配。取有序耦合，对上述不等式用 Jensen，即得
$$
     -\operatorname{Cov}(\bar T,\bar R)
          \le C_\theta V^{1-\theta}
                           [-\operatorname{Cov}(\bar T,\bar b)]^\theta.
$$
最后用全协方差公式和 (4)，其中局部与外部的 $b$ 协方差同号且 $0\le d\le V$，结合 (2)–(3) 得 (1)。

## 不让导数只在端点变大

令 $u=\sqrt b$，$F(u)=H_{\zeta'}(u^2)$，$G(u)=H_\zeta(u^2)$。则
$$
             D_*(u^2) F(u)G(u)=u[F'(u)G(u)-F(u)G'(u)]=:P(u).
$$
当 $e=1$，$W$ 由至多 $D+1$ 枚符号决定，所以 $F,G$ 各为至多 $2^{D+1}$ 个实指数之和，频率在 $[-K,K]$。$P$ 满足某个固定阶数的一元常系数齐次线性方程，首项系数一，其余系数有一致上界。可对每个频率和取两次相应的一阶因子，再补若干普通导数。对此族方程的任意解，$[0,1]$ 上的上确界至多是 $[1/2,\sqrt3/2]$ 上绝对值积分乘统一常数。否则以零处的全组初值向量范数归一，取方程及单位初值的收敛子列。解及所需导数在紧区间一致收敛，极限在非空开区间为零，违反初值范数为一。用 $P\ge0$ 及 $F,G$ 的上下界即得 (6)。

当 $e=2$，用 $|W|\le K$，$P$ 在 $[0,1]$ 上以次数 $n$ 多项式逼近的误差至多 $C_0^{n+1}/n!$。对任何次数不超过 $n$ 的多项式 $p$，
$$
       \|p\|_{[0,1]}\le C_1^{n+1}\int_{1/2}^{\sqrt3/2}|p(u)|\,du .
$$
确实将右边区间分成 $2n+2$ 个等长子段，每隔一段取一点，绝对值至多为总积分除以子段长。按这些点作 Lagrange 插值，第 $j$ 个点的分母绝对值至少为子段长的 $n$ 次方乘 $j!(n-j)!$，求和即得。令 $a$ 为 $P$ 在该段的积分。$a=0$ 由解析性即得结论；$a$ 小时取 $n$ 为 $\log(1/a)$ 乘充分小的固定正数再取整，使 $C_1^{n+1}a\lesssim a^\theta$。阶乘项更小，即得 (6)。
