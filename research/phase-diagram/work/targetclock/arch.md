# 可以跨过磁化率发散集的零场二点比较

研究推导，待复核。三维最近邻，固定整数 $N\ge3$。取任意正紧逆温区间内的两个零磁化点 $\beta_0<\beta_1$，记 $G_i(x)$ 为其零场偶周期极限的单实色二点。允许两端的磁化率发散，**开区间内的相态完全任意**。写 $p$ 为零场压强，$P_i(h)$ 为两端的正场增压，$b_i$ 为其正实反函数。令
$$
 \begin{aligned}
     \delta&=\beta_1-\beta_0,\qquad \beta(u)=\beta_0+u\delta,\\
     Z(u)&=(1-u)p(\beta_0)+u p(\beta_1)-p(\beta(u)),\\
     I&=\delta[p'(\beta_1)-p'(\beta_0)],\\
     z_j^-&=Z(2^{-j}),\qquad z_j^+=Z(1-2^{-j})\qquad(j\ge1).
 \end{aligned}
$$
这里取 $\delta$ 充分小。两端场和温差只须用真实压强读取。

## 结论

有
$$
 \boxed{\quad
       \|G_1-G_0\|_{\ell^2(\mathbb Z^3)}
       \lesssim\sum_{\pm}\sum_{j\ge1}
                  \frac{(z_j^\pm)^{3/2}}{\min_i b_i(z_j^\pm)^2}.
       \quad}                                                       \tag{1}
$$
只在右边有限时断言二点差平方可和。特别若两端磁化率有限，$s=\max(S(\beta_0),S(\beta_1))$，则
$$
    \boxed{\qquad \|G_1-G_0\|_2\le C s\sqrt I .\qquad}               \tag{2}
$$
与[可和分支上的比较 (1)](shellrate.md)不同，费用只在两端读取磁化率，跨越处只用压强曲率质量。

若 $\alpha_i\in(1/3,1]$ 且 $P_i(h)\le A_i h^{1+\alpha_i}$，$0<h\le1$，可用
$$
     \|G_1-G_0\|_2\lesssim_{\alpha_0,\alpha_1}
             \sum_{i=0}^1 A_i^{2/(1+\alpha_i)}
                        I^{(3\alpha_i-1)/(2(1+\alpha_i))}.          \tag{3}
$$
例如 $\beta_0=\beta_*$，若 $M_{\beta_*}(h)\lesssim h^{5/11}$，另一端可和，且 $I\lesssim\delta^2$，则右边至多 $C(\delta^{1/4}+\delta S(\beta_1))$。特别在邻温只达 $O(\delta^{-3/4})$ 的情形，实际全格二点差的二范数为 $O(\delta^{1/4})$。交换两端同理。这里的场上界是额外条件，仅有弱场下界不能代入。

## 逐段走正场

$Z$ 非负凹，$0\le Z(u)\le I u(1-u)$，后一式用两端支撑线的斜率差，或把二阶导数测度对区间的 Dirichlet Green 核积分。零场压强在任意正紧区间有严格正的二阶差下界，见[棋盘条件方差](../pressure/remainder.md#立方体的全部线性组合)。所以内部 $Z>0$。写 $b(z)=\min_i b_i(z)$。由 $P_i(h)/h$ 不减、$P_i(h)/h^2$ 不增，两个正增压在固定倍数内时，$b$ 也在固定倍数内。

取左半段相邻两点 $d/2,d$，$d=2^{-j}$，$z=Z(d)$，沿高度 $h=b(z)$ 水平走。右半段完全对称。在 $d/4\le u\le 3d/2$ 上 $Z(u)\lesssim z$。沿同一场的压强凸性给
$$
        0\le P_{\beta(u)}(h)
            \le (1-u)P_0(h)+u P_1(h)+ Z(u)\lesssim z .
$$
因此 $\chi=M_{\beta(u)}(h)/h\lesssim z/h^2$。在上述稍长区间，函数
$$
          u\longmapsto p(\beta(u),h)
                  -(1-u)p(\beta_0)-u p(\beta_1)
$$
凸且绝对值至多 $Cz$，内部 $[d/2,d]$ 两端的导数绝对值至多 $Cz/d$。故
$$
          \int_{d/2}^d\delta^2 p_{\beta\beta}(\beta(u),h)\,du
                         \lesssim z/d .
$$
对[正场横向核 (1)](transverse.md)沿这段积分，再用 Cauchy，横向二点变化的二范数至多 $C z^{3/2}/h^2$。

在 $u=d/2$ 处还需把高度改到 $b(Z(d/2))$。由凹性和零端点，$Z(d/2)\asymp Z(d)$。所以全段场强与 $h$ 同阶，$\chi\lesssim z/h^2$ 仍成立。用 $p_{hh}\le\chi$，竖向的二范数费用也至多 $C z^{3/2}/h^2$。左右在 $u=1/2$ 用同一个场。两端沿二进点同时逼近，任一局部极限都是对应温度的零场平移不变态。按[零磁化点的识别](../../input/README.md)得到两端的 $G_i$，再用 Fatou 即得 (1)。这里没有把中间温度的零场导数与无限格求和交换。

## 应用

有限 $S(\beta_i)$ 时取 $P_i(h)\le h^2 S(\beta_i)/2$，一般幂条件下用 $b_i(z)\ge (z/A_i)^{1/(1+\alpha_i)}$。代入 (1)，按 $z_j^\pm\le 2^{-j} I$ 求和即得 (2)、(3)。

特别若 $S(\beta_1)\ge 2S(\beta_0)$ 且两者有限，以 $R$ 表示在 $\beta_1$ 已容纳四分之三磁化率的最小盒半径，下截一。对该盒求和有
$$
      S(\beta_1)/4
          \le \sum_{Q_R}(G_1-G_0)
          \le C R^{3/2} S(\beta_1)\sqrt I,\qquad
            I\gtrsim R^{-3}\gtrsim L(\beta_1)^{-3}.
$$
最后一步用[平均步数](shellrate.md)。这次结论不需知道在两端之间首次倍增的位置，$R$ 和 $L$ 始终在指定的端点测量。
