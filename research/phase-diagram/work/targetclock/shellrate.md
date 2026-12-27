# 一次真实磁化率跨越的温度长度

研究推导，待复核。沿用[磁二次型方差 (5)](quadratic.md#可和处的实际斜率)，三维最近邻，固定有限 $N\ge2$，零场。$s=S(\beta)$ 是单实色磁化率，$L=L(\beta)$ 是[端点自由时的平均步数参数](../disorder/duration.md#确定一次矩)。记 $X_r(\beta)=\sum_{|x|_\infty\le r}G(0,x)$，逆温在正紧集。

在可和集内任何闭区间 $I$ 上，
$$
 \left(\sum_x|G_{\beta_1}(0,x)-G_{\beta_2}(0,x)|^2\right)^{1/2}
       \le \sqrt5\int_I S(\beta)\sqrt{p''(\beta)}\,d\beta,
                   \qquad \beta_1,\beta_2\in I .
                                                               \tag{1}
$$
直接在有限磁腿集合上积分，再放开即可。尤其只要 $S(\beta_2)=2s$，$S(\beta_1)=s$，且 $S\le 2s$ 在两端之间成立，就有
$$
 \boxed{\quad \int_{\beta_1\wedge\beta_2}^{\beta_1\vee\beta_2}
                    \sqrt{p''(\beta)}\,d\beta
      \ \gtrsim\ \min\{r\ge1:X_r(\beta_2)\ge 3s/2\}^{-3/2}
      \ \gtrsim\ L(\beta_2)^{-3/2} .\quad}                          \tag{2}
$$
确实取所列最小整数 $r$，则两温度的盒和相差至少 $s/2$，对盒指标用 (1)。在较大磁化率的真实图上，按 $G(0,x)/(2s)$ 选终点，距离的一次均值不超过开迹的平均步数，故 $r\le C L(\beta_2)$。这里付的是**当点比热开方后的积分**。没有将区间外的温度曲率计入，也不要求两端之间单调。

例如 $\beta_0$ 为可和分支的有限端点，$\beta$ 在分支内，$S(\beta)=s$。向该端点走至第一次磁化率倍增的位置 $\beta_2$，记
$$
      I=[\min(\beta,\beta_0),\max(\beta,\beta_0)],\qquad
      J=\int_{I\setminus\{\beta_0\}}\sqrt{p''(u)}\,du .
$$
则 $L(\beta_2)\gtrsim J^{-2/3}$，特别 $s\gtrsim J^{-2/3}$。若在这批较大端点有 $L(\beta_2)\le C s^\theta$，则 $s\gtrsim J^{-2/(3\theta)}$。可从任一侧取温度，且分支端点处磁化率发散由[倒数幂连续](../disorder/slope.md#体极限)保证。这些界与[邻域的二阶差](../pressure/envelope.md)读取不同数据。仅用 $L\lesssim s$ 与通用的曲率积分上界，尚不能改善全温区最强的统一下幂。
