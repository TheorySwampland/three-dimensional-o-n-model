# 斜面上排除近乎反号的两份读数

**研究推导，待复核。** 对[斜面转移的判据](../cascade/ritt.md)，可不要求给出算子差分的衰减率。这里只把所需条件降为间隔趋于无穷时不能接近完全反号，尚未在一般斜面上验证这一点。

## 一个静态条件

取[斜面转移](../cascade/ritt.md#同一张斜格面)所用的三维球面模型，$N=3,4$，周期磁化率端点 $\beta_*$。固定斜率 $0<s<1/16$，$\ell(x)=x_1-s x_2$，取满足[整层 Markov 性](../cascade/markov.md)的截距 $b_0\in[0,1)$。令
$$
     \Sigma=\{b_0-1<\ell\le b_0\},\qquad
     v_1=e_1,\quad v_2=e_1-e_2,\quad v_3=e_1+e_3 .
$$
对每个 $v$ 取以下条件，其中 $f$ 为 $\Sigma$ 上任意实平方可积函数，
$$
       \boxed{\qquad
        \liminf_{n\to\infty}
         \inf_{\|f\|_2=1}\|f+\tau_{nv} f\|_2>0 .
             \qquad}                                               \tag{1}
$$
只需检验有限支撑的函数，不限制所用位置的个数。若在足够小的一块正测度斜率集上，三方向都能取到满足 (1) 的同一张斜面，则由[同一条切线](../cascade/tangent.md#正测度的集合)和[斜面条件](../cascade/angle.md#一个原图的充分条件)得到相应二荷纪录上的开关亏损正下界。以下说明归约。

## 两个事件的版本

用 $\tau_v A$ 表指标函数平移后的事件。(1) 等价于存在 $\gamma>0$，使充分大的 $n$ 和 $\Sigma$ 上所有不交事件 $A,B$ 满足
$$
   \mathbb P(A\triangle\tau_{nv} B)+\mathbb P(B\triangle\tau_{nv} A)
                      \ge \gamma\,(\mathbb P A+\mathbb P B).     \tag{2}
$$
确实把 $f=\mathbf1_A-\mathbf1_B$ 代入，左侧在逐点意义下等于 $|f+\tau_{nv} f|$ 的期望，平方至多再乘二。反向取 $A_t=\{f>\sqrt t\}$，$B_t=\{f<-\sqrt t\}$，在 (2) 中对 $t>0$ 积分。右侧是 $\gamma\|f\|_2^2$，左侧为
$$
     \mathbb E\,\big|f|f|+(\tau_{nv}f)|\tau_{nv} f|\big|
                 \le 2\|f\|_2\|f+\tau_{nv} f\|_2.
$$
其中用了 $\left|a|a|+b|b|\right|\le |a+b|(|a|+|b|)$。这允许 $A,B$ 的总概率趋零。只检验概率有固定正下界的事件并未给出 (1)。

## 从反号间隙到某个整步的 Ritt 界

令 $T=P_v$ 是作用在这一层上的条件转移。使用复化的二阶空间，由投影与平移的合成公式，
$$
   2\|f\|^2+2\operatorname{Re}\langle f,T^n f\rangle
                             =\|f+\tau_{nv}f\|^2 .
$$
对复值测试由实部和虚部分别使用 (1)，仍有同一界。因此存在 $\epsilon>0$ 和 $n_0$，使
$$
   \operatorname{Re}\langle f,T^n f\rangle
        \ge (-1+\epsilon)\|f\|^2,\qquad n\ge n_0 .                \tag{3}
$$

只用 $T$ 是收缩。若 $|\lambda|=1$ 且某个 $n\ge n_0$ 有
$\operatorname{Re}(\lambda^n)<-1+\epsilon/2$，则 $T^n-\lambda^n$ 的实部至少为 $\epsilon I/2$。算子与伴随都下有界，故可逆。分解幂差并用收缩性，得
$$
           \|(\lambda-T)^{-1}\|\le 2n/\epsilon .                 \tag{4}
$$
单位圆上未被任何这类开弧覆盖的点构成有限集 $F$。事实上无理角的正幂稠密，偶数阶单位根有一幂恰为 $-1$。奇数阶 $q$ 的原始单位根有正幂的辐角距 $\pi$ 至多 $\pi/q$，当 $q$ 足够大也被覆盖。这些幂数都可取到 $n_0$ 以后。特别 $F$ 仅有一些有界奇数阶单位根。

对 $\zeta\in F$，令其阶为 $q$，写 $\lambda=\zeta e^{\mathrm i t}$。当 $0<|t|$ 充分小时，取最接近 $\pi/|t|$ 的 $q$ 的倍数 $n$，有 $n\ge n_0$ 且 $\operatorname{Re}(\lambda^n)<-1+\epsilon/2$。在余下的紧集用有限开覆盖。由 (4)，
$$
        \|(\lambda-T)^{-1}\|\le C/\operatorname{dist}(\lambda,F),
            \qquad |\lambda|=1,\quad \lambda\notin F .          \tag{5}
$$
取 $L$ 为 $F$ 中各点阶数的公倍数。令 $S=T^L$，对 $|z|=1,z\ne1$ 由部分分式
$$
    (z-S)^{-1}=\frac1L\sum_{\lambda^L=z}
                            \lambda^{1-L}(\lambda-T)^{-1}.
$$

$|\lambda-\zeta|\ge |z-1|/L$ 对每个 $\zeta\in F$ 成立，故 $\|(z-S)^{-1}\|\le C_L/|z-1|$。为直接得到幂次界，取充分小的固定 $c>0$，沿
$$
        z=(1+\delta-c|\theta|)e^{\mathrm i\theta},
                 \qquad -\pi\le\theta\le\pi,\quad 0<\delta<1/2
$$
作积分。沿各条射线，单位圆向内外各宽 $2c|\theta|$ 的部分，由单位圆上的界及 Neumann 级数均在预解集内，$\theta=0$ 除外。该部分满足
$\|(I-S)(z-S)^{-1}\|\le C$，因为 $|1-z|\lesssim|\theta|$。若曲线上一点还要往外，则由 $S$ 收缩及 $|z|-1\ge 2c|\theta|$ 仍有同一界。因此曲线包住全部谱。取 $\delta=1/(n+2)$，Cauchy 积分给
$$
      \|(I-S)S^n\|
         \le C\int_{-\pi}^{\pi}\exp(n\delta-cn|\theta|)\,d\theta
         \le C'/(n+1).
                                                                    \tag{6}
$$
由此得到的 $L$ 可以对三个方向取共同的倍数。

## 只在子格上平滑

令 $B_d$ 和 $q$ 见[固定格差](../cascade/difference.md#检验)。用 $U(d)=\|P_{e_1}^d q_0\|_2$，以及 $\mathcal P_c=\sigma(s_x:\ell(x)\le c)$。对充分大的整数 $d$，在 $d e_1$ 附近作至多八次步长为 $L v_i$ 的格差。将 $m=\lfloor d/(100L)\rfloor$ 份 $P_{L v_i}$ 从总平移中分给每个格差，余下平移的 $\ell$ 仍至少为 $d/2$。用 (6) 及[斜方向转移的乘法](../cascade/ritt.md#同一张斜格面)，$k$ 次格差在 $\mathcal P_{b_0}$ 上的预测范数至多
$$
                   (C_{s,L}/d)^k U(\lfloor d/2\rfloor),
                         \qquad 1\le k\le8.                       \tag{7}
$$
允许将中心平移至多 $d/8$。负向差先平移起点即可。因 $v_1,v_2,v_3$ 是整格基，各坐标方向的 $L$ 步差也可由至多两次望远镜拆开，故同样适用。

在 $d e_1+L\mathbb Z^3$ 上取半径 $c d$ 的立方体平均。它的二阶范数至多 $C_{c,L}B_d$，因为核非负，原子质量至多 $C_{c,L}d^{-3}$。以 (7) 的一次式估计和中心的预测差，
$$
         U(d)\le C_{c,L} B_d+C_{s,L}' c\,U(\lfloor d/2\rfloor).
$$
先取 $c$ 足够小，按 $B_{\lfloor d/2\rfloor}\le 3^{3/2}B_d$ 归纳，得 $U(d)\le C''_{s,L} B_d$。

记 $\mathcal L_L=\sum_{j=1}^3(2I-\tau_{Le_j}-\tau_{-Le_j})$。每项是两个相反步长的一阶差的乘积。用 (7) 和 $\mathcal P_{-d}\subset\mathcal P_{b_0-d}$，得
$$
        \|\mathbb E_\mu[(\mathcal L_L^4q)_0\mid\mathcal P_{-d}]\|_2
                                \le C_{s,L} d^{-8}B_d.             \tag{8}
$$
有限小 $d$ 可放入常数。若斜率有正测度，先用 (8) 本身挑选共同的整数 $L$ 和常数上界。每个选取条件都可测，因投影范数可由有限位置的可数族柱函数的对偶表示得到。不需要为所有斜率可测地选取截距。

在[消去低阶项](../cascade/difference.md#消去格点-laplace-的低阶项)中将 $P_r,G_r$ 的每个位移放大 $L$ 倍。卷积恒等式中的 Laplace 就成为 $\mathcal L_L$。支撑半径从 $8r$ 改为 $8Lr$，系数仍为 $O(r^{-3})$，总绝对和不变。预先缩小[凸推进](../cascade/convex.md#所需预测)的 $c_1$ 以留出空带。[二阶到四阶插值](../cascade/difference.md#从二阶收回开关先验)所用的小盒矩界只依赖上述形状常数，因此以 (8) 代入[斜率平均](../cascade/angle.md#代入斜率平均)给出同样的结论。

整个归约没有要求未取幂的转移本身满足 Ritt 界。若只检验 (1)，还可把三个方向的测试都限制到
$$
         \mathcal K_q=\overline{\operatorname{span}}
                \{P_w q_0:\ell(w)\ge0\}.
$$

这是三个转移的共同不变子空间，(3)–(6) 可全部在其复化上计算。前述关于伴随下界的步骤用的是限制算子在该空间里的伴随。单点及平移后的预测都在这个子空间中，故后续证明不变。此时不再将 (2) 视为等价条件。
