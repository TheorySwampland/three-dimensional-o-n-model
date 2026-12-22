# 先用弱端点预测，再按实际时间支付创新

**研究推导，待复核。** 用[逐批对偶](clock.md)的有限图、全横色 $Y$、$r_i,I_i$ 及 $\delta$。取 $f>0$，$D$ 为任一点集，依同一时钟持续在 $D$ 上读 $O_i(t)=tY_i+W_i(t)$。帽号表示给定截至 $t$ 的报告，记
$$
        r_i(t)=\widehat r_i,\qquad
             J_i(t)=\widehat I_i,\qquad y_i(t)=\widehat{r_iY_i}/r_i(t).
$$
最后一项是一条从 $i$ 到 $f$ 的普通桥偏置后的预测。定义
$$
    A_i(s)=\mathbb E[r_i y_i(s)^2],\qquad
    V_i(t;s)=\mathbb E\left[
            \frac{r_i(t)^2}{J_i(t)}(y_i(t)-y_i(s))^2\right]
          \quad(t\ge s).
$$
所有量都只用原图、一次报告或两个嵌套报告的物理矩。时间变量的下标写成括号，与真实 $Y$ 下的条件量区分。

## 各自截断

对每个点可独立选确定的 $0<s_i<\infty$。设
$$
              D_i(s)=\frac{A_i(s)}{f_i}
                               +\int_s^\infty V_i(t;s)\frac{dt}{t^2}.
$$
则
$$
       \boxed{\qquad \sum_{i\in D}
                  \frac{(\mathbb E I_i)^2}{D_i(s_i)}
                                    \le N^2\delta .\qquad}          \tag{1}
$$
截断之前的时段只用端点预测的二阶范数，后段只看预测增量。也可将 $D_i(s_i)$ 换成各自对 $s_i$ 的下确界。

证明时先固定 $s_i$，把 $Y_i$ 分为 $y_i(s_i)$ 和余项。在 $t\ge s_i$ 写
$$
             M_i(t)=\frac{r_i(t)}{J_i(t)}(y_i(t)-y_i(s_i)).
$$
在原概率按 $I_i/\mathbb E I_i$ 倾斜后，$M_i(t)$ 是二阶鞅。具体地，把 $r_i(Y_i-y_i(s_i))/I_i$ 记成 $M_i(\infty+)$，它是在最后另给出全部真实横色后的值。有限时刻的 $M_i(t)$ 恰好是这个变量的条件期望，而且 $r_i^2/I_i$ 在每份固定图有界。后一点可再给定 $X,Z$ 平面以外的坐标，用[角图上的路比较 (2)](../../saturation/newton/dual.md#有限图上的可积性)和 Jensen。不能把 $M_i(\infty+)$ 直接换成只观测 $D$ 时的鞅极限，它还可依赖盒外真实横色。

取包含所有 $s_i$ 的确定加细分割，首批终时为 $\min s_i$，$t_k$ 是各批的累计精度。先组成增量表
$$
       H_{ki}=w_i I_i\,\mathbf1_{\{t_k\ge s_i\}}
                         (M_i(t_{k+1})-M_i(t_k)).
$$
最后一个 $t_{k+1}$ 改用 $\infty+$。条件均值为零，因 $M_i$ 在 $I_i$ 偏置下是鞅。求和以后剩下 $w_i r_i y_i(s_i)$。只用接地导纳支付，端项即 $\sum_i w_i^2 A_i(s_i)/f_i$。下面说明这些差在[对偶式 (1)](clock.md#在每一批减去不可预测的部分)中如何分摊。

对每一段 $(t_k,t_{k+1}]$ 的差，用前 $k$ 批的全部精度。具体将上面写出的 $H_{ki}$ 按比例 $(t_l-t_{l-1})/t_k$ 放入第 $l$ 批，$l\le k$，$t_0=0$。每份在该批报告以后仍有零均值。给定一个 $l$，不同 $k$ 的差在按 $I_i$ 偏置后的二阶空间正交，因此求和后的总费用为
$$
    \sum_i w_i^2\sum_{k:t_k\ge s_i}
       \frac{\mathbb E I_i(M_i(t_{k+1})-M_i(t_k))^2}{t_k}.
$$
这里 $\mathbb E I_i(\cdots)^2$ 指整个乘积的期望。令分割的相邻倍率趋一、最后时刻趋无穷。最后一段即使有额外的真实横色，也因分母趋无穷而消失。余项趋于
$$
       \sum_i w_i^2\int_{s_i}^\infty\frac{dV_i(t;s_i)}{t}
                  =\sum_i w_i^2\int_{s_i}^\infty
                                      V_i(t;s_i)\frac{dt}{t^2},
$$
用 $V_i(s_i;s_i)=0$ 和二阶有界性。取 $w_i=\mathbb E I_i/D_i(s_i)$ 得 (1)。

## 更一般的末端项

可把 $y_i(s_i)$ 换成任意平方可积的 $u_i$，只要求
$$
            \mathbb E[r_i(Y_i-u_i)\mid\mathcal F_{s_i}]=0 .
$$
例如 $u_i$ 可含全部真实横色。此时 $M_i(t)$ 换成 $\widehat{r_i(Y_i-u_i)}/J_i(t)$，$V_i(t;s_i)=\mathbb E[I_i M_i(t)^2]$。不把空间矩阵放大到对角阵，还能把 $\sum_i w_i^2 A_i/f_i$ 换成
$\mathbb E[(wru)^\top L^{-1}(wru)]$，其中 $wru$ 取逐点乘积。即
$$
  \frac{(\sum_i w_i\,\mathbb E I_i)^2}{N^2}
    \le \delta\left[
           \mathbb E (wru)^\top L^{-1}(wru)
             +\sum_{i\in D}w_i^2\int_{s_i}^\infty
                  \mathbb E\frac{|\widehat{r_i(Y_i-u_i)}|^2}{J_i(t)}
                                                         \frac{dt}{t^2}
                         \right].                                  \tag{2}
$$
这时一般不能把末端代价逐点优化。若固定 $R$ 后再取热力学极限，(1) 及其给定有限时长版本只需 $D$ 上的预测。端项 $A_i$ 也只读报告后的真实量，并不要求热力学极限中给定外部所有横轴的角态唯一。
