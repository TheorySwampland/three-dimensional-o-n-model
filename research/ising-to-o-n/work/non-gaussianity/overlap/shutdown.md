# 四阶逐行保留同一份首达位置

**研究推导，待复核。** 将[高斯回归](ridge.md)的辅助精度逐项换成[剩余剂量](reserve.md)。可以在给定报告后的真实桥上要求四阶的**每一行**都在余下集合内很大，代价是四阶中扣去一份二次回归。该回归本身也只读取还保留的位置，并且各自变量的导数有逐行小量。

## 逐处精度与删变量

设 $q$ 是有限维有界实信号，$U$ 是另一有界实变量，$Z$ 为独立标准高斯，独立于自旋和报告噪声。在任意已有报告下给每枚坐标一份精度 $v_i\ge0$，置
$$
        y_i=\sqrt{v_i}q_i+Z_i,\qquad
    p(y)=\Pi_j U,\quad r=U-p,\quad P=\mathbb E_s p^2.
$$
$\mathbb E_s$ 读真实报告，$\Pi_j$ 投影至 $y$ 的次数至多 $j$ 的多项式，$j\ge1$。$y$ 只在回归中使用，$Z$ 从未向试验报告。$v_i=0$ 的坐标在 $p$ 中不出现，这是因为此时它是独立噪声，直接积分只会改善估计。

当 $v_i>0$ 时记
$$
    D_i=\mathbb E_s|\partial_i p|^2,\qquad
    T_i=\|(\Pi_j-\Pi_{j-1})(r q_i)\|_{2,s}^2 .
$$
此节的 $T_i$ 只表示投影费用。若实际报告 $dY_i=\sqrt{\lambda_i}\,q_i ds+dB_i$，在各段中 $dv_i=-\lambda_i ds$ 且只在正精度处允许 $\lambda_i>0$，则
$$
  \boxed{\begin{aligned}
         \|\Pi_{j-1}(r q_i)\|_{2,s}^2&=D_i/v_i,\\
          \operatorname{drift}(P)&=\sum_i\lambda_i T_i\,ds,\\
          T_i&\le\frac1{j!\,v_i}
                \|\kappa_s(r,y_i,\underbrace{y,\ldots,y}_j)\|^2 .
  \end{aligned}}                                                     \tag{1}
$$
最后一个范数按有序实坐标取平方和。

这是[分部积分与漂移 (1)–(2)](ridge.md#有限维的分解)的逐坐标形式。具体说，$r q_i$ 在低次空间的投影正好是 $\partial_i p/\sqrt{v_i}$，在恰好第 $j$ 次的正交部分投影时则可以将 $q_i$ 换成 $y_i/\sqrt{v_i}$。第 $j$ 次 Gram 在对称张量上至少为 $j!I$，由 $Z$ 的最高次 Hermite 部分即可。对 $v_i$ 单独求导时，先改用 $q_i+Z_i/\sqrt{v_i}$ 作为该坐标，投影空间不变，[热核微分](ridge.md#有限维的分解)给 $\partial P/\partial v_i=D_i/v_i$。因此低次漂移完全抵消。

若在一个决策时刻将一批坐标 $E$ 的精度改为零，回归费用 $P$ 的下降至少为
$$
                        \frac1j\sum_{i\in E} D_i                       \tag{2}
$$
其中 $D_i$ 在删除以前计算。事实上给定真实报告，删去这些变量后新的投影 $p_-$ 可以用原坐标的剩余部分表示，下降等于 $\mathbb E_s|p-p_-|^2$。给定 $q$ 及其余噪声后只对 $Z_E$ 作 Hermite 展开，$\sum_{i\in E}|\partial_i p|^2$ 的均值至多是 $j$ 倍的 $p-p_-$ 的均方。再平均便是 (2)。

## 一份终时报告

取[穿带回归](regression.md#试验)的三维零场最近邻、固定有限 $N\ge3$、偶周期磁化率端点的周期极限态。假设 W，在 $3/2<\rho<2$ 的宽二荷纪录上有多质量，即对该文非负镜像单层窗 $\mathcal B>\mathcal L$。取 $U=(U^++U^-)/2$，$d/R\to0$，$A=td\to\infty$，$t\log R\to0$。此处 $t$ 仍为每点的预算。以下也可改用[消矩的带外窗](cheap.md#试验和结论)及其对 $t,d,r$ 的相应限制。

在[逐处剂量试验](reserve.md#每个位置何时读何时删)中使用 $j=1$ 或 $2$，试验前固定。仍用位置指标 $i$，$v_i$ 同色同步，$D_i,T_i$ 在 (1) 按同位置全部颜色求和。$\mu_s$ 为留盒未接场桥，$B_i(s)$ 为该文在首达位置计入的真实占时强度，$\nu$ 为归一化终时桥。$D$ 为保留集合。取 $0<\epsilon\le1$，$1\le h\le A$。在逐次决策中使用以下两项规则，其余不变。

* 把因高二点删去的条件换成 $D_i\ge (h/d) B_i$，并在每次删点时将所删坐标的 $v_i$ 置零。$D_i$ 在这批删点以前计算。
* 在余下各点检查 $T_i<\delta B_i$，存在这种点就按编号只读第一个，不存在则结束。

这里 $\delta>0$ 为充分小固定常数。存在有统一正概率的事件，在其上终时质量 $c\le\|\mu_\tau\|\le C$、各处实场不越一，且
$$
 \boxed{\begin{aligned}
       \int\sum_{k=-d}^d\mathbf1_{\{I_k^\gamma\notin D\}}\,d\nu
                                    &\le C d(\epsilon+h^{-1}),\\
          t/2\le v_i\le t,\qquad B_i\ge\epsilon/R^2
                                    &\qquad(i\in D),\\
      \sum_a\|\Pi_{j-1}(r q_{i,a})\|_{2,\tau}^2
           &\le(2h/A) B_i,\qquad T_i\ge\delta B_i\qquad(i\in D).
 \end{aligned}}                                                      \tag{3}
$$
各式只用同一份终时报告，末行的投影只在 $D$ 上计算。特别若 $h\to\infty,\ h=o(A)$，在大多数首达位置上，$r q_{i,a}$ 对低次投影的平方和比恰好第 $j$ 次的平方和小一个趋零因子。对真点以外的其余保留行也同时有这个结论。

若用原自旋单位，写 $q'_i=q_i+Z_i/\sqrt{v_i}$，只取 $i\in D$，(1)、(3) 立即给
$$
    \boxed{\qquad
       t^j\sum_a
         \|\kappa_\tau(r,q'_{i,a},\underbrace{q',\ldots,q'}_j)\|^2
                         \ge j!\,\delta B_i\qquad(i\in D).
             \qquad}                                                \tag{4}
$$
$D$ 以外的噪声独立，累积量不含它们。$j=2$ 即同一集合内的四阶逐行下界。终时各 $v_i$ 可以不同。

### 保留费用

由初始反号对称和[整条薄带投影](../schur/strip.md#结论)，起始回归平方上极限至多 $\mathcal L$。只读 $i$ 时 (1) 给出回归费用的漂移率 $T_i$。以 $J$ 表删点总下降量，依[剂量积分与网格](reserve.md#支付高二点处的删点)，
$$
       \mathbb E[P(\tau)+J]
            \le P(0-)+\delta\|\mu_0\|+o(1).
$$
在各个决策段内，正精度在紧区 $[t/2,t]$，用固定 $R$ 下各后验 Gram 的连续性和[网格逼近](regression.md#证明)即可。$P(\tau)\ge|\mathbb E_\tau U|^2$，故仍有[真实质量下界](regression.md#同时保留一份穿带流)。高响应处由 (2) 给出
$$
             \sum_{i\text{ 由高响应删去}}B_i(\tau_i)
                        \le (jd/h)J ,
$$
$\tau_i$ 是对应的删时。像[首达超鞅取样](reserve.md#有多少真点被删)那样估计这些位置的终时首达概率，即得 (3)。成功条件下的路径边缘仍由 $C\mu_0$ 支配。

若用消矩带外窗，可由[带外初值](outside.md#消掉法向导数)在 $v_i=t$ 时直接得 $P(0-)\le t\sum_i |\operatorname{Cov}_0(U,q_i)|^2=o(1)$，因为一次回归协方差阵至少为 $I$，初始二次回归与一次相同。于是允许同时要求 $P(\tau)\le C\delta$，不改变统一正概率。这一推导仍需控制四阶中二次回归的贡献。若要外腿在给定报告后仍是线性磁窗，可用[同一集合的总平方](survivor.md#试验)，其中逐行结论保留了额外的协方差项。
