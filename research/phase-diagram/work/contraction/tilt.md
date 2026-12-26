# 任意实场的随机分区与相反场之间的桥

研究推导，待复核。采用[零场随机分区](partition.md)的有限铁磁球面图，整数 $N\ge2$，图参数 $Q=(q,J)$，$X,Y$ 两根正交内轴。对实表 $a$ 记
$$
     R_Q(a)=\langle e^{X_a}\rangle_{Q,0},\qquad
           m_Q(i,a)=\langle X_i\rangle_{Q,a}.
$$
给任意非负表 $g,h$，允许相交，置 $f=g-h$ 与 $a=g+h$。用
$$
              p=\frac{R_0(f)}{R_0(a)}\in(0,1]
$$
衡量两种取向的差。

## 整个配分比

存在随机图 $Q_*\le Q_0$ 和分区 $D,D^c$，两侧间无有效边，$m_*(i,f)$ 在 $D$ 上非负，在 $D^c$ 上非正。保留[同时支配 (1) 和振幅提升 (5)](partition.md)，另有
$$
    \boxed{\qquad
      R_0(f)\le\mathbb E R_*(f)
       \le\mathbb E R_*(a_D)
       \le\mathbb E R_*(a)\le R_0(a),
           \qquad a_D=\mathbf1_D g+\mathbf1_{D^c}h .
      \qquad}                                                      \tag{1}
$$
此处取到的随机分区随场而变。下标星只指末图，不指磁化阈值。

按原图加场 $a$ 的普通无色配对，读出全体场腿间的桥，保留实际时间，场腿按来源标成 $g$ 或 $h$。记归一的联合律为 $\nu_0$。先按上面的终态律取图及分区，再在该图上按场 $a_D$ 取同样桥表，图和分区另乘权 $R_*(a_D)/R_0(a)$，将图和分区积掉，记所得次概率为 $\nu_*$。则
$$
  \boxed{\qquad
      \nu_*\le\nu_0,\qquad \nu_*(1)\ge p,\qquad
      \nu_0\{\text{有异类桥或两类桥有公共顶点}\}\le 1-p .
     \qquad}                                                       \tag{2}
$$
异类桥指两端场腿来源不同。公共顶点指一条 $g,g$ 桥和一条 $h,h$ 桥访问同一点。由 $\nu_0$ 下所有异类桥的条数 $B$ 也可直接算出
$$
                   1-p=2\nu_0\{ B\text{ 为奇数}\}.
$$
因此包括偶数条异类桥及纯同类桥之间相交的概率，合计至多为奇数条异类桥的概率。此式中的相交只问顶点，不要求在该处的两次停留相配。

## 生成元

在原来的连续降边和整条桥跳跃下，任一实场 $f$ 都有
$$
  \boxed{\quad
    \mathcal L_\psi R_Q(f)=
           -\frac2N R_Q(f)\langle X_\psi^2-Y_\psi^2\rangle_{Q,f}
              \ \ge\ -\frac2N R_Q(f) m_Q(\psi,f)^2.
         \quad}                                                     \tag{3}
$$
读跳桥时将这两腿赋予 $Y$ 色。全部场腿只用 $X$，故跳部的增项为
$$
    \int R_{q-T,J}(f)\,d\Pi^Q_{\psi\psi}
                       =2 R_Q(f)\langle Y_\psi^2\rangle_{Q,f}.
$$
负项是 $-R_Q(f) F_Q(\psi,\psi)$。连续部分为
$$
 -\frac2N R_Q(f)\big(
         \langle |s_\psi|^2\rangle_{Q,f}
                   -\langle |s_\psi|^2\rangle_{Q,0}\big) .
$$
未加场的两项相消，在场下其余 $N-1$ 根轴仍等价。由[任意实场下的空轴比较 (1)](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，
$\operatorname{Var}_{Q,f}X_\psi\le\langle Y_\psi^2\rangle_{Q,f}$，得到 (3)。这里要求 $\psi$ 逐项非负，对 $f$ 无此要求。

如[零场的紧集极值](partition.md#取极值时只用有限步的闭包)，在同一族可到达律的闭包上最大化
$$
                   \mathbb E\left[R_Q(f)-\varepsilon\sum_i q_i\right].
$$
若出现有效点的零响应或有效边两端的变号，则可取 $m_Q(\psi,f)=0$，由 (3) 有严格正的改进。取弱极限即得分区及 (1) 首个不等号。对第二项，用 $b=\mathbf1_D g-\mathbf1_{D^c}h$，则 $m_*(\cdot,f)\cdot(b-f)\ge0$。场方向的凸性给 $R_*(f)\le R_*(b)$，反转 $D^c$ 上全部自旋得 $R_*(b)=R_*(a_D)$。非负场的逐项非负展开及[原图桥支配 (1)](partition.md#有号源分区)给末两步。

## 场腿的路径律

展开 $e^{X_a}$，给每枚场腿标来源及独立标签，将所有腿的配对求和。每一指定配对的权为[绝对时间](../../../ising-to-o-n/work/non-gaussianity/traceaxis/active.md#普通链的绝对时间)中复腿桥测度乘 $2^{-k}$，$k$ 为桥数，再乘端点场强和展开系数。用 $a_D$ 时先去掉不相容的端点指示，再用桥测度支配，所有项非负，故 $\nu_*\le\nu_0$。由 (1) 得所留质量。末图中两类腿分居不同侧，有效桥不能跨边，得 (2)。按原始场腿展开把 $h$ 改为 $-h$，每条异类桥恰给一个负号，得到奇偶式。

还可保留被去掉的场腿代价。逐图的凸性给
$$
 R_*(a)-R_*(a_D)\ge
        R_*(a_D)\sum_i(a_i-(a_D)_i)m_*(i,a_D) .
$$
结合 (1)，在权 $R_*(a_D)/R_0(a)$ 下，右端这份场与磁化的配对期望至多 $1-p$。这里的负源代价涉及末图在真实非负场下的响应，尚未把它换成初图逐点的响应。
