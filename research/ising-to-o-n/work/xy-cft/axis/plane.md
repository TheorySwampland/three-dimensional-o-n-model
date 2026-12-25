# 一枚平面线性残差的真实预测与二点正规变化

**充要判据，研究推导待复核。** 三维零场最近邻自由 XY 固定在 $\beta_\chi$。先用过去各层的平面磁化作一次线性预测，取正交残差。再把这个残差投到远处一整层的**所有**自旋函数。在这一处，真正的条件期望正是所需的量。下文证明，只要预测方差乘以距离有极限，就有全格距二点的正规变化。没有预先指定极限数值、两端指数或任何缩放协变性。尚未从格点得出这个极限存在。

## 读数

沿用[白化系数和复平面磁化](current.md#平面的白化与两个正列)。在横截面正方形 $D$ 上取
$$
 \begin{aligned}
   M_{j,D}&=|D|^{-1/2}\sum_{y\in D} e^{i\theta_{j,y}},\\
   \epsilon_{0,D,L}^-&=\sum_{l=0}^L u_l(M_{-l,D}-M_{-l-1,D}),\\
   \mathcal F_n&=\sigma(\theta_{n,y}:y\in\mathbb Z^2).
 \end{aligned}
$$
$u_l$ 由整个临界自由态的相邻平面增量协方差确定。在所有判据中先确定这套系数。定义
$$
        P_n=\lim_{L\to\infty}\lim_{D\uparrow\mathbb Z^2}
           \big\|\mathbb E[\epsilon^-_{0,D,L}\mid\mathcal F_n]\big\|_2^2,
                       \qquad n\ge1.
$$
则 $P_n$ 存在，$0\le P_n\le1/(n+1)$，下列两项等价。

1. $\lim_{n\to\infty}2nP_n=c$ 存在。
2. 对某个 $p$，在全部正实 $R\to\infty$ 时，$X_{rR}/X_R\to r^p$ 对每个 $r>0$ 成立，且 $X_R^{-1}\sum_x G(x)\delta_{x/R}$ 收敛到盒质量为一的 $C_p|x|^{p-3}dx$。

此时
$$
       \boxed{\quad \tfrac32\le p<2,\quad
           0<a=1-p/2\le\tfrac14,\qquad
                       c=\sin(\pi a)/\pi .\quad}                    \tag{1}
$$
若只知道第二项的前一半，则每个二点聚点的立方盒质量都是 $r^p$，按[轴谱的单步比较](../../large-charge/exponent.md#轴向谱的单步降幅)及[三维径向谱](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)还需排除盒径的周期项。为避免另用立方盒变换的单射性，本文保留第二项的两个要求。

## 从真层回到一维方程

将 $\epsilon_n^+$ 取为向正时间的同一白化残差，定义
$$
       C_n=\langle \epsilon_0^-,\epsilon_n^+\rangle,\qquad n\ge0 .
$$
各配对沿上述次序取极限。由[真整层 Markov 性](../../ising-ii/plane.md#整层-markov-性)，在截断的每一步，给定第 $n$ 层，两侧条件独立且反射后同律。于是
$$
                           P_n=C_{2n}.
$$
按[单磁腿公式 (2)](current.md#平面的白化与两个正列)和[更新式 (1)](current.md#平面的白化与两个正列)，
$$
 \boxed{
 \begin{aligned}
     C_n&=v_n-\sum_{j\ge1}w_j v_{n+j},\\
     v_n&=\sum_{j\ge0} C_{n+j} v_j .
 \end{aligned}}                                                       \tag{2}
$$
第一式先截短负向残差而送正向残差至极限。两端各自在平面增量的 Hilbert 空间收敛，故可按此顺序。截断的末项至多 $A_0 u_L$，趋零。$v_n=\sum_{l>n}a_l$ 是 $[0,1]$ 上一概率的矩，因为 $a_l$ 对 $l-1$ 是正矩，见[两条系数性质](prediction.md#先白化平面增量)。因此 $C_n$ 也是正矩，把该测度乘 $1-\sum w_j t^j$ 即得。第二式把第一式逐次迭代，因 $w$ 是正整数上的概率，余项至多 $v_{n+k}\to0$，更新测度正是 $v$。

过去和未来两列残差各自正交归一，它们的交叉矩阵 $(C_{i+j})_{i,j\ge0}$ 因而为压缩。两侧各取 $0,\ldots,n$ 上的等权单位向量，由 $C$ 递减，$(n+1)C_{2n}\le1$。同一单调性也使第一项的极限存在等价于 $nC_n\to c$。

## 极限不可能为零

令 $H_n=h(1/n)\asymp X_n/n^2$。由 $V(z)=\sum v_j z^j=A(z)/(A_0(1-z))$ 和[Poisson 比较](current.md#平面的白化与两个正列)，
$$
       \sum_{j\le n} v_j\asymp V(e^{-1/n})\asymp n\sqrt{H_n},
        \qquad v_n\le C\sqrt{H_n}.                                  \tag{3}
$$
第一项的比较只用 $v$ 不增。取[双向合格半径](../../non-gaussianity/selection/anchor.md) $R$，在 $R$ 两侧有
$$
       \sum_{j\le\delta R}v_j\le C\delta^{\eta/2}R\sqrt{H_R},
       \qquad \sum_{j\ge R}v_j/j\le C\sqrt{H_R}
$$
于 $1\le\delta R\le R$，第二式按二进段求和即可。固定足够小的 $\delta$，由 (3) 的下界得 $v_{\lfloor\delta R\rfloor}\ge c_1\sqrt{H_R}$。若 $nC_n\to0$，则在 (2) 第二式取 $n=\lfloor\delta R\rfloor$，$j<R$ 的和为 $o(R^{-1})\sum_{j<R}v_j$，$j\ge R$ 的和为 $o(1)\sum_{j\ge R}v_j/j$，矛盾。因此 $c>0$。

## 所有缩放极限都解同一个积分方程

现在假定 $nC_n\to c>0$。写 $S_n=\sum_{j\le n}v_j$，$T_n=\sum_{j\ge n}v_j/j$ 于 $n\ge1$。由 (2) 用 $C_{n+j}\ge c_2/(n+j)$，
$$
                   S_n\asymp n v_n,\qquad T_n\asymp v_n .
$$
这里 $v_{2n}\ge c_3 v_n$ 也由第一项比较直接得到，故 $T_n$ 的下界可只求和至 $2n$。由 $S_{n-1}/S_n\le1-c_4/n$ 和 $T_{n+1}/T_n\le1-c_4/n$，得到
$$
        S_{\lfloor\epsilon n\rfloor}/S_n\le C\epsilon^\gamma,\qquad
        T_{\lceil M n\rceil}/T_n\le C M^{-\gamma}
                      \quad(1/n\le\epsilon\le1\le M) .              \tag{4}
$$
$v_n$ 的相邻差至多 $C v_n/n$，由差递减及 $v_{\lfloor n/2\rfloor}\le C v_n$。所以将 $v$ 线性插值后，$v(nx)/v_n$ 在每一正紧段上一致相对紧。任一极限 $f$ 都满足
$$
                   f(1)=1,\qquad
            f(x)=c\int_0^\infty\frac{f(y)}{x+y}\,dy .               \tag{5}
$$
确实，对 (2) 第二式以 $j/n$ 为积分变量，先用 $\epsilon\le j/n\le M$，两侧误差由 (4) 控制。

### 正解的形状

(5) 的全部非负连续解组成紧凸集，拓扑取正紧段一致收敛。说明紧性。由分母比较，
$$
          \min(1,t^{-1}) f(x)\le f(tx)
                                  \le\max(1,t^{-1}) f(x).
$$
这给局部界与等度连续性。$S(x)=\int_0^x f$ 和 $T(x)=\int_x^\infty f(y)dy/y$ 满足 $S(x)\le 2xf(x)/c$ 和 $T(x)\le 2 f(x)/c$。故 $S(\epsilon)\le C\epsilon^{c/2}$ 和 $T(M)\le CM^{-c/2}$，可在局部一致极限中保持 (5)。

若 $f$ 为极点，每个 $f(tx)$ 仍解齐次积分方程且受 $f(x)$ 的常数倍控制。从 $f$ 中减去一个足够小的正倍数 $f(t\,\cdot)$，再按在一点的值归一，极端性给 $f(tx)=f(t)f(x)$。故极点只有 $x^{-a}$，其中
$$
       0<a<1,\qquad
       1=c\int_0^\infty\frac{y^{-a}}{1+y}dy
                       =\frac{c\pi}{\sin(\pi a)} .
$$
于是 $c\le 1/\pi$，而每个解都是
$$
                 \lambda x^{-a}+(1-\lambda)x^{-(1-a)},
           \qquad 0\le\lambda\le1,\quad 0<a\le1/2.                 \tag{6}
$$
所用紧凸性也可直接说明。任一连续线性泛函的最大值面上，依次对正有理点的赋值取最大值，得到紧面的递减序列。交集是单点，必为原集的极点。若有一个解不在候选极点的线段上，取有限多个赋值将其与线段分开，就与此最大值性质矛盾。

## 沿二进方向排除混合

置 $d_j=\log_2(v_{2^j}/v_{2^{j+1}})$。任一相邻两项的聚点都由 (6) 在 $1,2,4$ 的值给出。因此聚点第一坐标在 $[a,1-a]$ 中，第二坐标不大于第一坐标。当 $a<1/2$ 且第一坐标在开区间内时严格小于，因为这时 $f(4)>f(2)^2$。特别 $(d_{j+1}-d_j)_+\to0$。在任一固定内闭段上，只要 $d_j$ 落在其中，充分大时的下一步必下降固定正量。若下、上极限不同，在其间选一内闭段，则不可能无穷多次向上越过，故 $d_j$ 收敛。其极限必须为端点。

由 (3)、$S_n\asymp n v_n$ 和[严格三半下限的越过](../../large-charge/strictendpoint.md#定理)，$d_j$ 的极限至多 $1/4$。否则 $X_n\asymp n^2v_n^2$ 及二进伸缩会给 $X_n=o(n^{3/2})$。这排除 $1-a$ 及 $a=1/2$。每一条二进缩放子列的极限在 $x=2$ 只可能是 $2^{-a}$，故 (6) 中只留下 $x^{-a}$。夹入 $1\le n/2^{\lfloor\log_2 n\rfloor}\le2$，即得全列 $v(nx)/v_n\to x^{-a}$。

## 传回二点谱

在 $V(e^{is/n})/(n v_n)$ 中，$s>0$ 固定，$j<\epsilon n$ 的和由 (4) 一致控制，$j>M n$ 的和由单调性和分部求和至多 $C_s v_{\lfloor Mn\rfloor}/v_n\le C'_s M^{-\gamma}$。中段 Riemann 和给
$$
     \frac{V(e^{is/n})}{n v_n}\longrightarrow
             \int_0^\infty e^{isy} y^{-a}dy
                  =\Gamma(1-a)e^{i\pi(1-a)/2}s^{a-1}.
$$
因 $A=A_0(1-z)V$，这恰给 $h(s/n)/h(1/n)\to s^{2a}$。在正紧段上一致，故可以把整数 $n$ 换成实数逆格距。按[三维轴谱恢复](variance.md#线性窗内的标度)得第二项的全部结论。

## 反向与预测常数

若第二项成立，仍由[轴谱恢复](../../non-gaussianity/spectrum/rank.md#从格点轴谱到质量谱)及纯幂，$h(s/n)/h(1/n)\to s^{2a}$，$a=1-p/2$。严格上下界由[普通磁幂](../../large-charge/magneticpower.md#结论)及[三半越过](../../large-charge/strictendpoint.md#定理)给出。对每个 $s>0$，
$$
            A(e^{-s/n})/\sqrt{H_n}\longrightarrow s^a .
$$
确实，对 $\log h(\omega)-\log H_n$ 作 Poisson 积分，按 $x=n\omega$ 换元后核趋向 $s/[\pi(x^2+s^2)]$ 且被 $C_s/(1+x^2)$ 控制。对数差由 $C+2|\log |x||$ 控制，极限 $2a\log|x|$ 的积分为 $2a\log s$。$A$ 取半对数即得。

由 $U=1/A$ 和 $V=A/[A_0(1-z)]$，正测度的 Laplace 唯一性及两列系数不增，得
$$
       v_n\sim\frac{\sqrt{H_n}}{A_0\Gamma(1-a)},\qquad
       u_n\sim\frac1{n\sqrt{H_n}\Gamma(a)} .
$$
例如 $A_0\sum v_j\delta_{j/n}/(n\sqrt{H_n})$ 的 Laplace 变换趋向 $s^{a-1}$，等价于测度在紧段上趋向 $x^{-a}dx/\Gamma(1-a)$，用一点左右的小区间平均夹逼系数即可。对 $u$ 相同。

最后由 $w_j=A_0(u_{j-1}-u_j)$，
$$
            C_n=\sum_{j\ge1}w_j(v_n-v_{n+j}).
$$
在 $j/n$ 的正紧段，$\sum_j w_j\delta_{j/n}/(A_0u_n)$ 趋向 $(1-a)x^{a-2}dx$，由尾概率直接得到。小于 $\epsilon n$ 处用 $v_n-v_{n+j}\le C (j/n)v_n$ 及 $\sum_{l\le\epsilon n}u_l/(n u_n)\to\epsilon^a/a$，大于 $Mn$ 处用尾和 $u_{\lfloor Mn\rfloor}/u_n\to M^{a-1}$。因此
$$
    n C_n\longrightarrow \frac{1-a}{\Gamma(a)\Gamma(1-a)}
               \int_0^\infty x^{a-2}[1-(1+x)^{-a}]dx
                =\frac{\sin(\pi a)}{\pi},
$$
最后一步分部及 Euler 积分给出。这也证明反向不需要额外的格点速率。

这项读数是对原格真整层的一次预测，既没有假设极限场的时零 Markov 性，也没有由二点预测识别出高阶极限。
