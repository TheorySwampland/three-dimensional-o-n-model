# 按角密度的高次幂加权后的条件磁响应

取[稀疏幂积分](power.md)的模型、抽点概率、尺度和高斯极限假设。记总盒 $\Lambda$，$G$ 为点积核在总盒的限制。取固定整数 $d\ge2$，$b=d-1$，$C=\sqrt P G\sqrt P$，$b\|C\|\le1-\epsilon$。给定点集 $S$，在 $S$ 上按 $f_S^d\,dm_S/Z_d(S)$ 取角度，再按原自旋给定这些角度后的条件概率，独立补足 $d$ 份。即为[相认](identify.md)后的归一图。写 $\mathbb E_S^*$ 表示此图上的期望，$\phi^a=z^a/\sqrt X$。置
$$
      K_\lambda=(I-\lambda GP)^{-1}G,\qquad
      P_+=\mathbf1\mathbf1^{\mathsf T}/d,\qquad P_-=I_d-P_+ .
$$

## 结论

对 $S$ 依概率有
$$
 \boxed{\quad
    \left\|\mathbb E_S^*\phi\phi^*-
      X^{-1}\big(P_+\otimes K_b+P_-\otimes K_{-1}\big)
      \right\|_{\rm op}\longrightarrow0 .
       \quad}                                                       \tag{1}
$$
$\phi$ 表示按层堆起的向量。对任意固定阶的线性磁矩，其与右边协方差的圆复高斯矩之差也依概率趋零，一致于每根腿的系数在 $\ell^2$ 单位球内。

尤其对一份原临界模型，$\Sigma_S(\theta)$ 表示给定 $S$ 上角度 $\theta$ 后 $z_\Lambda$ 的条件协方差。用 $(\phi^1-\phi^2)/\sqrt2$ 得
$$
       \boxed{\quad
       \left\|\frac1{X Z_d(S)}
          \int \Sigma_S(\theta) f_S(\theta)^d\,dm_S(\theta)
             -\frac{(I+GP)^{-1}G}{X}\right\|_{\rm op}\to0 .
           \quad}                                                   \tag{2}
$$
对两份作差所得的极限公式与 $d$ 无关。与之相对，全体副本之和的响应在 $b\|C\|=1$ 有高斯极点。(2) 仅在极点内证明。以真实密度一次幂加权时的结果见[真实稀疏钉扎](../posterior/pin.md)，那里允许任意固定 $T$。

## 给定点集的配对核

以 $W=G_{SS}-I_S$、$A=X^{-1/2}G_{\Lambda S}$ 表示随机矩阵。由[抽点矩阵](power.md#抽点矩阵)，下文可限于 $b\|W\|\le\rho<1$ 的事件，概率趋一。按[相认后配对核 (6)](identify.md)对层矩阵 $J$ 做谱分解，缩放后的配对核 $H_S$ 为
$$
   P_+\otimes H_{b,S}+P_-\otimes H_{-1,S},\qquad
       H_{\lambda,S}=G/X+\lambda A(I-\lambda W)^{-1} A^* .
$$
核 $H_S$ 的各元素非负。两种 $\lambda$ 都有
$$
                \|H_{\lambda,S}-K_\lambda/X\|_{\rm HS}
                         \longrightarrow0\quad\text{依概率}.        \tag{3}
$$

为证，记 $\zeta=(X/N)\log(2R)$。由对称化及谱隙，$\|K_\lambda\|\lesssim X$ 且 $\|(I-\lambda GP)^{-1}\|\le 1+|\lambda|\|K_\lambda P\|\lesssim1$。各列 $\|K_\lambda e_i\|^2\lesssim X\zeta$，因为 $G$ 的各列有此界。又 $\|A\|^2\le\|G\|\|G_{SS}\|/X=O(1)$。置 $B=X^{-1/2}(K_\lambda)_{\Lambda S}$、$D_j=\mathbf1_{\{j\in S\}}$。在 $i\in S$ 时，$B(I-\lambda W)-A$ 的第 $i$ 列为
$$
    \frac\lambda{\sqrt X}
       \left[p_i K_\lambda e_i+
            \sum_{j\ne i}(p_j-D_j)K_\lambda e_j G_{ji}\right].
$$
按独立性求列平方和期望，至多 $C'\zeta(\sum p_i^3+\operatorname{tr} C^2)=o(1)$。同样
$$
      \mathbb E\|BA^*-X^{-1}K_\lambda PG\|_{\rm HS}^2
                        \lesssim (N/X)\zeta^2=o(1).
$$
代入 $K_\lambda=G+\lambda K_\lambda PG$ 即证 (3)。

## 磁腿落在简单表上

先在所有外腿系数非负、二范数至多一时比较。固定 $S$，真实归一磁矩以 $H_S$ 的 Wick 和为上界。高斯圈及路径总质量为此 Wick 和乘 $D_d(W)$，见[相认展开](identify.md)与[带外端路径的计数](response.md#全部线性方向的响应)。只保留每个位置至多一条换层连接的简单表。这里路径和圈都计入，原先指定的外腿本身不叫换层连接。则舍去的高斯质量除以 $D_d(W)$ 后为 $o_{\mathbb P}(1)$。

具体地，无外腿圈的重复已由[圈的重复访问](power.md#每个位置至多一条连接)控制。路径按长度有一致几何尾，只须看固定长度。每条长度至少一的路径在两端用 $A$，中间用 $W$，层系数用 $J$。$\|A\|$、$\|W\|$ 一致有界，且
$$
            \max_i\|Ae_i\|^2\lesssim\zeta,\qquad
            \max_i\|We_i\|^2=o_{\mathbb P}(1),
$$
第二式用[行平方和的四次估计 (4)](power.md)。标一处路径位置后，逐层固定层号，该位置上的质量是一对向量的逐点乘积，两个向量均形如 $W^j A^*v$，二范数有界，上确界趋零。故两条路径的标记同址质量趋零。与独立圈同址时用每点平均访问数的一致小量。同一路径若两标记间隔 $k\ge1$，还要乘 $(W^k)_{ii}$，其上确界趋零。固定长度、固定外腿数下只有有限次这样的选择。

在简单表上，每个真实层矩均受配对和支配。其未归一化总差对 $S$ 取期望，正好是[弱连接带外腿](response.md#全部线性方向的响应)取 $T_{ac}=X P J_{ac}$ 时相同简单表的总差，因每条连接恰付一次抽中概率。因此该差除以 $D_d(C)$ 趋零，直接用弱连接的全表非负总差即可。由[配分 (2)、(5)](power.md)，对每组确定的非负外腿，简单表已经给出 $H_S$ 的 Wick 和减去 $o_{\mathbb P}(1)$ 的下界。

## 对全部系数取上确界

只对固定腿分别收敛，还不足以允许依赖 $S$ 选择系数。记 $E_S$ 为 $H_S$ 的 Wick 核减去相认图的真实归一矩核。由[归一上界](identify.md#已归一的磁响应)，它逐项非负。按上一节，将全部腿取常数 $1/\sqrt{d|\Lambda|}$ 时，$E_S$ 的收缩趋零。故任意取各腿系数绝对值至多 $L/\sqrt{d|\Lambda|}$，固定 $L$，仍有一致收敛。

对单位球内的腿，截去超过这一上界的部分。每根截掉的腿支在至多 $d|\Lambda|/L^2$ 个位置。若一层内 $E\subset\Lambda$ 有 $|E|\le d|\Lambda|/L^2$，由 (1) 的尺度前提即[宏观幂核界](link.md#高斯匹配和圈)及行列和估计，
$$
       \sup_y X^{-1}\sum_{x\in E}G_{xy}\lesssim L^{-1},\qquad
       \|\mathbf1_E G/X\|\lesssim L^{-1/2}.
$$
因 $K_\lambda=G(I-\lambda PG)^{-1}$，同一算子界适用于 $K_\lambda/X$。再由 (3) 传给 $H_S$，添加 $o_{\mathbb P}(1)$。取系数绝对值后，截去部分只须用 Wick 上界，每一项至少有一对付上述小量。先送 $R$ 再送 $L$，得到全部腿的一致收敛。由 (3) 换回确定核，便得 (1) 和全阶结论。
