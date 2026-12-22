# 非高斯四点有正的下对数密度

**研究推导，待复核。** 取[首越证明](../growth/README.md)的三维零场最近邻 XY，$\beta=\beta_\chi$，热力学极限为全格自由态。沿用该证明中的入盒估计及其依赖。这里加强所得尺度的频率，不假定不存在纯接触子列。令
$$
  Q_r=[-r,r]^3\cap\mathbb Z^3,\quad
  S_j=\sum_{x\in Q_{2^j}} e^{\mathrm i\theta_x},\quad
  d_j=1-\frac{\langle|S_j|^4\rangle}{2\langle|S_j|^2\rangle^2}.
$$

## 结论

有常数 $\epsilon,c>0$，使
$$
   \boxed{\qquad
        \liminf_{N\to\infty}
        \frac1N\#\{1\le j\le N:d_j\ge\epsilon\}\ \ge c .
   \qquad}                                                         \tag{1}
$$
同一指标集适用于任意固定单位自旋方向和四个非负非零实 Schwartz 测试 $f_i$。用[统一格点判据](../../os/gaussian.md#统一格点判据)中的同分量四阶累积量比 $D_a$，有
$$
   \liminf_{\substack{j\to\infty\\ d_j\ge\epsilon}}
             \inf_{1\le t\le2}
                  D_{t2^{-j}}(f_1,f_2,f_3,f_4)>0 .                 \tag{2}
$$
右侧的正下界允许依赖各测试。因而满足固定严格四点缺口的实格距集合在 $da/a$ 下也有正的下对数密度。这里仍容许任意长的例外区间。

## 取有增长的最外层

由 $0\le d_j\le1/2$，若 (1) 不成立，可取 $N\to\infty$ 使
$$
                          \sum_{j=0}^{N}d_j=o(N).
$$
用[局部化](prefix.md)的 $w_j,A_j$。对各个 $h$，前缀向后移 $h$ 格至多多出 $h/2$，故 $\sum_{j=0}^{N}w_j=o(N)$。存在 $\varepsilon_N\downarrow0$ 使
$$
                       \#\{j\le N:A_j>\varepsilon_N\}=o(N).        \tag{3}
$$
事实上从最大例外指标起，选一个使平均超过阈值的向内区间，删掉该段，再从剩余最大例外指标继续。所选区间不交且覆盖全部例外指标，故总长至多 $\sum_{j\le N}w_j/\varepsilon_N$。取阈值充分慢地趋零即可。

记 $X_r=\sum_{Q_r}G,\ x_j=\log_2 X_{2^j}$，$G$ 为点积二点。由[反射下界 (5)](../../os/reflection.md#所有尺度的幂次)取二次上界，及[滑动红外](../../infrared/scale.md)，
$$
       x_N\ge \tfrac43 N-O(1),\qquad
       0\le x_j-x_i\le 2(j-i)+C_0 \quad(i\le j).
$$
所以 $x_j-5j/4$ 的历史最高值到 $N$ 时至少增加 $N/12-O(1)$，每次增加量有固定上界。在 $[1,N]$ 中有正比例的 $5/4$ 纪录。由 (3) 可取这样的纪录 $n\ge c_1 N$ 且 $A_n\le\varepsilon_N$。以下只用到 $[0,n]$。特别 $R=2^n$ 有 $g_R\asymp X_R/R^3$，$g$ 是 $G$ 的轴值，且有固定倍率比较。这里无须原来的三半纪录靠近 $N$。

## 荷二盒和与最外层的上界

设 $Y_r=\sum_{x\in Q_r}\langle e^{2\mathrm i(\theta_x-\theta_0)}\rangle$。在上述前缀有
$$
                           \log_2 Y_R=o(n).                         \tag{4}
$$
否则沿子列有 $\log_2 Y_R\ge2\delta n$，某个 $\delta>0$。由荷二的位置比较，$Y_{2r}\lesssim Y_r$。因此 $\log_2 Y_{2^j}-\delta j$ 在 $[1,n]$ 有正比例的新纪录。这些纪录有 $Y_l/Y_{2^j}\le2^\delta(l/2^j)^\delta$ 于全部 $l\le2^j$。按[荷二判据的有限尺度式 (2)–(3)](../../large-charge/chargecriterion.md#有限尺度形式)，每个充分大的此类纪录均有 $d_j\ge c_\delta>0$，违反前缀总和 $o(n)$。这证明 (4)。

由[普通单臂平方和](../../xy-threshold/dormant/residence.md#盒和与检测)及位置比较，$P(Re_1)\lesssim R^{-3/2}Y_R^{1/2}$。在[局部化单臂比较 (2)](prefix.md#从任意内半径到选定大端)固定内端，$t_R=P(Re_1)/g_R$。任给 $\eta'>0$，有
$$
      1\lesssim_{\eta'} t_R R^{\eta'} (R^2/X_R)^{1/2}
          \lesssim R^{5/2+\eta'+o(1)}X_R^{-3/2}.
$$
故 $x_n\le (5/3+o(1))n$。本步没有把 (4) 外推到更大的截断。

## 先选区间再去掉例外

在 $[0,n]$ 用[两类区间的预算 (6)](../growth/budget.md#总代价)。其中要用的最外层条件是 $x_n\le(5/3+o(1))n$ 和有统一的固定倍率比较，$5/4$ 纪录亦是所用的 $1+\eta$ 纪录。其[余量计算](../growth/budget.md#总代价)对 $x_n$ 只用了上界，首越质量下界只用 $G$ 在 $R$ 的固定倍率壳可比。因而不必假设 $x_n/n$ 有三半的下界。

具体按[原参数次序](../growth/README.md#两个相反的总质量界)，将[短段损失](../returnmark/step.md#短段的规则和结论)的一半 $c_0/2$ 用作预算的单位代价，另一半支付短段的波形。令长段长度为 $k$，短段长度为 $k_0$。两者及短段后至长段前的预留距离都先固定，再送 $N$ 趋于无穷。先按原规则选全部区间，然后**整段略过**外端 $v$ 不满足 $A_v\le\varepsilon_N$ 的区间，只留终点格胞的普通细分。被略过的区间至多 $o(n)$ 个，每个预算的绝对值至多 $O(k+k_0)$。原有区间不交性和预留距离均保持。剩余预算因此至少为
$$
                 x_n-n+c_* n-o(n),\qquad c_*>0 .
$$
这里先取 $k$ 充分大，使长段各波的总费用至多 $c_*n/2$，再估计 $o(n)$。

给实际保留的所有段用[同一高度](../growth/height.md)和[有空档的入步](../growth/stop.md)。由[两类估计的局部化](prefix.md#两类首越段的应用)，所有保留段都可使用相应的代价，允许首尾固定个数的段只以保留率至多一计。略去段数不固定时，向上追溯按实际保留的段数进行，空档不付质量损失。以 $n_0$ 表剩余短段数，得
$$
 \begin{aligned}
 -\log_2(P_{\rm out}/P_{\rm in})
            &\ge x_n-n+c_*n+(c_0/2)n_0-o(n),\\
 -\log_2(P_{\rm out}/P_{\rm in})
            &\le x_n-n+(c_*/2)n+(c_0/2)n_0+O(1).
 \end{aligned}
$$
第二行是[首越 (4)](../growth/height.md#一项筛选)，其中短段的波形费用 $O(k_0^{-2})$ 事先选到小于 $c_0/2$。矛盾证明 (1)。

## 同一指标集上的全部固定测试

当 $d_j\ge\epsilon$，以非负光滑紧支窗覆盖 $[-1,1]^3$，使其上权重至少一。按逐项非负的复四点亏损和 $\langle |S_j|^2\rangle\asymp2^{3j}X_{2^j}$，这个窗在[磁场单位](../growth/README.md#命题)下的负四阶累积量有统一正下界。因此任一场聚点都非高斯。若 (2) 不成立，取违反列并使 $t\to t_*\in[1,2]$ 及格距 $2^{-j}$ 的向量场共同收敛。比值对正单位不变，所以在 $2^{-j}$ 上将测试换为 $f_i(t\,\cdot)$。这些测试在 Schwartz 拓扑收敛，[场紧性及矩界](../../os/field.md)给出相应的矩收敛。极限比值由[四阶判别](../../os/gaussian.md#判别)严格为正，矛盾。由此同一组指标上的任一极限在分离四点已有非高斯检验，包含相应的 Wightman 重构。
