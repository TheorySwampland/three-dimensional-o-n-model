# 后方两簇合并与角流预测

采用[向前的截面记录](../cluster.md#向前的记录)及[双轴场](../hodge.md#两个不同平面的整体旋转)。左侧 $T$ 轴场为 $bL$，右侧 $U$ 轴场为 $bR$，$b>0$，$Y$ 无场。记 $F=L\cdot Y$，$\Phi_k=\mathbb E[F\mid\mathcal F_k]$，$x_k=\mathbb E\Phi_k^2$。$J_l$ 表示把第 $l$ 层严格右边同时在 $T,Y$ 平面旋转的角流，取角速度 $D Y_i=T_i,\ D T_i=-Y_i$。以下 $k,l$ 均在两端场之间，$l\ge k$。所有结论先在有限柱上陈述。

## 闭边处的插入

沿用 $T_i=\sigma_i r_i$，$r_i=|T_i|$。令 $\omega$ 是 $T$ 轴的 Edwards–Sokal 开边集，$o$ 为其左端鬼点，$\chi_i=\mathbf1_{\{i\leftrightarrow o\}}$。在 $k$ 层及其右侧的子图上，$\omega$ 把 $k$ 层各点分成若干块，每块对应一个接触 $k$ 层的右簇。

给定 $\mathcal F_k$ 时，$\Phi_k$ 只依赖 $k$ 层上已读出的自旋资料，$T$ 右簇在该层诱导的划分，以及全图的 $U$ 开边。确实，固定这些记录后对 $\sigma$ 求和，左侧的符号和只须强制同一块的边界符号相等。右侧其余因子在条件期望的分子分母中相消。即使把右侧的 $U$ 开边全部给定，以上论证也不变。

对右侧普通边 $e=ij$，令 $\Delta_e\Phi_k$ 为其余记录固定时强制 $e$ 开与关的预测差，开减关。记
$$
       t_i=\mathbf1_{\{\text{层号}(i)>l\}},\qquad
       D_e(l)=t_i r_jY_i+t_j r_iY_j .
$$
每边只计一次。有
$$
 \boxed{\quad
   \mathbb E[J_l\Phi_k]=
      \sum_{e=ij} J_{ij}\mathbb E\!\left[
       \mathbf1_{\{e\notin\omega\}}(\chi_i+\chi_j)
                              D_e(l)\Delta_e\Phi_k\right] .
 \quad}                                                              \tag{1}
$$
其中只计 $k$ 层及其右侧子图内的边。若闭边时两端在该子图中已连通，或任一端的右簇没有接触 $k$ 层，则 $\Delta_e\Phi_k=0$。

为证 (1)，先给定真实自旋，平均右侧的 $T$ 开边。分部积分给 $\mathbb E[J_l\Phi_k]$ 等于旋转这一平均函数的导数的负期望。转动不改变 $k$ 层的资料和 $U$ 开边的条件概率，预测函数中所有剩余的角度依赖都经过 $T$ 开边。边开概率为
$$
      \mathbf1_{\{\sigma_i=\sigma_j\}}p_e,\qquad
                  p_e=1-e^{-2J_{ij}r_i r_j}.
$$
它在任一端 $T$ 坐标过零时连续，分片求导后取负号为
$$
    J_{ij}(1-p_e)(\sigma_i+\sigma_j)D_e(l).
$$
这里用了 $2\sigma_i\mathbf1_{\{\sigma_i=\sigma_j\}}=\sigma_i+\sigma_j$。有限图上旋转的开边概率为 Lipschitz 函数，且预测有界，故可以按各边分别求导。因两符号相反时其和为零，$1-p_e$ 可换成给定自旋时该边的关闭概率。再给定除 $T$ 符号之外的资料及开边，两个符号的条件均值为 $\chi_i,\chi_j$，即得 (1)。

另在 $Y$ 轴独立地按同样规则生成开边。式 (1) 中凡是 $Y_i$ 出现的项都可再乘
$$
      \mathbf1_{\{i\text{ 在 }k\text{ 层及其右侧由 }Y\text{ 开边接触 }k\text{ 层}\}} .
$$
因为如果该簇不触 $k$ 层，它就在整个图中与左侧隔开。单独翻转这个簇的 $Y$ 符号只使该项变号。$Y_j$ 项也有对应的限制。所以每一项都要求两条不同的 $T$ 右簇接触 $k$ 层，其中至少一条在整图上接鬼点，还要求一条 $Y$ 右簇接触 $k$ 层。这里不要求不同轴的路径顶点互斥。

## 只用单个簇的条件协方差

记 $m_i=\mathbb E[\sigma_i\mid\mathcal F_k]$，
$A_i=\operatorname{Cov}(F,\sigma_i\mid\mathcal F_k)$。两者在同一 $T$ 右簇上都为常数，在不接触 $k$ 层的右簇上都为零。给定 $\mathcal F_k$ 还可把 $\sigma_i$ 换成 $\chi_i$ 来计算这两个量。令上标 $-,+$ 分别表示固定 $e$ 关闭和开放，写 $q^-=\mathbb E^-[\sigma_i\sigma_j\mid\mathcal F_k]$。条件开边的相对权为条件闭边的
$$
              \frac{p_e}{1-p_e}\,\frac{1+q^-}{2}
$$
倍。因为由闭边改成开边，除固定因子外只增加 $\mathbf1_{\{\sigma_i=\sigma_j\}}$ 约束。故
$$
 \Delta_e\Phi_k=
       \frac{\operatorname{Cov}^-(F,\sigma_i\sigma_j\mid\mathcal F_k)}
                     {1+q^-},\qquad
 (m_i^-+m_j^-)\Delta_e\Phi_k=A_i^-+A_j^--(1+q^-)A_i^+ .              \tag{2}
$$
$q^-$ 也是闭边时两端在整图中的条件连通率，故非负。第二式直接把
$\sigma_i+\sigma_j=2\sigma_i\mathbf1_{\{\sigma_i=\sigma_j\}}$
代入条件均值与条件协方差的定义即可。

将 (2) 代入 (1)，开边项用 $A_i^+=A_j^+$，得到
$$
  \mathbb E[J_l\Phi_k]=
    \sum_{e=ij} J_{ij}\,
        \mathbb E\!\left[D_e(l)(A_i+A_j)
                   \left(1-\frac{\mathbf1_{\{e\in\omega\}}}{p_e}\right)\right].       \tag{3}
$$
零耦合边不计，其余边的 $p_e>0$ 几乎处处。分母无害，因为相应的条件开边概率至多为 $p_e$。需要注意括号内并非相对其余开边的中心化增量。

同一协方差还有只含第 $l$ 个截面边的读法。因 $\mathbb E[J_l F]=0$ 且 $J_l$ 在右侧符号上为线性，
$$
 \mathbb E[J_l\Phi_k]
    =-\sum_{e=ij} J_{ij}(t_i-t_j)\,
                   \mathbb E[r_i Y_j A_i-r_j Y_i A_j].              \tag{4}
$$
因此 (3) 能把只在截面上的读数换成后方全部开边的带符号和。

## 偏移一段距离后的必要条件

仍取[中段异常样本](../cluster.md#两个单侧划分给出的共同截面)中左侧预测满足 $x_k\ge c\gamma$ 的一个长为 $\asymp n$ 的区间。若得到的是右侧预测则镜像交换。取子区间 $I$ 长仍为 $\asymp n$，且各 $k\in I$ 及其后 $d+1$ 层均在该区间内。$d\ge0$ 是整数。有
$$
 \boxed{\quad
 \frac1{|I|}\sum_{k\in I}
       \left|\frac{\mathbb E[J_{k+d}\Phi_k]}{x_k}+b\right|
 \ \le\ C\sqrt{\frac{d+1}{b_n}}
                   + C\frac{d+1}{n}\log\frac{C n^8}{c\gamma}.
 \quad}                                                              \tag{5}
$$
事实上 $\Phi_k$ 在全开边投影的资料中可测。由[单截面方差](../cluster.md#单截面方差)和嵌套投影，
$$
 \left|\mathbb E[J_l\Phi_k]+b x_{l+1}\right|
    \le C\sqrt{\left(\sum_{i\in l}\mathbb E T_i\right)
                                      (x_k-x_{l+1})}.
$$
取 $l=k+d$，除以 $x_k$ 并用
$(x_k-x_{l+1})/x_k^2\le x_{l+1}^{-1}-x_k^{-1}$。求和再用 Cauchy，倒数差的总和至多 $(d+1)/(c\gamma)$，磁化总和至多 $C n^2\gamma/b_n$。把 $x_{l+1}/x_k$ 换回一的代价由对数差求和控制。这给出 (5)。

因此在任何 $d=o(b_n)$ 且 $d=o(n/\log n)$ 的尺度，(1) 中三组连通事件所支持的带符号项仍必须给出平均意义下的负主项。以上还未给这些项的充分上界。
