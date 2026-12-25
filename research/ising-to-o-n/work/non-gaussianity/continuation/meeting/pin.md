# 普通桥单访与两根独立腿之间的定量差值

**研究推导，待复核。** 有限图，零场，单位球面铁磁 $O(N)$，固定 $N\ge2$。点积核 $G_{ij}=\langle s_i\cdot s_j\rangle$，$z_i=s_i^1+\mathrm i s_i^2$，$\kappa=N/2$。记 $G(f,g)=f^{\mathsf T}Gg$。普通桥用[球面配对步列](../../../continuity/noisy-path.md#一条带削弱参数的路)，按 $f_a g_b G_{ab}$ 混合端点，除以 $G(f,g)>0$ 取概率。窗均非负。写
$$
 h_x^{fg}=\Pr_{fg}(x\in\gamma),\qquad
 p_x^{fg}=\frac{(Gf)_x(Gg)_x}{G(f,g)} .
$$
[单点钉扎](../../reconnect/pin.md#不读根点的配对)给出
$$
      G(f,g) h_x^{fg}=\mathbb E[z_f z_g\mid s_x=e_1],
                   \qquad 0\le h_x^{fg}\le p_x^{fg}\le1 .           \tag{1}
$$
以下给出两个不同的局部结论，前一个量化缺额，后一个允许在缺额很小时保持连通。

## 单点外的同窗

设 $x$ 有 $d\ge1$ 个正耦合邻点，$D=\tfrac12\sum_jJ_{xj}$。只要 $f_x=0$，就有
$$
 \boxed{\qquad
       h_x^{ff}\le
       \left(1-\frac{\exp[-2\min(2D,D^2)]}{(\kappa+1)d}\right)p_x^{ff}.
       \qquad}                                                       \tag{2}
$$
这里也允许 $f$ 是单点。用 $d,D$ 的上界即可统一所有体积和温度有界的局部环境。任意图上不同两端不成立，在割点可取等 $h=p$。

删去 $x$ 后的零场平均用下标 $0$。令 $q_j=J_{xj}/2$，设
$$
  P(s,t)=\left\langle e^{s z_f+t z_q+\bar z_q}\right\rangle_0,\quad
  A(t)=\partial_s\log P(0,t),\qquad
  B(t)=-\partial_s^2\log P(0,t).
$$
由[两类荷源稳定逼近](../../../continuity/cone-source.md#两个独立荷源及定向作用)及[固定反号源的特化](../../reconnect/pin.md#钉点后的同号源)，$P$ 是非负系数实稳定多项式的紧一致极限。需要
$$
 A(1)\le A(0),\qquad
 P(0,1)^2 B(1)\ge P(0,0)^2 B(0).                                    \tag{3}
$$
第一式是同号源交叉对数导数非正。第二式先对逼近多项式证明，仍写 $P$。固定 $0<\epsilon\le t\le1$，关于 $s$ 的次数 $m$ 不变，写
$P(s,t)=P(0,t)\prod_{j=1}^m(1+\lambda_j(t)s)$，斜率降序且全正。常数多项式情形平凡。各 $\lambda_j(t)$ 非增。确实，负根 $s(t)$ 在单根处若导数为正，给 $t$ 加小正虚部时 $s(t)$ 也进入上半平面，违反稳定性。可先取实不可约因子，对依赖 $s$ 的因子只需越过有限个例外值，合回重数后用有序根的连续性。于是
$$
   1\ge\frac{\lambda_j(1)}{\lambda_j(\epsilon)}
   \ge\prod_l\frac{\lambda_l(1)}{\lambda_l(\epsilon)}
   =\frac{[s^m]P(s,1)}{[s^m]P(s,\epsilon)}
                 \frac{P(0,\epsilon)}{P(0,1)}
   \ge\frac{P(0,\epsilon)}{P(0,1)} .
$$
平方求和得 (3)，因为 $B(t)=\sum_j\lambda_j(t)^2$。先令 $\epsilon$ 趋零，再传给极限，原整函数在所用非负点均严格正。

设 $u_j=\langle z_f\bar z_j\rangle_0$。由总荷平衡，
$$
 A(0)=\sum_j q_j u_j,\qquad
 B(0)=\sum_{j,l}q_jq_l
       \left(u_j u_l-\tfrac12\langle z_f^2\bar z_j\bar z_l\rangle_0\right).
$$
括号逐项非负，由固定 $z_f$ 源，对两枚反号标签用同号负相关。$j=l$ 时由[删图上的钉点公式 (2)](../../reconnect/pin.md#钉点后的同号源)，
$\langle z_f^2\bar z_j^2\rangle_0/2\le\kappa u_j^2/(\kappa+1)$。故
$$
             B(0)\ge \frac{\sum_j q_j^2 u_j^2}{\kappa+1}
                         \ge \frac{A(0)^2}{(\kappa+1)d} .
$$
$t=1$ 恰为钉住 $s_x=e_1$ 的律，此时 $A(1)=(Gf)_x$，$B(1)=A(1)^2-G(f,f)h_x^{ff}$。由 (3) 即得以 $P(0,1)^{-2}$ 替换指数因子的 (2)。这里 $P(0,0)=1$，显然 $\log P(0,1)\le2D$，又由对数凹性，$\log P(0,1)\le\partial_t\log P(0,0)=\langle z_q\bar z_q\rangle_0\le D^2$。

## 在一个点旁留出空位

在三维足够大的最近邻周期格，耦合在正紧区间内，若 $f_x=g_x=0$，则对每个 $y\ne x$，
$$
        \Pr_{fg}\{y\in\gamma,\ x\notin\gamma\}
                  \ge c\,\Pr_{fg}(y\in\gamma).                     \tag{4}
$$
常数只依赖分量数及耦合区间。更一般地，可以同时禁入一段长度有固定上界的坐标格线，允许常数依赖该上界，端点和 $y$ 均在禁入集外。

只需取定外端 $a,b$。以原配分作分母，由 (1) 或球面矩积分，
$$
    G_{ab}\Pr_{ab}(y\in\gamma)
        =N(N+2)\langle s_a^1s_b^2s_y^1s_y^2\rangle .               \tag{5}
$$
确实给定 $s_y=n$ 后两端条件张量形如 $K I+Lnn^{\mathsf T}$，$L$ 为 (1) 右侧。取 $12$ 元乘 $n^1 n^2$ 积分即可。即使外端在 $y$ 也成立。对 (5) 的未归一分子只保留禁入集所有关联边重数为零的项，就是删去这些边后的未归一分子。在该图再用 (5)，这批质量属于原图硬访问 $y$ 且避开禁入集的样本。这里两次比较都乘回各自配分。

为给保留部分下界，按各条边各个实色展开。每点加上外腿之后每色次数必须偶，所有项非负。先给定分量绝对值 $r_i^k$ 和各边各色重数的奇偶，给定可行奇偶后，重数独立服从参数 $J_{ij}r_i^k r_j^k$ 的对应奇偶条件 Poisson 律。因为符号积分恰好只检验上述奇偶。参数有上界，包括趋于零时的条件极限，所以在禁入集及下述绕路的所有端点旁，把有限条边的全部重数限制到一个固定上界，仍保留固定正比例。

现在回到已积掉绝对值的系数。在所保留的项中，把所有接触禁入集的边删去。每色在外边界留下偶数个奇偶需要修复的点，因禁入集内没有外腿。任意两两配对，以禁入集外的有界长度路相接，沿途对此色加一。单点时可在边长三的格盒去心后绕行，格线段时在外扩一格的长方盒去掉格线段后绕行，两者均连通。原先限制的边包括所有可能绕路顶点的关联边。于是改写前后所有改变的球面偶矩、边强幂和阶乘因子的比值在正紧区间，改写前像数也有一致上界。对全部项求和便得 (4)。
