# 无噪声的稀疏振幅观测

研究推导，待复核。采用[整面弱观测](sparse.md)中的三维最近邻 XY 自由态，$0<\beta\le\beta_c$，距离、严格幂 $p$ 和 $0<\alpha<(p-1)/4$ 均同该文，置
$$
    s=2p-6\alpha>2,\qquad H_{ab}=d(a,b)^{-p+\alpha}.
$$
改为在确定位置集 $D$ 精确读取 $t_i=X_i^2$。固定整数 $m\ge0$，设
$$
   \mathcal B(E)=\sup_z\inf_{\substack{F\subset E\\|F|\le m}}
                    \sum_{i\in E\setminus F}(\log r_i)d(i,z)^{-s},
      \qquad \lim_{R\to\infty}\mathcal B(D\setminus Q_R)=0 .          \tag{1}
$$
每个中心可去掉自己的 $m$ 个点。对 $E\subset D$，记 $L_{ab}^E,M_{ab}^E$ 为给定 $t_E$ 后 $X_aX_b,Y_aY_b$ 的条件均值。

## 结论

对每个 $1\le k<\infty$，一致于 $E\subset D$ 和 $a,b$，
$$
        \boxed{\quad
             \|L_{ab}^E\|_k+\|M_{ab}^E\|_k\le C_{k,D} H_{ab}.
              \quad}                                               \tag{2}
$$
这也适用于任意有限削弱图。若 $\beta_\chi\le\beta\le\beta_c$，以 $\mu$ 为真空振幅律，$\eta_a^X,\eta_a^Y$ 为[两个单源](line.md)，则
$$
        \boxed{\qquad
             (\eta_a^X)_D\sim\mu_D\sim(\eta_a^Y)_D .
              \qquad}                                              \tag{3}
$$
两种单源相对于 $\mu_D$ 的密度都有全部有限正次矩，界一致于 $a$。只读 $D\setminus Q_R$ 时，固定根的密度在各有限阶趋于一。

例如在一个平面内，各二进壳上取间距至少 $(\log R)^b$ 的点，$b>1/s$，$R$ 是壳的内半径。则 (1) 对固定 $m$ 成立。确实在与 $r_z$ 可比的固定几壳各去掉最近一点后，用面内堆积数对距离分壳，每壳费用至多 $C(\log R)^{1-bs}$。其余壳直接用距离至少 $c\max(R,r_z)$，从 $Q_L$ 外开始的费用至多 $C\sum_{R\ge L/2}R^{2-s}\log R$，按二进求和。这里可让每壳有 $R^2/(\log R)^{2b}$ 阶的点，没有覆盖无噪声的完整平面。

## 真实振幅的两个局部估计

先在有限 $E$ 上证明。$L$ 递增，$M$ 递减，振幅正关联，$t\mapsto1-t$ 交换两色。对 $i\in E$，令 $v_i=t_i(1-t_i)$、$E_i=E\setminus\{i\}$。有
$$
       L_{ab}^E\le C_* L_{ab}^{E_i},\qquad
       L_{ai}^E\le C_*t_i L_{ai}^{E_i},\qquad
       0\le v_i\partial_i L_{ab}^E\le C_* L_{ab}^E .                \tag{4}
$$
第二色将 $t_i$ 换为 $1-t_i$。事实上按[单窗密度](line.md#有限窗的对数密度)将两色符号用正切展开，相对于本点反正弦先验，插入后的未归一密度是 $t_i^j(1-t_i)^l h(t_i)$ 的非负组合，$0\le j,l\le4$。$h$ 是双曲余弦及正切除以自变量的乘积，正上下界和一阶导数界统一。若有第一色外腿在 $i$，由符号偶性 $j\ge1$。各项最大值与积分可比，在有该外腿时先除 $t_i$ 的最大值也受原积分控制。真空条件密度与先验一致可比，故得 (4)。

对 $X_aY_b F(t_E)$ 作全局旋转，由[一种方向的分部](sparse.md#只用一种混合方向)及 (4)，
$$
 \begin{aligned}
      \mathbb E[(L_{ab}^E-M_{ab}^E)F]
            &=2\sum_{i\in E}\mathbb E[T_{ab,i}\partial_i F],\\
      0\le T_{ab,i}
            &=\mathbb E[X_aY_b X_iY_i\mid t_E]
              \le C_*^2 v_i L_{ai}^{E_i} M_{bi}^{E_i}.
 \end{aligned}                                                       \tag{5}
$$
对 $0\le f\le1$、$\mathbb E f\le C_0 P$ 和确定性表 $w$，还有
$$
       \mathbb E\sum_i w_i v_i\partial_i f
                   \le C(C_0)\|w\|_2 P\sqrt{\log(2/P)} .            \tag{6}
$$
确实给定其余自旋后，$t_i$ 的条件密度 $h_i$ 正比于
$v_i^{-1/2}\cosh(u_i\sqrt{t_i})\cosh(u'_i\sqrt{1-t_i})$，两邻点场一致有界。故 $S_i=-h_i^{-1}\partial_i(v_i h_i)$ 有界且条件中心化。分部后左端等于 $\mathbb E[f\sum_i w_i S_i]$。分奇偶两类，各类给定另一类自旋后条件独立，和有尺度 $C\|w\|_2$ 的高斯尾，截断即得 (6)。上述分部对下文截断函数可先在内点光滑逼近，靠端点截平再放开，用 (4)、(5) 支配。

## 有限端点的证明

固定 $q>\max(k,4,1+6/\alpha)$，先要求 $\mathcal B(D)$ 充分小。将记录和端点都限制在任意有限集 $V$ 中，取
$$
        S=\sup_{E\subset D\cap V,\,a,b\in V,\,\lambda>0}
                     \lambda^q\Pr(L_{ab}^E>\lambda H_{ab}).
$$
以固定大 $K$ 排除 $S=K^q$ 即可。在有限图中把全部键从零同比例增起，$S$ 连续，因为各有限记录律相对先验总变差连续，条件均值一致连续，对阈值先下移任意小量再反向比较。零耦合时异点读数为零，同点有常数界。全格固定窗的矩界由有限图用条件期望的对偶式传递。

若 $S=K^q$，选一组使 $P=\Pr(L_{ab}^E>\lambda H_{ab})$ 满足 $\lambda^q P\ge K^q/2$。令 $r=d(a,b)$，交换两端使 $r_b\ge r/2$。有 $K/2\le\lambda\le r^{p-\alpha}$，$\log(2/P)\le C_q\log r$。去掉中心 $a,b$ 各自的豁免点得 $E'$，$d_i=\min(d(a,i),d(b,i))$，于是
$$
   \sum_{i\in E'}(\log r_i)d_i^{-s}\le 2\mathcal B(D),
   \qquad \Pr(l>\lambda')\ge P,\quad l=L_{ab}^{E'}/H_{ab},
                 \quad\lambda'=C_*^{-2m}\lambda .
$$
后式逐点用 (4)。取 $f$ 在 $l\le\lambda'/2$ 为零，$l\ge\lambda'$ 为一，中间线性。$A=\{l>\lambda'/2\}$ 有概率至多 $C_{q,m}P$，且 $0\le v_i\partial_i f\le C\mathbf1_A$。对每个 $i\in E'$ 用省去该点后的 $L_{ai}^{E'_i}$，取递减截断 $B$，在全部不超过 $C_1\lambda H_{ai}d_i^\alpha$ 时为一，任一处超过两倍时为零，中间各自线性相乘。由 $S$ 包含所有子窗，
$$
       \Pr(B<1)\le C_1^{-q}K^q\lambda^{-q}\sum_i d_i^{-q\alpha}
                                                           \le P/4 .
$$
因此取 $F=fB$，由反向次序得
$$
    \mathbb E[(L_{ab}^{E'}-M_{ab}^{E'})F]/H_{ab}
               \ge 3\lambda'P/4-C P\ge\lambda'P/2 .
$$
用 (5) 上估时舍去含 $\partial_i B$ 的非正项。对 $r_i\le r^{\alpha/6}$ 用 $L_{ai}^{E'_i}\le1$ 和 $\mathbb E[M_{bi}^{E'_i}\mathbf1_A]\le C r^{-p}P$，因为 $d(b,i)\ge c r$。所得上界至多 $Cr^{-\alpha/2}P$。

其余点在 $M_{bi}^{E'_i}\le H_{bi}d_i^\alpha$ 时，$B>0$ 给 $T_{ab,i}/H_{ab}\le C\lambda v_i d_i^{-p+3\alpha}$，用 $d(a,i)d(b,i)\ge r d_i/2$。放开截断和该事件后按 (6)，贡献至多
$$
      C\lambda P\sqrt{(\log r)\sum_{i\in E',\,r_i>r^{\alpha/6}}d_i^{-s}}
                                 \le C\lambda P\sqrt{\mathcal B(D)} .
$$
异常项按 $S$ 的尾积分和反向次序，
$$
  \mathbb E[M_{bi}^{E'_i}\mathbf1_{\{M_{bi}^{E'_i}>H_{bi}d_i^\alpha\}}
                                      \mathbf1_A]
                \le CPK^q H_{bi}d_i^{-\alpha(q-1)} .
$$
故其和至多 $C\lambda P K^q\sum_{i\in E'}d_i^{-p+2\alpha-\alpha(q-1)}
\le C\lambda P K^q\mathcal B(D)$。先选 $K$ 再令 $\mathcal B(D)$ 足够小即矛盾。尾积分给出 (2)。

## 单源及尾部

在 $V$ 外取充分远的 $b$，令 $g=G(0,b)$，$l_a^E=L_{ab}^E/g,n_a^E=M_{ab}^E/g$，使每个均值至多一。对 $l_a^E$ 定义同样的 $S'$，端点 $a\in V$。先用上节使有限端的 $L_{ai}^{E_i}/H_{ai}$ 有一致的 $2q$ 阶矩。对 $S'$ 改按记录点数归纳。若首次超过 $K^q$，只在不超过当前点数的窗中取上确界，由 (4) 必有 $K^q<S'\le C_*^q K^q$。零点数时不超过一。

取一组使 $\lambda^q P\ge K^q/2$。仅用中心 $a$ 去掉至多 $m$ 点，$d_i=d(a,i)$，按上节取 $f$，改用 $L_{ai}^{E'_i}\le C_1\sqrt\lambda H_{ai}d_i^\alpha$ 的截断 $B$。由有限端的 $2q$ 阶矩界仍有 $\Pr(B<1)\le P/4$。在 (5) 用 $T_{ab,i}/g\le C_*^2 v_i L_{ai}^{E'_i} n_i^{E'_i}$，按 $n_i^{E'_i}\le d_i^\alpha$ 与其余事件分开，照上节用 (6) 及异常尾积分，不必另计原点附近，得到
$$
         C_*^{-m}\lambda P/2\le
              C\sqrt\lambda P\left(
                  \sqrt{\mathcal B(D)\log(2/P)}
                         + C_*^q K^q\mathcal B(D)\right).
$$
因 $\log(2/P)\le C_q\log(2+\lambda)$，仍矛盾。固定有限记录送 $b$ 远去，$2 L_{ab}^E/G(a,b)$ 的测度极限即第一色单源，见[单轴极限](../../../ising-to-o-n/work/xy-threshold/dormant/axis.md)。故密度矩界传递。若只有 (1)，先去掉有限个点，再按 (4) 逐点放回。对有限记录窗穷竭用高一阶矩界和鞅收敛，即得所有记录下的矩界与单源的绝对连续性。

只取 $E\subset D\setminus Q_R$，固定 $a$，$R>2r_a$。在有限窗中继续用 $l=l_a^E,n=n_a^E$，$z=\mathbb E l=\mathbb E n$。令 $f$ 在 $l\le z$ 为零，$l\ge z+\delta$ 为一，中间线性，$0<\delta<1$。由正关联 $\mathbb E(l-z)_+\le\delta+\mathbb E[(l-n)f]$。在 (5) 中 $L_{ai}^{E_i}\le H_{ai}d_i^\alpha$ 与 $n_i^{E_i}\le d_i^\alpha$ 的正常项按 (6) 贡献至多 $C(\sum_{i\in E}d_i^{-s})^{1/2}$。每处异常项用 $v_i\partial_i f\le C/\delta$ 及已证的任意固定高阶矩界，贡献至多 $C_D\delta^{-1}H_{ai}d_i^{-5}$。两种上界求和后都随 $R\to\infty$ 趋零，第一种只须把 $m$ 个豁免点按 $d_i\ge R/2$ 补回。先送 $b$ 远去，再穷竭有限 $E$，最后令 $R\to\infty,\delta\downarrow0$。由此两种单源尾密度均在一阶趋于一，插值给所有有限阶。

在任一律下，有限窗给定其余记录后的条件分布与反正弦先验乘积等价，见[单窗比较](../../../ising-to-o-n/work/xy-threshold/dormant/axis.md#振幅上的局部事实)。故[按有限维截面比较零集](line.md#结论)得到 (3)。这控制了稀疏位置上的振幅信号，尚未控制同一组位置的各向同性降耦合对整条普通臂的影响，未从中推出阈值重合。
