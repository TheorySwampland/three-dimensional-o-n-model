# 用中性移荷的高于二阶矩判定有序

**研究推导，待复核。** 取任意有限 $N\ge2$，沿用[对称 Bessel 的次数律](../record/tolerance.md) $P$，$R_q=\sqrt{dP_q/dP}$ 在两测度等价时定义。$m=m_*(\beta)$。以下常数可在给定的正紧温度区间上一致选取，允许依赖 $N$。

## 结论

对每个 $\beta>0$，有
$$
    \boxed{\quad
       m>0
       \quad\Longleftrightarrow\quad
         \exists\,s>0\quad\sup_i
                   \mathbb E_P R_{\delta_i-\delta_0}^{\,2+s}<\infty .
     \quad}                                                         \tag{1}
$$
具体地，$m>0$ 时有
$$
   \boxed{\begin{aligned}
       \sup_{i,\sigma=\pm1}
         \mathbb E_P\!\left[R_{\sigma\delta_i}^{\,2+c m^2}
                           +R_{\sigma\delta_i}^{-c m^2}\right]&\le C,\\
       \sup_{i,j}
         \mathbb E_P\!\left[R_{\delta_i-\delta_j}^{\,2+c' m^4}
                           +R_{\delta_i-\delta_j}^{-c' m^4}\right]&\le C.
   \end{aligned}}                                                    \tag{2}
$$
在 $m=0$ 时，对每个 $s>0$ 反而有
$$
     \lim_{|i|\to\infty}\mathbb E_P R_{\delta_i-\delta_0}^{\,2+s}
                                      =+\infty .
$$
这时单荷移动是奇异的，不能直接代入 (2) 首行。本页只在同一温度比较不同次数，没有从 (1) 推出变温的结论。

## 一条邻边的条件赋值

先在[同号移荷](shift.md#有限角系数的相邻比较)的有限周期正场图上证明以下事实。给定全部 $V$，各平面半径 $r_i>0$，再给定净次数 $b$。记单份普通边的条件赋值为 $n$，其权为各单份 Bessel 系数与正场系数之积，限制普通边散度加场次数等于 $b$。固定任一邻边 $e=ij$，把 $b$ 改成 $b+\delta_i$，则改前后在 $e$ 上的两个整数赋值可以耦合到差的绝对值至多一。这里只要求一条指定边的边缘。

用[系数的多项式逼近](shift.md#有限角系数的相邻比较)，每条边给两组各 $M$ 个一次式，并对场的因子作齐次化。即用新的虚点变量 $w$，将 $(1+Hr_i z_i/(2M))^M$ 换成 $(w+Hr_i z_i/(2M))^M$。对于 $i$ 处的次数，把该边 $e$ 贡献的变量另记为 $u$，其余仍用 $z_i$。对所有原格点中异于 $i$ 的点，抽取规定的次数。再把 $z_i$ 置一，余下多项式 $B(u,w)$ 仍是非负系数的实稳定多项式。此处和下文只对充分大的 $M$ 工作，使要求的两个条件有正质量。实稳定指各变量都在开上半平面时不为零。

因清分母后齐次，$i$ 处总次数增加一恰是 $w$ 的次数从某个 $l\ge1$ 下降一。置
$$
            D(u)=[w^{l}]B(u,w),\qquad C(u)=[w^{l-1}]B(u,w).
$$
改前、改后在 $e$ 上分到 $i$ 的次数分布，各以 $D(u)/D(1),C(u)/C(1)$ 为生成函数。该次数与 $e$ 上有向赋值相差固定的平移及可能的反号。

一元 $C$ 的根实且非正。$D/C$ 在开上半平面虚部非正，因为它是 $\partial_w^{l-1} B$ 在 $w=0$ 的对数导数除以 $l$，零点论证同[相邻比较](shift.md#有限角系数的相邻比较)。故有
$$
              \frac{D(u)}{C(u)}
                =a+\sum_\lambda\frac{c_\lambda}{u+\lambda},
            \qquad a\ge0,\quad c_\lambda>0,\quad \lambda\ge0 .
$$
确实，约去公因子后，每个实极点从上方各角度趋近时，虚部符号条件只许一阶极点，且留数为正。看无穷远处可知多项式部分至多一次，若有一次项系数必为负，这与正实轴取值非负矛盾。每个 $u+\lambda$ 都整除 $C$。因此用 $u=1$ 归一后，改前的分布是改后的分布与若干删去一个 Bernoulli 因子的分布的混合。这里因子 $(u+\lambda)/(1+\lambda)$ 代表一个 Bernoulli 变量，包括 $\lambda=0$ 时恒取一。先抽混合项，再把可能删掉的变量补回，即得要求的耦合。

固定 $V,b$ 及目标边时，多项式逼近中每个赋值的权逐项收敛，受按两个方向分别展开指数所得的可和表支配。因此两份边缘在离散空间上全变差收敛，耦合取子列即得原 Bessel 模型的结论。

## 沿固定路比较单荷密度

仍取正场有限图，写 $A(b)$ 为单份 Laurent 系数。置
$$
     W_i=r_i\frac{A(b+\delta_i)}{A(b)},\qquad
     L_e=\mathbb E[|n_e|\mid V,b],\qquad
     a_{e,n}=I_{|n|}(t_e),\quad t_e=\beta r_i r_j/2.
$$
从 $b+\delta_i$ 出发在 $e=ij$ 上移动一单位，使散度改成 $b+\delta_j$。在每个允许的整数赋值表上这给出保留其余所有变量的双射。因此
$$
     \frac{W_j}{W_i}
       =\frac{r_j}{r_i}\,
            \mathbb E\left[\frac{a_{e,n_e\pm1}}{a_{e,n_e}}
                                  \,\middle|\, V,b+\delta_i\right]
       \le C_\beta\frac{1+L_e}{r_i^2}.                               \tag{3}
$$
末步用了上节的一单位耦合以及
$$
        \frac{I_{|n\pm1|}(t)}{I_{|n|}(t)}
                          \le C_\beta\frac{1+|n|}{t},\quad
                                      0<t\le\beta/2 .
$$
后一式可把 $I_k(t)$ 夹在首项和首项乘 $e^{t^2/4}$ 之间即得。

对格上一条指定的长 $l$ 简单路 $\gamma:x\to y$，固定 $0<\lambda<1$，由 (3) 得
$$
      \mathbb E_P (W_y/W_x)^\lambda\le C^l .                         \tag{4}
$$
先看有限图。各步相乘后只须控制
$$
       \mathbb E\left[\prod_{i\in\gamma\setminus\{y\}}r_i^{-2\lambda}
                                \exp\left(\lambda\sum_{e\in\gamma} L_e\right)\right].
$$
给定 $V$ 后的指数矩由 Jensen 至多为普通单份赋值上 $\exp(\lambda\sum_{e\in\gamma}|n_e|)$ 的相应矩。它至多是 $C_{\beta,\lambda}^l$。事实上将所选边上第一份角展开的系数乘 $e^{\lambda|n|}$，按角积分读该矩。改后各边的角因子绝对值由单边级数给固定上界，改前双份相乘的角权 $e^{\beta r_i r_j\cos(\theta_i-\theta_j)}$ 有统一正下界，其余边与场仍为原来的实正权。逐构形比较即得。最后对 $V$ 平均，每个 $r_i^{-2\lambda}$ 对球面先验可积，因平面为二维，$N=2$ 时半径恒为一。删去与这些点相接的所有作用和点场再比较，仅损失 $C^l$，取 $0<H\le1$。这就证明了有限图版本。

在 $m>0$ 的全格极限，由[有限比值的共同收敛 (4)](shift.md#传到全格的密度比)以及非负下半连续性即得 (4)，其中 $W_i=r_iR_{-\delta_i}$。记录律在 $b\mapsto-b$ 下不变，这是零场普通边的对称系数给出的。也可由[赋值公式](../record/plane.md#实际的记录律)同时反转两份赋值及第二轴验证。故对 $W_i=r_iR_{\delta_i}$ 同样成立。注意有限正场时的场次数非负，这个反号步骤只在撤场之后使用。

## 一点下尾

现用 $W_i=r_iR_{\sigma\delta_i}$，任一固定 $\sigma=\pm1$。将证对 $u\ge0$，
$$
      P\left(W_x\le \frac m{16}e^{-u}\right)
                                  \le C e^{-c m^2 u}.                 \tag{5}
$$
在 $x+Q_R$ 中，若所有 $W_y\le m/16$，则[块下尾 (2)](shift.md#结论)给概率至多 $C e^{-c m^2 R}$。否则对于 (5) 中事件至少有一个 $y$ 使 $W_y/W_x>e^u$。给每个 $y$ 预选长至多 $3R$ 的简单格路，(4) 取 $\lambda=1/2$ 并相加，给这部分概率至多 $C(1+R)^3 C_1^{3R}e^{-u/2}$。选充分小的常数 $\epsilon>0$，令 $R=\lfloor\epsilon u\rfloor$，有限小 $u$ 调大常数即得 (5)。

取 $q=c m^2/2$，适当减小 $c$ 使 $q\le1$。分层积分 (5) 得
$$
           \mathbb E_P R_{\sigma\delta_i}^{-q}
                    \le\mathbb E_P W_i^{-q}
                    \le C(16/m)^q \le C' .
$$
最末使用 $m^2\log(1/m)$ 有界。对每个可逆移动 $d$，换元给
$$
                 \mathbb E_P R_d^{2+q}
                              =\mathbb E_P R_{-d}^{-q}.
$$
故同一上界给出单荷高阶矩。

## 中性移动

将 $\delta_i-\delta_j$ 的位移和零位移同时加上 $\delta_j$，亲和度的幂积分同样可作此换元。故
$$
  \mathbb E_P R_{\delta_i-\delta_j}^{2+s}
         =\mathbb E_P[R_{\delta_i}^{2+s}R_{\delta_j}^{-s}]
     \le
      \left(\mathbb E_P R_{\delta_i}^{2+q}\right)^{(2+s)/(2+q)}
      \left(\mathbb E_P R_{\delta_j}^{-s(2+q)/(q-s)}
                                  \right)^{(q-s)/(2+q)} .
$$
取 $s=q^2/4$，因 $q\le1$，第二项所用负次幂的绝对值至多为 $q$。再换元一次得到 (2)。

反之，若 $m=0$，令 $X_i=R_{\delta_i-\delta_0}$。由[亲和度公式](../record/plane.md#结论)及[点态上界](../../../ising-to-o-n/work/continuity/maximal.md)，
$$
       \mathbb E_P[r_i r_0 X_i]=2G_\beta(i)/N\longrightarrow0 ,
                        \qquad \mathbb E_P X_i^2=1 .
$$
$r_i,r_0$ 同分布且严格正，故 $X_i\to0$ 于概率。若任意 $s>0$ 的 $2+s$ 阶矩沿趋远子列有界，则平方一致可积，与二阶矩相矛盾，证得 (1)。
