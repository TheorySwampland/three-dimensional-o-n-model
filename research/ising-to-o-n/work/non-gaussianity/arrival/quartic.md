# 对角行列式的四次检验

**研究推导，待复核。** [对数二阶导数的检验](puncture.md)还有一个只看零点处前四阶的版本。它只需比较单圈的四次时间、两枚互异圈的各两次时间及两份独立图的二次时间。最后的比较尚未证明。另给出一般图上实根性的反例，以及对平方长度作指数平均以后的模平方下界。

## 有限图的前三种时间矩

取零场单位球面铁磁有限图，$N\ge3,\ \kappa=N/2$，非负表 $H$，用[真空行列式](wedge.md)定义
$$
          P(t)=\mathcal P_J(t\operatorname{diag} H),\qquad
          c=[y^4]P(\mathrm i y)P(-\mathrm i y).
$$
在原来的真空圈上令 $z_\gamma=H\cdot T^\gamma/2$，写
$$
          A=\sum_\gamma z_\gamma^2,\qquad
          B=\sum_\gamma z_\gamma^4,\qquad
          A^2-B=\sum_{\gamma\ne\eta}z_\gamma^2 z_\eta^2 ,
$$
最后一和按有序对计。有
$$
 \boxed{\qquad
          \frac{12\kappa^4}{\kappa+1}c
              =3(\kappa+1)\big[(\mathbb E A)^2+\mathbb E(A^2-B)\big]
                      -(\kappa^2+3\kappa+3)\mathbb E B .
       \qquad}                                                     \tag{1}
$$

由[真空的正表示](hole.md#真空的另一份分解)，令 $T_0=\sum H_i/N$，
$$
    e^{-tT_0}P(t)=\mathbb E\prod_\gamma w(t z_\gamma),
      \qquad
    w(x)=\frac{\kappa+1}\kappa e^{-x/\kappa}
                        -\frac1\kappa e^{-(1+1/\kappa)x}.
$$
固定图上 $\sum z_\gamma$ 是有限常数，故各次 Taylor 系数可在期望内读。又
$$
    w(0)=1,\quad w'(0)=0,\quad
    w''(0)=-\frac{\kappa+1}{\kappa^2},\qquad
    w^{(4)}(0)=-\frac{(\kappa+1)(\kappa^2+3\kappa+3)}{\kappa^4}.
$$
在两份图的乘积中，外面的指数相消。二次乘二次给 $(\mathbb E A)^2$，一份图中两枚圈各取二次给 $\mathbb E(A^2-B)$，一枚圈取四次给 $\mathbb E B$，合并即为 (1)。

采用[删圈极点律 (6)](law.md#未删以前的圈)的全部假设，特别是三维最近邻、周期磁化率端点、W、可积二荷牛顿纪录、增边图 $J'$ 及该页 $H$，则按同一极限次序，
$$
       \mathbb E A\to\kappa,\qquad
       \mathbb E(A^2-B)\to\kappa^2,\qquad
       \mathbb E B\to6\kappa.
$$
确实极限是强度 $\kappa e^{-z}dz/z$ 的 Poisson 表，互异点的二阶阶乘矩测度为强度的两份乘积。$B$ 可先将 $\sum z_\gamma^2\delta_{z_\gamma}$ 用有界连续的 $z^2\wedge M$ 测试，再由 $B\le A^2$、$\max z_\gamma^2\le A$ 及 $A$ 的一致高阶矩放开 $M$。于是
$$
            \boxed{\qquad c\to
                  -\frac{(\kappa+1)(2\kappa+3)}{2\kappa^3}<0 .
                  \qquad}                                         \tag{2}
$$
所以 (1) 右侧的渐近非负性足以排除这一分支。一个较强的充分条件是 $P$ 全部零点都在以负实轴为中心、半角 $\pi/4$ 的闭扇形内。确实，写 $P(t)=\prod_j(1+w_j t)$，则 $P(\mathrm i y)P(-\mathrm i y)=\prod_j(1+w_j^2 y^2)$。实根的因子系数皆非负，一对共轭非实根的合并因子为 $1+2\operatorname{Re}(w_j^2)y^2+|w_j|^4 y^4$，系数也皆非负。

## 等边三角形的非实根

比扇形更强的实根性对一般图失败，即使三个点的对角权都为一。取各条边强均为 $J>0$ 的三角形，写
$$
   T_i=s_i s_i^{\mathsf T}-I/N,\qquad
   k=\frac N{N-1}\mathbb E\operatorname{tr}(T_1T_2),\qquad
   p=\frac{N^2}{(N-1)(N-2)}
                            \mathbb E\operatorname{tr}(T_1T_2T_3).
$$
由[外幂矩 (1)](wedge.md#全阶的恒等式)取 $x=t/N$，得
$$
        P(t)=(1+x)^3-3k x^2(1+x)+2p x^3 .
$$
具体地，三个一次主子式都为一。一个二次主子式均值为 $1-\mathbb E(s_1\cdot s_2)^2$，三次主子式均值为
$1-3\mathbb E(s_1\cdot s_2)^2+
  2\mathbb E[(s_1\cdot s_2)(s_2\cdot s_3)(s_3\cdot s_1)]$。展开 $T_i$ 即得上式。

当 $J\downarrow0$，
$$
        k=\frac{J^2}{N(N+2)}+O(J^3),\qquad
        p=\frac{(N+4)J^3}{N^2(N+2)^2}+O(J^4).
$$
第一式由单球坐标的二、四阶矩 $1/N,\,3/[N(N+2)]$ 展开。第二式可用前三个实轴 $X,Y,Z$ 的读数
$$
     p=N(N+2)(N+4)\mathbb E[X_1Y_1 Y_2 Z_2 Z_3 X_3] .
$$
确实对三个实对称无迹矩阵 $A_i$，$\mathbb E\prod_i\operatorname{tr}(A_iT_i)$ 必为 $\operatorname{tr}(A_1 A_2 A_3)$ 的常数倍。按边展开并用球面各阶矩的配对公式，连接同一 $A_i$ 的两腿会给迹零，只余三处两两相接的配对。因而 $\mathbb E\operatorname{tr}(T_1T_2T_3)$ 与上述六点矩的比例可直接在三个自旋恒等于同一均匀球面向量时计算。这时前者是 $(N-1)(N-2)/N^2$，后者为 $1/[N(N+2)(N+4)]$。在六点矩中最低次必须每点有两条边腿，所以三条边各取一次，轴标号唯一，每点给一次 $1/[N(N+2)]$，即得所写的 $p$。

于是 $p/k^{3/2}\to(N+4)/\sqrt{N(N+2)}>1$。零点方程改写为 $r^3-3kr+2p=0$，其中 $r=1+1/x$。弱正耦合时两处驻点的值都为正，所以有一对非实根。这不排除上面的扇形条件。

## 对平方长度作指数平均

另可对每个实 $y$ 给出模平方平均下界。记 $F_N(q)$ 为[径向配分](wedge.md#全阶的恒等式)，$L_m=\operatorname{diag}m-J$。$P_q(t)$ 由
$$
         \mathscr L(F_N P_q(t))(m)
             =\det(L_m+t\operatorname{diag}H)\det L_m^{-\kappa-1}
$$
定义，故 $P_{\mathbf1}=P$。与[负势的径向积分](../cascade/fourier.md)相似，任取实表 $m$ 使 $L_m\succ0$，有
$$
       \int e^{-m\cdot q} F_N(q)^2 |P_q(\mathrm i y)|^2\,dq
             \ \ge\ \int e^{-m\cdot q} F_N(q)^2\,dq .
                                                                     \tag{3}
$$
在 $B(\xi)=|\det L_{m+\mathrm i\xi}|^{-2\kappa}$ 的概率归一下，Plancherel 将两边比化为
$$
     \mathbb E_B\left[\left(\frac{B(\xi)}
                                 {B(\xi+yH)}\right)^{1/\kappa}\right].
$$
因为 $B(\xi+yH)/B(\xi)$ 在此概率下均值为一，用 $u\mapsto u^{-1/\kappa}$ 的凸性即得 (3)。收敛性可由 $L_m\succ0$ 检查，$\exp(-m\cdot q/2)F_N(q)$ 有指数衰减，$P_q(\mathrm i y)$ 至多多项式增长。后者由变换中的逐坐标尺度变换可视为耦合 $J_{ij}\sqrt{q_iq_j}$、对角权 $q_i H_i$ 的单位球面多项式，所以用[系数式 (2)](hole.md#剩余半径)逐点上控为 $\prod_i(1+|y|q_i H_i/N)$。

(3) 只给平均后的整份模平方。它没有固定到 $q=\mathbf1$，也未给 (1) 所需的单个四次系数符号。
