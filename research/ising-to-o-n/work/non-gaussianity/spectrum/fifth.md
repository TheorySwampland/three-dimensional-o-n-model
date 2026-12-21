# 六阶累积量的平方与最小生成树

**研究稿，待复核。** 取[三次预测](cubic.md)的三维临界自由 XY、长方体 $D$、$R,T,S,V,B$。用格点自旋及其共轭的六阶联合累积量
$$
   C_y(\mathbf i)=\operatorname{cum}
       (z_y,z_{i_1},z_{i_2},\bar z_{i_3},\bar z_{i_4},\bar z_{i_5}),
   \qquad
   (\mathcal A_6 u)_{\mathbf i}=\sum_{y\in D} u_y C_y(\mathbf i).
$$
允许标签重复。这里算子范数为 $\ell^2(D)\to\ell^2(D^5)$。对任意长宽比有
$$
                    \|\mathcal A_6\|\le C B^3 .                       \tag{1}
$$
此项不要求 W。若有 W、$T=S$，并沿 $R\to\infty$ 的一列取
$$
 X_r\le C_0 (r/R)^{3/2}X_R\quad (1\le r\le R),\qquad
                             X_R\le B\le C_1 X_R ,
$$
则有
$$
 \boxed{\qquad
   \limsup \frac{\|\mathcal A_6\|}{B^3}
          \le C\lim_{L\to\infty}\limsup
           \frac R{X_R}\sum_{LR<|v|_\infty\le S}G(0,v).
       \qquad}                                                       \tag{2}
$$
常数只依赖模型和 $C_0,C_1$。特别地，有限长宽比时右边为零。若第一坐标半径为固定倍数的 $R$，横向两边同为固定倍数的 $S$，且同样有 $B\asymp X_R$，结论相同，右侧上限改成实际横宽，常数可依赖固定倍数。

## 分别排除两条边

对六个带符号的标签及任一指定边 $e$，
$$
                |C_y(\mathbf i)|\le C\sum_{\pi:e\notin\pi} G_\pi ,
                                                                    \tag{3}
$$
其中 $\pi$ 遍历全部正负完整匹配，$G_\pi$ 为二点权乘积。若 $e$ 同号，直接用累积量的分拆式及复 Wick 上界。异号时，改令 $e$ 两端作为一个共同保留原联合分布的随机对，独立于其它四个标签。此时累积量为零，即使格点位置有重合也可以对标签单独取副本。相减时，原分拆的某块只含 $e$ 一端，则新乘积为零，原项的 Wick 匹配已不含 $e$。若两端同块，则在这一块应用[指定边 (3)](../mirror/pair.md#任意指定一条边)，其余各块用复 Wick 上界。这证明 (3)。

在**五个内部标签**上用最大范数距离建最小生成树，按 Kruskal 算法依次加边，平手按标签选。令树边的距离从小到大为 $r_1,\ldots,r_4$，小于一的改为一。取二进数 $s_j\le r_j<2s_j$，用[三次估计](cubic.md)的 $g_*$ 记 $g_j=g_*(s_j)$。写
$$
                   L_y(\mathbf i)=\sum_{a=1}^5 G_{y,i_a}.
$$
具有两个不同的上界，
$$
           |C_y(\mathbf i)|\le C L_y(\mathbf i)
                                   \min(g_2g_3,\ g_1 g_4).            \tag{4}
$$

* 在 (3) 排除树的第一条边。任何剩余完整匹配留下两条不共标签的内部边。它们与排除的第一条边合在一起是三条边的森林，因为两条匹配边不相交也不同于第一条边。任一三边森林的有序长度逐项不小于 Kruskal 的前三项，这可从每个长度阈值以下最大无圈边数读出。故两条匹配边至少支付 $s_2,s_3$ 的距离。
* 删去树的末边，得到两块，跨块距离至少是末边长度。两块的大小或为二与三，或为一与四。前者在 (3) 排除小块内部的那条边，两个标签至多一个配给 $y$，必有一条内部边跨块。后者排除孤点和 $y$ 配对，也必有一条内部边跨块。这条边至多付 $g_4$，另一条至多付 $g_1$。

由此平方时取两种上界的乘积，正好每条树边付一次，
$$
          |C_y(\mathbf i)|^2\le C L_y(\mathbf i)^2\prod_{j=1}^4 g_j.
                                                                    \tag{5}
$$
这里没有声称在同一份完整匹配中能同时排除两条边。

## 算子行和

以 (4) 分别估计 $|C_y|,|C_{y'}|$，对 $y'$ 求和用 $L_{y'}$ 的和至多 $C B$。固定树形、边序及四个长度档。选 $L_y$ 中的一项，取对应标签作根，根位置求和付 $C B$，其余各顶点从根往外依树放置，各付 $C V_{s_j}$，这里 $V_s$ 是把各半径与 $s$ 取小后的盒体积。故这四档对 $\mathcal A_6^*\mathcal A_6$ 的绝对行和贡献至多是
$$
      C B^2 \left(\prod_{j=1}^4 V_{s_j}g_j\right)
           \min\left(\frac{g_2g_3}{g_1g_4},\frac{g_1g_4}{g_2g_3}\right).
                                                                    \tag{6}
$$
树形与边序有界种，由[分档和 (4)](cubic.md)知 $\sum_{s\le2S} V_s g_*(s)\lesssim B$，从而 (1) 成立。

## 消去有限尺度

增加 (2) 的假设。先固定 $0<\delta<1<L$，在
$$
                      \delta R\le s_1\le s_4\le L R
$$
内证明行和为 $o_{\delta,L}(B^6)$。所有内部标签能放在固定倍数的 $R$ 盒子中。用边长 $R$ 的分块再放大到 $E=a+Q_{K_L R}$，使每个构形至少被一个 $E$ 包含，各 $E$ 的重叠度有界，所有 $E$ 的并留在固定倍数的大盒内。对任意 $y$ 有
$$
      \sum_{\mathbf i\in E^5}|C_y(\mathbf i)|
                 \le o_L(1) (R^3 X_R)^2\sum_{v\in E}G_{yv}.          \tag{7}
$$
确实在累积量的分拆式中将每一块的矩换成完整 Wick 和时结果为零。分块乘积的误差由逐块的非负亏损乘其余块的 Wick 和控制。所有标签在 $E$ 内的块求和用 [W 及全阶 Wick 误差](rectangle.md)，含 $y$ 的块按[保留外端的求和](anchor.md#保留外端的-wick-排序)用归一化等权窗与[同号插入 (1)](../../large-charge/uniformtilt.md)。该块若有 $2p+2$ 个标签，原 Wick 和的上界为 $C_L(R^3 X_R)^p\sum_{v\in E}G_{yv}$，亏损还有 $o_L(1)$。所有乘积相加即得 (7)。

对 $E$ 求和，右侧额外付 $C_L B$ 代替其中的 $\sum G_{yv}$。另一因子 $\sum_{y'} |C_{y'}|$ 由 (4) 至多为 $C_\delta B(X_R/R^3)^2$。相乘即为所需小阶。

## 一个远档与两个远档

写 $w_s=V_sg_*(s)/B$，则 $\sum_s w_s\le C$。归一行和中含 $s_1<\delta R$ 的部分由 (6) 至多为 $C\delta^{3/2}$，因为 $s\le R$ 时 $V_s g_*(s)\lesssim X_s$。以下取 $s_1\ge\delta R$。

给定 $L>1$。在 $s_3\le L R$ 且 $s_4>A R$（$A>L$）的部分，(6) 中的比值至多
$$
      \frac{g_1}{g_2}\frac{g_4}{g_3}\le C_{\delta,L} L/A .
$$
这里 $g_1/g_2\le C_{\delta,L}$ 由纪录处[固定倍率比较 (2)](../../large-charge/conedrop.md#纪录处的轴差分)的证明，$g_4/g_3$ 用[逐点比较 (6)](../../continuity/prediction.md#逐点的尺度比较)。前一项只需向内增长条件，取足够小固定倍数的内球后用剩余质量及轴向对数凸性即可。故同一 $L$ 下，$s_3\le L R$ 的归一行和上极限为零，先在 $s_4\le A R$ 用 (7)，再送 $A\to\infty$ 及 $\delta\downarrow0$。

剩下 $s_4\ge s_3> L R$，由 (6) 的乘积上界，归一行和至多为 $C(\sum_{s>LR}w_s)^2$。用[分档和 (4)](cubic.md)的平面环带比较，
$$
            \sum_{s>LR}w_s\le C \frac R{X_R}
                             \sum_{LR/8<|v|_\infty\le S}G(0,v).
$$
取平方根并送 $L\to\infty$ 得 (2)。

## 对五次报告的含义

取[三次预测](cubic.md#跨越所有小盒的三次多项式)的 $I\subset D$、报告 $Y_x=W_x+\sqrt{\lambda/B}\,z_x$、$\mathcal L$ 和 $U$。写 $\mathcal P_5$ 为所有总次数至多五的报告多项式投影。则
$$
 \boxed{\qquad
 \|(\mathcal P_5-\mathcal L)U\|_2\le
        C(1+\sqrt\lambda)
          \left(\lambda^{3/2}\frac{\|\mathcal A\|}{B^2}
                   +\lambda^{5/2}\frac{\|\mathcal A_6\|}{B^3}\right).
       \qquad}                                                       \tag{8}
$$
令 $F=U-\mathcal L U$。把 $Y$ 的实、虚部列为实向量 $\xi$，对任意复多项式 $V$，有限分拆公式给
$$
   \mathbb E[F\bar V(\xi)]=
       \sum_{j=0}^{\deg V}\frac1{j!}
          \sum_{a_1,\ldots,a_j}
            \operatorname{cum}(F,\xi_{a_1},\ldots,\xi_{a_j})
            \ \mathbb E[\partial_{a_1}\cdots\partial_{a_j}\bar V(\xi)] .
$$
只需对单项式按含 $F$ 那块的标签分类。$F$ 居中，与线性坐标正交，且同时反号对称，所以只剩 $j=3,5$。由给定自旋后的高斯分部积分与 Hermite 正交，
$$
            \|\mathbb E D^j V(\xi)\|_{\rm HS}
                    \le 2^{j/2}\sqrt{j!}\,\|V(\xi)\|_2 .
$$
事实上先给定自旋估计条件平均，再用 Jensen，系数二来自标准圆复高斯各实分量方差 $1/2$。累积量张量换回复坐标只付固定常数，不平衡荷为零。余下两种次数按[三次证明](cubic.md)扣去线性预测系数后分别用 $\mathcal A,\mathcal A_6$。得到 (8)。此处三阶导数用的是真实律的平均，未用高斯替代真实律。
