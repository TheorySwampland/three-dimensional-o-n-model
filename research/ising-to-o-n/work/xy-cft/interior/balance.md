# 创新报告中二值预测的占据分布

**有限表和完整白表推导，待复核。** 在[协方差积分尾](../sampling/continuum.md#结论)的创新时钟上，任一二值标签的条件均值差给出一个秩一协方差。它在后验概率离开零和一时的积分有严格超过一的指数尾。对不舍弃任何概率区间的积分，若达到临界尾率一，则以该积分为权的后验概率分布必须近于 $\operatorname{Beta}(2,2)$。允许按停时重选标签。没有证明实际前四个方向能由这样的标签覆盖。

## 二值标签和一条严格上尾

先用任意有限信号 $S$，独立标准布朗运动 $B$，实际报告 $Y_t=tS+B_t$，$0\le t\le1$，以 $\mathcal F_t$ 表观测过滤。假定 $E|S|^2<\infty$。给定一枚只读隐变量的事件 $A$，令
$$
     p_t=\Pr(A\mid\mathcal F_t),\qquad
     r_t=\operatorname{Cov}(\mathbf1_A,S\mid\mathcal F_t),\qquad
     b(p)=p(1-p),\qquad
     \lambda_t=\frac{|r_t|^2}{b(p_t)} .
$$
分母为零时取零。写 $C_t=\operatorname{Cov}(S\mid\mathcal F_t)$。在 $0<p_t<1$ 时，$D_t=r_t/b(p_t)$ 恰是给定资料后两种标签下的信号均值之差，由总方差分解，
$$
              C_t\ge b(p_t)D_tD_t^*,\qquad
                   \lambda_t=b(p_t)|D_t|^2.                        \tag{1}
$$
令 $D_t=0$ 在两端。创新布朗运动 $W$ 给
$$
                dp_t=r_t\cdot dW_t,\qquad
                d[p]_t=b(p_t)\lambda_t\,dt.                         \tag{2}
$$
这是条件似然分子分母的 Itô 公式。也可先对截断信号使用，再按二阶预测鞅收敛。允许在任意停时 $\sigma$ 由当时资料选择一枚新的隐变量事件，从此起使用同一标签，直至下一停时 $\tau$。以下 (2) 均在这样的单段内部使用。

对固定 $0<\delta<1/2$，有
$$
 \boxed{\quad
  E\left[
    \exp\left(\frac1{1-2\delta^2}
          \int_\sigma^\tau\mathbf1_{\{\delta\le p_t\le1-\delta\}}
                            \lambda_t\,dt\right)
                              \ \middle|\ \mathcal F_\sigma\right]
                 \le (2\delta^2)^{-1}.
        \quad}                                                      \tag{3}
$$
在 $[\delta,1-\delta]$ 用 $f(p)=b(p)-\delta^2/2$，两侧按切线延拓。则 $\delta^2/2\le f\le 1/4$，且
$$
          -\tfrac12 b f''/f\ \ge\,
                  (1-2\delta^2)^{-1}\mathbf1_{[\delta,1-\delta]}
$$
几乎处处。把左边乘 $\lambda_t$ 的时间积分取指数，再乘 $f(p_t)$ 是非负局部鞅，故可用条件期望上界。$f'$ 连续分段光滑，折点在二次变差下无质量，因占据时间公式，故端点取闭区间亦可。这证明 (3)。先后 $m$ 段的总量只须将常数取 $m$ 次方。

## 完整白表的方向矩

以下采用 W 和[完整白噪声](../sampling/continuum.md#结论)的几何，$\mathcal H=L^2([-L,L]^3;\mathbb R^2)$，信号 $S(g)=a\Phi(g)$，$a>0$ 固定。为避免对无限多方向作网格并界，将观测继续到剂量二，以 $m_2$ 表此时整份条件均值向量。对某个固定 $\theta<1/2$ 和每个 $p\ge2$，
$$
           \left\|\ |m_2|_{\mathcal H}\ \right\|_p
                              \le C_a L^{3/2}p^\theta .            \tag{4}
$$
同一估计用于任意有限正交子表的自身均值。确实先只取有限个正交光滑紧支窗。按[格点归一](../normalization.md)取格距 $1/R$，$b(1/R)^2\asymp R^{-3} X_R$，这里 $X_R$ 是普通二点的盒和。在原格逐点取信号
$$
                  a\,R^{-3/2}s_i/b(1/R).
$$
用 $R^{-3/2}g(i/R)$ 形成正交投影，有限个给定窗的离散 Gram 矩阵趋于单位阵，可先正交归一。点精度至多 $C_a/X_R$。由[匹配根预测 (4)](../witten/lattice.md#模型与位置)及[原格两侧幂](../aperture/kernel.md#两阶接线)，对某个 $1/2<\nu<3/4$ 可取 $\theta=\nu/(3-2\nu)$。用半径 $R$ 的开盒，完整逐点报告下每枚信号坐标的预测 $p$ 阶范数至多 $C_a R^{-3/2}p^\theta$。在 $O((LR)^3)$ 枚坐标上取平方和，再降级到任意所述有限投影，条件 Jensen 保持 (4)。

对有限投影，联合弱收敛和信号二阶一致有界足以把该界传到极限。具体用报告的连续有界向量测试与信号配对，按极限报告的共轭阶作对偶。一般有限正交组可用光滑正交组在 $\mathcal H$ 内逼近，由二点核行和界传递。再取可数正交基，递增投影下的每个固定坐标由条件期望收敛。对任意有限个坐标取极限再增加坐标数，得 (4)。不用未条件化的 $S$ 本身属于 $\mathcal H$。

置
$$
          K_t=1+\big(E[|m_2|_{\mathcal H}^4\mid\mathcal F_t]\big)^{1/4}.
$$
则在几乎处处的时间及样本上，对全部单位方向 $g$ 都有
$$
       \|S(g)\|_{L^4(\cdot\mid\mathcal F_t)}\le C K_t,\qquad
       \Pr\{\sup_{0\le t\le1} K_t>L^3\}\le e^{-2L}                 \tag{5}
$$
对充分大 $L$ 成立。确实 $(Y_2(g)-Y_t(g))/(2-t)$ 与 $S(g)$ 的差为独立于 $\mathcal F_t$ 的有界方差高斯。与该增量预测比较及条件 Jensen 得 $S(g)-m_2(g)$ 在给定 $\mathcal F_t$ 后的四阶范数至多绝对常数。对可数稠密线性空间同时使用，按条件四阶范数连续延拓，即得第一项。第二项对 (4) 取 $p\asymp L$ 用 Doob 和 Markov 不等式。对任一隐变量事件都由 Hölder 得
$$
                    \lambda_t\le C K_t^2\sqrt{b(p_t)} .            \tag{6}
$$
用 $A$ 或其补集较小的一侧，估计 $|r_t\cdot g|$ 为 $C K_t\min(p_t,1-p_t)^{3/4}$ 即可。

说明 (2) 在整表上仍成立。取可数正交基，把前 $n$ 个观测组成过滤 $\mathcal F_t^n$，对固定标签取 $p^n,r^n,m^n$。各有限坐标在每个固定 $t$ 的预测趋于全表预测。$m^n$ 是 $m$ 的条件平均在前 $n$ 个坐标的投影，故在时间乘概率的二阶空间中收敛。由 (4) 也有全部固定高阶界。对 $r^n$，先看 $\mathbf1_A S$ 的预测，整表对应向量由 (5) 有二阶上界。其有限表版本仍是同一条件平均再投影，减去 $p^n m^n$ 即得 $r^n\to r$ 的二阶收敛。全表创新 $W=Y-\int m_t\,dt$ 是柱布朗运动，每个有限维投影都是相应二次变差的连续鞅。把有限版 (2) 改写到 $W$ 时的漂移误差由 $E\int |r^n||m^n-m|dt$ 上盖，趋于零，随机积分也在二阶收敛。这得到连续版 (2)。停时选择可先取历史的有限分箱决定标签，有限多事件分别用 (2)；一般只要求选择为历史和隐变量共同可测的指标，用乘积可测简单函数在真实联合律中逼近，条件鞅极大不等式及等距给所取时段上的极限。系数以各个固定信号坐标的条件期望识别。

## 全部概率区间的代价

允许每段同时取固定 $k$ 枚标签，编号 $1\le i\le k$，记号加下标 $i$。不用的槽可给空事件。给定一个计划，它在至多 $m$ 个顺次停时段中按各自起点资料选取标签。定义
$$
  T=\int_0^1\sum_i\lambda_{i,t}\,dt,\qquad
  R=\int_0^1\sum_{i<j}|D_{i,t}\cdot D_{j,t}|\,dt,\qquad
  \mu_*=\frac1T\int_0^1\sum_i\lambda_{i,t}\delta_{p_{i,t}}\,dt .
$$
$T=0$ 时 $\mu_*$ 可任取。$R$ 可为无穷，单枚情形 $R=0$。两枚标签若在每个时刻的均值差方向正交，则没有相应代价。

令 $\beta(dp)=6p(1-p)\,dp$。对任一连续函数 $h$ 和 $\varepsilon>0$，存在 $c>0$ 使下式成立。取 $\log L=o(u)$、$u=o(L)$，允许 $m\log L=o(u)$。在至多 $e^{o(u)}$ 套预先列出的计划中任选，则
$$
 \boxed{\begin{aligned}
  &\Pr\{\exists\text{计划}:\ T\ge(1+c)u,\ R\le c^2u\}
                                                  \le e^{-(1+c/2)u},\\
  &\Pr\{\exists\text{计划}:\ T\ge(1-c)u,\ R\le c^2u,\,
             |\mu_*h-\beta h|\ge\varepsilon\}
                                                  \le e^{-(1+c/2)u}.
 \end{aligned}}                                                     \tag{7}
$$
常数 $c$ 可依赖 $h,\varepsilon,k$，不依赖计划。故这里的必要占据分布是以预测均值方差的**贡献**作权，并非均匀时间下的分布。

给定实多项式 $g$，记
$$
      \mathcal Lg=(1-2p)g'+\tfrac12 b g'',\qquad
      f(p)=b(p)e^{g(p)}+\alpha,\qquad \alpha=L^{-20}.
$$
直接求导，
$$
     -\frac{b f''}{2f}
         =\frac{b e^g}{f}
                \left(1-\mathcal L g-\tfrac12 b(g')^2\right).      \tag{8}
$$
在单段上对 $F=\prod_i f(p_i)$ 用 Itô 公式。乘上以下积分的指数得到非负局部鞅，积分每一时刻的被积量为
$$
      \sum_i\lambda_i\frac{-b(p_i) f''(p_i)}{2 f(p_i)}
         -\sum_{i<j}
           \frac{f'(p_i)f'(p_j)}{f(p_i)f(p_j)}
                           \langle r_i,r_j\rangle .
$$
故全计划的这份指数的期望至多 $(C_g/\alpha)^{km}$，条件化各段时只用 $F$ 的上下界。第二项的时间积分绝对值至多 $C_g R$，因为 $|b f'/f|\le C_g$。在 (5) 好事件中，(8) 右边的第一因子换成一，绝对总误差至多
$$
               C_{g,k} L^6\sup_{0\le b\le1/4}
                           \frac{\sqrt b\,\alpha}{b+\alpha}
                        \le C_{g,k} L^{-4},
$$
由 (6) 得到。于是除去概率 $e^{-2L}$，要出现
$$
         T\left(1-\mu_* \mathcal Lg
                            -\tfrac12\mu_*[b(g')^2]\right)-C_g R
                                  \ge v
$$
的概率至多 $\exp(-v+O_{g,k}(1+m\log L))$。

取 $g=0$ 直接给 (7) 第一项。对第二项先在一致范数下把 $h$ 逼近到 $\varepsilon/8$ 以内的多项式 $h_0$。存在多项式 $q$ 使 $\mathcal Lq=h_0-\beta h_0$。确实 $\mathcal L=(2b)^{-1}(b^2\partial_p)'$，所以 $\beta$ 消去其像。它在单项式 $p^j$ 上的最高次系数为 $-j(j+3)/2$，故在有限次数空间中像恰是 $\beta$ 均值零的子空间。取 $g=\pm\lambda q$，$\lambda>0$ 充分小，若 $|\mu_*h-\beta h|\ge\varepsilon$，则两种符号中至少一个使括号至少为 $1+c_1$，$c_1>0$ 固定。取 $c$ 充分小吸收 $C_g c^2$、计划数和段数的费用，即得 (7)。

## 与必要尾的关系

记 $V_4=\int_0^1\Lambda_4(C_t)\,dt$，$\Lambda_4$ 为前四个特征值之和。若磁场不共形，则[完整白表的必要尾 (1)](../sampling/continuum.md#结论)给 $\Pr\{V_4\ge u\}\ge e^{-(1+o(1))u}$。对 (7) 的任一族计划，条件于 $V_4\ge u$ 时，以趋于一的概率，所有 $T\ge(1-c)u$ 且 $R\le c^2 u$ 的计划都满足
$$
                   T<(1+c)u,\qquad
                   |\mu_*h-\beta h|<\varepsilon .
$$
因此若每次大协方差都可由少数时段上的近正交二值均值差近乎全额解释，还必须允许这种特定的概率分布。特别在该覆盖下，不能只让两份可分标签以固定余量避开零和一。对单标签，(3) 还给舍弃靠近两端的时段以后的直接严格上尾。这里没有排除由其它方向、过多标签更换或上述占据分布产生的大协方差。
