# 用平移副本保留球质量窗的一次质量

**研究推导，待复核。** 沿用[格点球质量窗](thin.md#结论)的三维零场、临界周期态、W、宽二荷纪录和 $Y,K,S_R,d_R,n,\mu,\eta$。本页固定有限整数 $N\ge3$。给定内紧集以及 $3\rho/2<\sigma\le3$。

## 结论

对该内紧集上的任意非负格点密度 $f$，有
$$
      \boxed{\qquad
                 d_R(f)\lesssim\eta^4[f]_\sigma^3\int f\,d\mu .
                 \qquad}                                           \tag{1}
$$
常数不随总质量变化。尤其当 $f$ 的实际测度是稀疏集上的球质量窗，其下至单格的尖峰也包括在内。

## 亏损超可加

对任意非负窗 $f,g$，令
$$
     R_1=S_R(f,f;f,g),\quad R_2=S_R(g,g;f,g),
        \quad M=S_R(f,f;g,g),\quad U=S_R(f,g;f,g).
$$
由[两对正性](../traceaxis/exchange.md#正交亏损的符号)，前三项非负，$|U|\le\sqrt{R_1R_2}$。故
$$
 \begin{aligned}
      d_R(f+g)
        &=d_R(f)+d_R(g)+4R_1+4R_2+2M+4U\\
        &\ge d_R(f)+d_R(g)+2R_1+2R_2+2M .                           \tag{2}
 \end{aligned}
$$
这里即便 $U$ 没有确定的符号，也可合并任意多个副本。各副本支撑无须互离。

## 同时控制所有格球

归一 $[f]_\sigma=1$，置 $m=\int f\,d\mu$，设 $0<m<1$，其它情况直接用[四窗界](thin.md#结论)。取 $\sigma'$ 满足 $3\rho/2<\sigma'<\sigma$。在足够小的固定宏观立方体中，格点等概率独立抽取 $L=\lceil 1/m\rceil$ 份平移量 $z_\ell$，使每次移动后仍在原盒。置
$$
                         w=\sum_{\ell=1}^L f(\,\cdot-z_\ell).
$$
有一份选择使 $[w]_{\sigma'}\lesssim1$，常数与 $m$ 及格距无关。

事实上取格距以上的二进尺度 $s\le1$，在每个尺度只须检验 $O(s^{-3})$ 个半径 $C s$ 的格球，取网格中心并把半径放大即可。对任一这样的球 $B$，每个副本的贡献 $Y_\ell$ 至多 $C_1 s^\sigma$。有
$$
        \mathbb E Y_\ell\lesssim s^3 m,\qquad
                   \sum_\ell\mathbb E Y_\ell\lesssim s^3 .
$$
因为平移量落到使指定一点进入 $B$ 的集合内的概率至多 $C s^3$。在 $[0,1]$ 用 $e^t\le1+(e-1)t$，独立性给
$$
    \Pr\left(\sum_\ell Y_\ell>T s^{\sigma'}\right)
                 \le\exp\left[-(T/C_1)s^{\sigma'-\sigma}
                                         +C_2 s^{3-\sigma}\right].
$$
故固定 $T$ 充分大即可使所有尺度及网格中心的例外概率总和小于一。大于一的尺度只用总质量 $Lm\le2$。

用[球质量窗 (1)](thin.md#结论)于这份 $w$ 和指数 $\sigma'$，再用 (2) 及原场的平移不变性，
$$
                 L\,d_R(f)\le d_R(w)\lesssim\eta^4 .
$$
整个比较在原盒主窗单位下作，平移窗时没有重新归一磁列。恢复 $[f]_\sigma$ 即得 (1)。
