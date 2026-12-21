# 加方差尺度的正磁场后，角流矩到二次以前都由真空控制

**研究推导，待复核。** 三维临界自由 XY。取 $a$ 支在固定盒 $Q_L$、$\|a\|_{C^1}\le1$，记 $I=I_R(a)$ 为[体积整数流](exponential.md)。在 $Q_{L R}$ 内加第一颜色的非负磁场
$$
               0\le h_x\le B R^{-3}g_R^{-1/2}.
$$
角流只读原图的边，磁场接向同一固定角鬼点。在整数流展开中仍为正概率律。记真空二阶矩为 $V=\mathbb E_0 I^2$。假定[普通上纪录](../spectrum/rank.md)的不等式
$X_r/X_R\lesssim(r/R)^{3/2}$（$1\le r\le R$），而且 $g_r\asymp X_r/r^3$ 于全部半径。则
$$
 \boxed{\begin{aligned}
     \mathbb E_h |I|^p&\lesssim_{B,L}
              (2-p)^{-8}(1+V)^{p/2},\qquad 1\le p<2,\\
     V\le \mathbb E_h I^2 &\lesssim_{B,L}
          (1+V)\left(1+\log_+
                 \frac{A_R^4 (1+\log A_R)}{\sqrt{1+V}}\right)^8 ,
 \end{aligned}}                                                     \tag{1}
$$
$A_R=2+\sup_{r\le R}X_r/r^{3/2}$。不另要求 W。只需固定 $B,L$，不要求场在窗内恒定。第一式涉及的尺度是所测方向本身的真空方差加一。

## 先读一对可能相近的源

令 $u$ 为构造 $I$ 的相位，$D(u)$ 为[逐面上确界和](difference.md)。固定整数 $k\ge2$，$p=2-2/k$。有
$$
 \frac1{R^6 g_R}\sum_{x,y\in Q_{L R}}
        G_{xy}\mathbb E_{x-y}|I|^p
                  \lesssim_L k^8 (1+V)^{p/2}.                      \tag{2}
$$
取端距壳 $d\le|x-y|<2d$，$d$ 为二进。用 $O_L((R/d)^3)$ 对边长至多 $C d$、相距至少 $c d$ 的小盒覆盖该壳。直径小于一时可取单点。各对小盒上的[合图标记 (2)](split.md)可用
$$
                a_d=g_R(R/d)^{3/2}
$$
代替 $g_d$，尺度取 $d$。因为该证明只用核上界，且这里的上纪录给 $G_{ij}\lesssim_L a_d (1+d/(1+|i-j|))^{3/2}$ 于这些盒内。按[差商 (1) 的证明](difference.md#带一根磁腿的相位差商只损失对数)，在每对小盒中，
$$
      \sum G_{xy}^2\mathbb E_{x-y}|I|^p
                      \lesssim_L d^6 a_d^2 k^8 (1+V)^{p/2}.
$$
此处保留 Hölder 给的 $(2V)^{p/2}$，另有 $D(u)^p\lesssim_L1$。另一方面在距离壳内 $G_{xy}\gtrsim_L g_R (R/d)$，用[滑动红外](../../infrared/scale.md)和 $g_d\asymp X_d/d^3$。故 (2) 各壳的系数至多为 $C_L(d/R)$，可和。同点只是真空，由 $R^3g_R\gtrsim1$ 直接加入。

## 合并外源

写 $c_x=h_x/2$，$\Lambda=\sum c_x c_y G_{xy}\lesssim_{B,L}1$。磁场级数有 $n$ 枚正、负标签各一组，只有这些平衡项有贡献。各项的公共系数为 $\prod c_{x_j}c_{y_j}/(n!)^2$，归一分母至少一。由[整数源卷积 (3)](word.md#用一个普通磁端对的流估计控制任意整数源)，全部 $n\ge1$ 项在 $p$ 阶矩中的和至多
$$
         \sum_{n\ge1}\frac{n^p\Lambda^{n-1}}{n!}
                   \sum_{x,y} c_x c_y G_{xy}\mathbb E_{x-y}|I|^p .
$$
先在有限盒作非负展开，固定 $R$ 后传自由极限，可用固定边上的带源展开和阶乘尾截断。结合 (2) 即证第一式，非指定的 $p$ 取下一档 $2-2/k$ 再用 Hölder。

另取 $Z=A_R^4(1+\log A_R)$。由[带源线性指数矩 (1)](exponential.md)，所有端点对均有 $\mathbb E_{x-y}\exp(c|I|/Z)\le C_L$。对每个平衡源用[卷积不等式 (2)](word.md#用一个普通磁端对的流估计控制任意整数源)，另加独立的中心化真空流只增加凸函数期望。三角不等式和卷积独立性给 $n\ge1$ 的级数上界 $\sum_{n\ge1}(C_L\Lambda)^n/n!$。于是 $\mathbb E_h |I|^4\lesssim_{B,L} Z^4$。

在第一式与四阶矩之间插值，取
$k=\lceil 2+\log_+(Z/\sqrt{1+V})\rceil$。
确实，二次是 $p=2-2/k$ 与四的凸组合，四次所占比例为 $1/(k+1)$。得第二式的上界。下界是将鬼点耦合从零恢复的[相位曲率单调性 (2)](../../lee/phase/rayleigh.md#任意偏移的比较)。

这里的正场只到磁窗方差的倒数尺度。不控制任意强的边界钉扎，也没有把 (1) 中小于二次的界直接传到二次。
