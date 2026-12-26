# 齐次正场中撤去一盒与极小根的对数权

研究推导，待复核。三维最近邻铁磁单位球面，任意固定 $N\ge2$。采用[同场的计数谱](coin.md)记号。$P(h)$ 是齐次体增压，$\sigma$ 是其每单位体积正虚根模长的测度，$J(h),J_D(h)$ 为分别用横向二点 $T_h$ 与纵横之差 $D_h$ 形成的一次矩。以下 $0<h\le c$，$c$ 为充分小的绝对常数。

## 结论

有绝对常数 $C$ 使
$$
 \boxed{\qquad
    \int_{(0,h]}\log(1+h^2/r^2)\,d\sigma(r)
               \le C J(h)\sqrt{J_D(h)}\le C' J(h)^{3/2}.
       \qquad}                                                       \tag{1}
$$
这里用同一 $h$ 的一次矩控制极小根的全部对数权。对 $A=[1,L]^3$、$L^2 J_D(h)\le c$，记 $\mu_h$ 为齐次正场态，则有
$$
      0\le -\log\mu_h e^{-h X_A}-|A| P(h)
                                  \le C L^2 J(h).                  \tag{2}
$$
(2) 是从齐次实场撤掉一盒的代价。与[从无场开始加一盒](box.md)启动的窗不同，此处无需对较小的场积分，需限制盒边长。

## 两步撤场的精确矩阵

先取有限周期盒，任取点集 $A$。令 $p=q=h\mathbf1/2$，以 $p_A,q_A$ 表示各自限在 $A$ 的表。若第一类在 $A$ 的计数参数都不超过 $b<1$，则
$$
 \boxed{\qquad
  0\le\log\frac{Z(p-p_A,q)}{Z(p-p_A,q-q_A)}
                   \le\frac{h^2}{2(1-b)^2}
                            \sum_{i\in A,j\notin A} T_{h,n}(i,j).
       \qquad}                                                       \tag{3}
$$
这只计先撤第一类后再撤第二类的成本。第二步之前，$A$ 中的第二类腿已不能在 $A$ 内找到异号腿。

取保持两种源对称的[稳定逼近多项式](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，记一类在 $A$ 中的最高总次为 $d$。可在一切点用相同单点逼近。把第二表反演后，在 $A$ 中给两类变量独立增量 $x,y$，有
$$
  (1+y)^d
    \frac{Z(p+x p_A,\ q-q_A+q_A/(1+y))}{Z(p,q)}
                             =\det(I+xU+yR),
       \qquad U,R\succeq0,\quad E=I-U-R\succeq0 .
                                                                    \tag{4}
$$
此式中 $Z$ 临时表示逼近多项式。左侧是实稳定多项式，因[反演后两类同在上半平面](../pressure/phase.md#两类荷源)。固定在一的外部变量可从上半平面逼近。反演只用 $d$ 次允许先合并同表中的变量再取倒数。按 $1+x,1+y$ 展开系数非负。由[二方向的行列式表示](../response/thinning.md#单表比较)得到对称矩阵，沿每个非负射线定号。具体可先把此多项式按总次数齐次化，在齐次变量为一且两表变量均为一的点合同归一，于是三个系数矩阵均半正定且和为 $I$。即使两表变量均为零时常数项消失，这一归一化仍可用。

令 $y=0$，$U$ 的非零谱即第一类的参数。又令 $x=0$，由交换两表，$R$ 的 $d$ 个参数为 $1-\lambda_j(U)$，其中 $\lambda_j(U)$ 补零到 $d$ 项。若矩阵阶数多于 $d$，其余为零。这是把计数 $n_A$ 换成 $d-n_A$。有限逼近中 $U$ 的参数严格小于一。将 $x=-1$ 代入，并除以 $y=0$ 的值，$R$ 换成
$$
                     R'=(I-U)^{-1/2}R(I-U)^{-1/2}.
$$
因 $R'$ 与 $R^{1/2}(I-U)^{-1}R^{1/2}$ 等谱，逐个非零本征值只会增大，且由 $E\succeq0$ 知仍不超过一。故撤去第一类后，第二类在 $A$ 中的计数参数均不超过先前的最大值。

设 $\|U\|\le b<1$。未撤第一类时第二类在 $A$ 中的总均数为 $\operatorname{Tr}U$，撤去后为
$$
 \begin{aligned}
   m' &=\operatorname{Tr}U-\operatorname{Tr}(R'-R)
             =\operatorname{Tr}[(I-U)^{-1}U E]
             \le (1-b)^{-1}\operatorname{Tr}(U E).
 \end{aligned}
$$
第二次撤去的对数代价至多 $m'/(1-b)$，逐项用 $-\log(1-\lambda)\le\lambda/(1-b)$。而在固定周期上送逼近极限，
$$
 \begin{aligned}
  \operatorname{Tr}(U E)
       &=\operatorname{Tr}U-\operatorname{Tr}U^2-\operatorname{Tr}(U R)\\
       &\longrightarrow
           \tfrac12 h M_n |A|-\tfrac{h^2}4
             \sum_{i,j\in A}\big[(T_{h,n}-H_{h,n})+
                                         (T_{h,n}+H_{h,n})\big](i,j)\\
       &=\tfrac{h^2}2 \sum_{i\in A,j\notin A}T_{h,n}(i,j).
 \end{aligned}
$$
前两项为[同号的一、二阶导](coin.md#分割一类腿)，第三项由 (4) 的 $x,y$ 对数混合导数得到，最后用 Ward 行和。逼近中可将 $b$ 略增后再取极限，因为参数离零的部分按根收敛。得 (3)。

## 两种根权的比较

在二次幂周期 $n$ 上，若 $L$ 是二次幂、$L\le n$ 且 $L^2 J_{D,n}(h)$ 足够小，则[整数谱数的分割](coin.md#二进切面与整数计数)给 $\|U\|\le 1/4$ 的极限形式。一般 $L$ 扩到下一二次幂也可用，因同一类的参数在扩大集合时不减，见[两块矩阵](coin.md#分割一类腿)。取 $A$ 为边长 $L$ 的立方盒。第二次撤去的对数代价由 (3) 至多为 $C L^2 J_n(h)$，按位移数跨面起点即可，周期情形也适用。

记第一次撤去的代价为 $H(A)$。对不交 $A,B$ 有 $H(A\cup B)\ge H(A)+H(B)$，因为[同号对数二阶导非正](../neutrality/slab.md#任意两张正荷源表)。若 $L$ 整除 $n$，则平移铺满得 $H(A)\le |A|P_n(h)$。一般 $L$ 可取 $\lfloor n/L\rfloor^3$ 个不交平移，固定 $L$ 送 $n\to\infty$ 后仍有此上界。另一方面从实场取模不变的[实场棋盘](../neutrality/divide.md#盒内变更强度)给
$$
    H(A)+\log\frac{Z(p-p_A,q)}{Z(p-p_A,q-q_A)}
       =-\log\mu_{h,n} e^{-h X_A}\ge |A|P_n(h).
$$
确实在零场对剩余实场逐点铺满，有场点只占 $(n^3-|A|)/n^3$。这证明 (2)，并且第一次代价与 $|A|P(h)$ 的极限差的绝对值至多 $C L^2J(h)$。

现在只取二次幂 $L$，选 $C^2$ 凸函数 $f$ 在 $[0,1/4]$ 上等于 $-\log(1-x)$，在 $[1/2,1]$ 上有界，且
$$
            -\log(1-x)-f(x)\ge c_1[-\log(1-x)]
                                             \qquad(1/2\le x<1).
$$
例如从 $1/4$ 后在一小区间内将原二阶导数光滑减至零，再作仿射延拓。可使 $0\le f(x)\le-\log(1-x)$ 处处成立。对一类参数的迹和记 $S_f(A)$，在有 Poisson 项时加 $a_A f'(0)$。第一次撤场的代价正好为 $S_f(A)$，因为所有参数至多 $1/4$。而在全图，由[凸迹比较](coin.md#分割一类腿)得 $S_f(\Lambda)\ge(n/L)^3 S_f(A)$。此比较先在有限逼近中用，极限的线性项按一次导数取极限，减去该项后的函数在零处为二阶小量。故
$$
  \begin{aligned}
     \frac1{n^3}\sum_{r_{j,n}\le h}\log(1+h^2/r_{j,n}^2)
        &\le C\left[P_n(h)-\frac1{n^3}S_f(\Lambda)\right]\\
        &\le C\left[P_n(h)-\frac{H(A)}{|A|}\right]
                                     \le C J_n(h)/L.
  \end{aligned}
$$
送 $n\to\infty$ 时可直接对全体根的连续非负差 $-\log(1-x)-f(x)$ 用下半连续性，然后在极限测度上取 $r\le h$，无须排除端点原子。若 $J_D(h)$ 充分小但非零，取 $L$ 为 $1/\sqrt{J_D(h)}$ 小固定倍数附近的二次幂。若为零可取任意固定 $L$。若 $J_D(h)$ 不小，用 $J\ge J_D/2$ 和 $P(h)\le h$ 即可。得到 (1)。
