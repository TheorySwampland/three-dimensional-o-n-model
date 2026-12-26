# 让辅助预测同时保留可见局部读数

**研究推导，待复核。** 利用[可见单点混合响应](stripfield.md#有限图)逐次放入仿射权。常数只按读到的次数相加，可以重复使用同一点。应用于一处实际半径的微分，费用是该处的磁强度、局部实色响应和给定整数荷时的角计数。

## 任意局部乘积

沿用[含任意额外磁腿的有限图](stripfield.md#有限图)，$y$ 实，记 $\nu=\nu_y$。取开侧点 $x_1,\ldots,x_n$，每处选一可见方向 $u_j$，$|u_j|\le1$，置 $X_j=u_j\cdot V_{x_j}$。给定全部可见坐标，独立抽符号 $\sigma_j=\pm1$，使 $\mathbb E[\sigma_j\mid V]=X_j$。对符号表上的实函数 $b$，有
$$
   \boxed{\quad
   \frac{|\operatorname{Cov}_\nu(F,b(\sigma))|}{\|b\|_\infty}
       \le \frac1{2t}\sum_{j=1}^n
                  \sqrt{\nu(z_{x_j})\nu(\bar z_{x_j})}
       \le \frac n{2t} .
   \quad}                                                         \tag{1}
$$
取 $b=\prod_j \sigma_j$ 时左端就是 $|\operatorname{Cov}_\nu(F,\prod_j X_j)|$。仅在 $b$ 非零时写上述商。更一般地，可将 $b$ 当作其多仿射插值后代入各 $X_j$。

另有
$$
    \boxed{\qquad
       \operatorname{Var}_\nu(\mathbb E_\nu[F\mid\sigma])
                 \le\frac{n}{4t^2},\qquad
    |\operatorname{Cov}_\nu(F,b(\sigma))|
                 \le\frac{\sqrt n}{2t}\sqrt{\operatorname{Var}_\nu b}.
      \qquad}                                                      \tag{2}
$$
这一式还允许点与方向按已给的符号依次选择。

确实，给出前 $j$ 份符号后，条件律相对原律的权正比于
$$
            W_j=\prod_{l\le j}(1+\sigma_l X_l) .
$$
每份可见仿射权都允许用于[锥条带](stripfield.md#在源方向微分)的所有步骤。由[余轴的仿射因子](../../continuity/charge-face.md#余轴的仿射因子)，在[乘权闭包](../../longitudinal-zero/symbol.md#闭包)中每枚取一组独立辅助变量即可。各枚方向及系数可不同，绝对值为一时可先作严格小于一的逼近。每枚的辅助向量只平移一份空间方向，垂直于前两个坐标，所以仍有两荷次数的配平。角系数的逐项非负性由 $W_j\ge0$ 保留。

记给定前 $j$ 份符号的均值为 $\nu_j$，$M_j=\nu_j(F)$，$M_0=\nu(F)$。若 $D=\nu_{j-1}(X_j)$，则
$$
      M_j-M_{j-1}
          =\frac{\sigma_j\operatorname{Cov}_{\nu_{j-1}}(F,X_j)}
                         {1+\sigma_j D}.
$$
零分母的符号不出现。故增量绝对值的条件均值等于分子中协方差的绝对值，至多为
$\sqrt{\nu_{j-1}(z_{x_j})\nu_{j-1}(\bar z_{x_j})}/(2t)$。在固定点列和固定方向下对符号平均，根号内的两份比值分别有期望 $\nu(z_{x_j})$ 与 $\nu(\bar z_{x_j})$。这是因为 $W_{j-1}$ 对全部符号的等权平均为一。对两项用 Cauchy 再按增量求和，得到 (1)。

增量的条件二阶矩在 $|D|<1$ 时为
$$
           \frac{|\operatorname{Cov}_{\nu_{j-1}}(F,X_j)|^2}{1-D^2}
             \le\frac{\nu_{j-1}(|z_{x_j}|^2)}
                                {4t^2(1-D^2)}
             \le\frac1{4t^2}.
$$
最末步用 $|z_{x_j}|^2+X_j^2\le1$。$|D|=1$ 时增量为零。鞅增量正交即得 (2)。同证允许提前停读，右边的 $n$ 可换成平均读数。

## 一处平方半径的微分

开侧自旋改为实际自旋 $s_x=\sqrt{a_x}\,\hat s_x$，$\hat s$ 为单位球面，$0<a_x\le1$。$F$、磁源及各真实边权中的自旋都乘实际半径，$|a_x^{\rm test}|\le h_x$ 表示 $F$ 的可见系数包络，其中上标用于区别平方半径。这里只用原来的铁磁点积作用，无额外磁腿、实场或二次势。面端仍为单位半径。取 $y=0$，$m^t(s)=\nu(F)$，整数表 $s$ 与面可见坐标保持不变。写
$$
    L_x=\sqrt{\nu(z_x)\nu(\bar z_x)},\quad
    d_x=\sum_{w\sim x}J_{xw},\quad
    n_x=\mathbb E_\nu[\text{在 }x\text{ 出现的平面角腿总数}] .
$$
给面点 $w$ 置 $a_w=1,\ L_w=0$。$n_x$ 包括辅助源在此处的磁腿，按正的平面角展开给定表 $s$ 后取期望。则
$$
  \boxed{\quad
     2\left|\partial_{\log a_x}m^t(s)\right|
        \le h_x\sqrt{a_x}+\frac{n_x}{t}
         +\frac{N-2}{2t}
            \sum_{w\sim x}J_{xw}
                      (\sqrt{a_w} L_x+\sqrt{a_x} L_w).
       \quad}                                                       \tag{3}
$$
例如最后一项可放大到 $(N-2)d_x\sqrt{a_x}/t$，但保留两处的磁均值在其他权下可能更有用。

事实上直接微分 $F$ 给第一项。对接到 $x$ 的可见边，逐轴对单位球面坐标使用 (1) 的两次乘积，再乘 $\sqrt{a_x a_w}$，得到最后一项。面点的可见坐标已知，只需单点形式。剩下的微分对每个角腿各标出一次。如果是开侧边，标出后多乘一枚正磁腿和一枚负磁腿。如果是跨入面点的边，则在开侧多乘一枚磁腿，同时在面点处移荷一次。若是辅助源，则只多乘一枚磁腿。由[逐次添腿和移荷 (1)](stripfield.md#有限图)，这三种归一后的预测与原预测之差均至多 $1/t$。故微分后的角部分至多为 $n_x/t$。以上操作可先在单位方向上施加各处不同的真实边强、磁源及测试系数，全程仍满足锥比较的包络条件。

式 (3) 的 $n_x$ 不能直接以原图均匀的一星代价代替，这里已经给定全部面荷。若要沿真实前缀使用，还需控制随余图变化的这些角计数。
