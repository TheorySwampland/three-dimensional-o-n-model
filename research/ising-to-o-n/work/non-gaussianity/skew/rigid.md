# 固定时间轴的锥报告会保留同窗的整个转动对称

**有限图推导，待复核。** [原图终时比较](terminal.md)只问一个平均协方差。下文限制一种候选证明，即把报告拆成带同一根时间轴的 [Lee–Yang 锥](../../continuity/cone-source.md#实铁磁图)后验。若不引入横轴的一次条件均值，这种报告连同窗磁向量的方向都不能读。若另加一次报告来实现，所需的条件均值平方有下界。两条结论都不依赖高斯反设。

## 一根时间轴

设 $\mu$ 为有限个球面自旋的共同 $O(N)$ 不变律，$N\ge2$，$\mathcal H$ 为含任意外部随机数的资料。固定非负窗 $f$，写 $\mathbf M_f=(X,V)$，$X$ 是预先给定的实时间轴，$V\in\mathbb R^{N-1}$。假设给定 $\mathcal H$ 后，对实 $|y|<1$，
$$
                 F_y(t)=\mathbb E[e^{t(-\mathrm i X+y\cdot V)}
                                      \mid\mathcal H]                 \tag{1}
$$
有实根实系数多项式紧一致逼近。这里的同一轴指对不同报告结果仍保留原来的 $X$。只需对一个可数稠密集的 $y$ 有此条件。锥稳定逼近沿 $x_{i0}=t f_i,\ x_i'=t f_i y$ 特化即可得到 (1)，某些 $f_i=0$ 时可从严格正方向逼近。

置 $m=\mathbb E[V\mid\mathcal H]$。有
$$
 \begin{aligned}
    &\mathbb E[X\mid\mathcal H]=0,\qquad
                 \mathbb E[XV\mid\mathcal H]=0,\\
    &\operatorname{Cov}(V\mid\mathcal H)
                   \preceq \mathbb E[X^2\mid\mathcal H] I_{N-1}.
 \end{aligned}                                                       \tag{2}
$$
特别，对任意统一预定的横轴 $Y=u\cdot V,\ |u|=1$，
$$
       \left\|\mathbb E[X^2-Y^2\mid\mathcal H]\right\|_1
                        \le 2\mathbb E\big[\mathbb E[Y\mid\mathcal H]^2\big].
                                                                    \tag{3}
$$
确实一二阶系数均实，给出第一行。对常数项一的实根实多项式 $P(t)=\prod_\nu(1+\lambda_\nu t)$ 有
$P'(0)^2-P''(0)=\sum_\nu\lambda_\nu^2\ge0$。
逼近后用于 (1)，令 $y$ 趋近单位球便得第二行。因原图 $\mathbb E[X^2-Y^2]=0$，条件差的负部至多是条件均值平方，得到 (3)。

## 条件磁向量

若 $m=0$ 几乎处处成立，则 $\mathbf M_f$ 给定 $\mathcal H$ 后仍有 $O(N)$ 不变律。特别单点窗时，该点自旋独立于这份资料。

确实 (2) 第二行之差为半正定而均值零，故后验二阶矩阵为 $\sigma^2 I_N$，其中 $\sigma^2=\mathbb E[X^2\mid\mathcal H]$。对上述多项式 $P$，
$$
      |P(z)|\le\exp\left(\operatorname{Re}z\sum_\nu\lambda_\nu+
                               |z|^2\sum_\nu\lambda_\nu^2/2\right).
$$
这是逐个因子用 $1+h\le e^h$。于是
$|F_y(z)|\le \exp(|z|^2\sigma^2(1-|y|^2)/2)$。
若 $\sigma=0$ 结论显然。否则用半径 $(\sigma\sqrt{1-|y|^2})^{-1}$ 的 Cauchy 界，得
$$
     \left|\mathbb E[(-\mathrm i X+y\cdot V)^j\mid\mathcal H]\right|
                    \le C_j \sigma^j(1-|y|^2)^{j/2}.
$$
以上在同一满概率事件上可先对可数方向作，再由连续性恢复。固定任意单位向量 $u$，取 $y=r u$。左边模号内为至多 $j$ 次多项式，在 $\pm1$ 都至少有 $\lceil j/2\rceil$ 重根。故奇次全零，$j=2k$ 时等于
$$
                    (-1)^k \mathbb E[X^{2k}\mid\mathcal H](1-r^2)^k .
$$
按多项式恒等式取复数 $r$，再用齐次性得到每个实向量 $\zeta$ 上
$$
     \mathbb E[(\zeta\cdot \mathbf M_f)^{2k}\mid\mathcal H]
                         =|\zeta|^{2k}\mathbb E[X^{2k}\mid\mathcal H] ,
$$
且奇次均为零。有限图有界支撑，矩决定分布，得证。此处只论同窗，不把它延伸到任意多窗联合条件律。

## 细化确定剂量的代价

取[原图终时条件](terminal.md#原图与终时条件)的 $X=X_f,\ Y=Y_f$ 及假设。为免与横轴向量混淆，把高斯报告改记为
$$
    O_i=\sqrt{\tau/\mathcal Y}\,q_i+\xi_i,\qquad i\in I.
$$
令 $\mathcal H$ 含全体 $O_i$，允许新增任意资料。假设 (1) 成立。则在所用纪录上对所有充分大的固定 $n$，
$$
       \boxed{\qquad
           \mathbb E\big[\mathbb E[Y\mid\mathcal H]^2\big]
                      \ \ge\ c\sqrt{\tau n^{-a}} ,
             \qquad a=1/2,\quad \tau=n^{-2}.
                 \qquad}                                            \tag{4}
$$
常数可依赖分量数和几何。这里不需要逐层报告的动态估计。先送热力学极限时，(2) 与 (3) 也可仅在有限图使用，再用下面的有界测试取极限。

事实上令
$$
      T=X^2-Y^2,\qquad
      L=(|I|\mathcal Y)^{-1/2}\sum_{i\in I}q_i,\qquad
      B=|I|^{-1/2}\sum_{i\in I} O_i .
$$
由[零场响应 (1)](terminal.md#原图与终时条件)，
$\mathbb E[TL]\ge c n^{-a/2}$。
又 $\|L\|_4\le C$ 由[线性矩 (1)](../slow/axisbound.md#结论)，$\|T\|_2\le C$ 由磁矩上界。于是
$$
 \begin{aligned}
      \mathbb E[T\sin B]
        &=e^{-1/2}\mathbb E[T\sin(\sqrt\tau L)]\\
        &\ge e^{-1/2}\sqrt\tau\,\mathbb E[TL]-C\tau
                         \ge c'\sqrt{\tau n^{-a}} .
 \end{aligned}
$$
第二行用 $|\sin x-x|\le Cx^2$ 及 Cauchy。因 $|\sin B|\le1$ 且测试已知，(3) 给出 (4)。

原报告本身保持各轴的整体翻号，故横轴条件均值为零，直接与 (4) 冲突。若加辅助报告来取得逐份的锥条件，则即使只问同一枚磁窗，也要付 (4) 的代价。该量大于[终时所需的误差尺度](terminal.md#原图与终时条件) $\tau n^{-a}$。这没有排除利用辅助量之间的精确抵消，亦不涉及时间轴可随报告改变的逼近。
