# 荷二比的全方向二分与无孔长方体

**研究稿，待复核。** 三维最近邻零场铁磁 XY，在自由磁化率阈值 $\beta_\chi$ 取全格自由态。用最大范数， $Q_R=\{x:|x|\le R\}$，
$$
 \begin{gathered}
 z_x=e^{\mathrm i\theta_x},\quad
 G(x)=\langle z_0\bar z_x\rangle,\quad
 K(x)=\langle z_0^2\bar z_x^2\rangle,\quad
 H_{uv}(x)=\langle z_x^2\bar z_u\bar z_v\rangle,\\
 g(r)=G(re_1),\quad k(r)=K(re_1),\quad X_R=\sum_{Q_R}G,\quad
 A_R=X_R/R^3,\quad D_R=X_R^2/R^3.
 \end{gathered}
$$
所有全格矩都先固定位置再取自由盒穷竭。定义
$$
 h(u,v)=\frac{H_{uv}(0)}{G(u)G(v)},\quad
 a_i=2^{3i/2}g(2^i),\qquad
 \mathcal I=\{i\ge0:a_i=\max_{0\le j\le i}a_j\}.
$$
由[普通二点严格端点](strictendpoint.md)及轴值递减，$a_i$ 无界。下面不预设普通二点倍增。

## 一点比值控制两条任意远腿

固定 $0<\eta<1/2$。有
$$
 \boxed{\quad
 \lim_{L\to\infty}\sup_{|u|,|v|\ge L} h(u,v)
 \le C_\eta\liminf_{\substack{i\to\infty\\ i\in\mathcal I}}
 \frac{\max_{0\le j\le i}2^{-\eta(i-j)}\,2^{3j/2}\sqrt{k(2^j)}}{a_i}.
 \quad}                                                               \tag{1}
$$
特别地，以下三条等价，不用 Wick 反设。

1. $k(r)/g(r)^2\to0$ 沿轴向全部整数距离成立。
2. 式 (1) 右边的下极限为零。
3. 当 $\min(|u-x|,|v-x|)\to\infty$ 时，
$$
           H_{uv}(x)=o\big(G(u-x)G(v-x)\big)                           \tag{2}
$$
对方向和距离比一致，允许 $u=v$。因此也有 $K(y)/G(y)^2\to0$ 沿任意方向成立。

相对于[近腿一访上界 (1)](nearleg.md)，(2) 的分母保留了两个实际点值，允许其中任一个远小于相应盒平均。证明的关键是只把估计用于辅助轴端，随后用单端极限转回一般端点。

固定 $p$，则
$$
                  h_\infty(p)=\lim_{|v|\to\infty}h(p,v)
$$
存在。具体地，在物理源为 $0-v$ 的有向流中，取沿 $p$ 到 $0$ 的固定有向路的重数表 $L$。此处 $0$ 是原点的一枚正荷。将此表加到源 $2\cdot0-p-v$ 上就得到源 $0-v$，因此
$$
 \frac{H_{pv}(0)}{G(v)}
     =\mathbb E_{0-v}\prod_e (m_e)_{\underline{L_e}}(2/\beta_\chi)^{L_e}.
$$
这里 $m_e$ 是有向重数，下划线表示下降阶乘。该式在有限盒按阶乘权直接成立。用[有源指数矩 (3)](shellpower.md)保证一致可积，用[任意方向单端唯一性](densityfree.md#任意方向的单端与双端)得到与方向无关的极限。固定 $p$ 时 $G(p)>0$，故所称极限存在。

取 $i\in\mathcal I$，$p=2^i e_1$。计算 $h_\infty(p)$ 时允许沿 $v=2^m e_1$、$m\in\mathcal I$、$m>i$ 取极限。在这样的 $m$，
$$
       X_{2^m}\le C\left(1+\sum_{j=0}^m 2^{3j/2}a_j\right)
                  \le C 2^{3m/2}a_m ,
$$
故 $A_{2^m}\le C G(v)$。应用[近腿估计 (1)](nearleg.md)得到
$$
 h_\infty(p)\le C_\eta
        \frac{\max_{0\le j\le i}2^{-\eta(i-j)}\,2^{3j/2}\sqrt{k(2^j)}}{a_i}.
$$
最后，[同号三角式 (3)](collisionlimit.md)给 $h(u,v)\le h(u,p)+h(p,v)$。先固定 $p$ 送 $L\to\infty$，右侧的上极限即为 $2h_\infty(p)$，再沿纪录取下极限，证明 (1)。这两个极限没有互换。若第一条成立，则分子中减去任意固定前段后的各项除以 $a_i$，至多为该段以后 $\sqrt{k(2^j)}/g(2^j)$ 的上确界，固定前段贡献趋零。因此第一条推出第二条。第二条经 (1) 推出第三条，第三条取重合轴端又给第一条。

## 任意子图内的单点访问

在上述三条等价条件下，对每个固定 $C_0\ge1$，有
$$
 \sup_x \sum_{u,v\in x+Q_{\lceil C_0 R\rceil}} H_{uv}(x)
                             =o(X_R^2).                               \tag{3}
$$
给定 $\epsilon>0$，取 $L=L(\epsilon)$ 使 (2) 在两端距离均至少 $L$ 时系数至多 $\epsilon$。余下部分用 $H_{uv}(x)\le G(u-x)G(v-x)$，总和至多
$$
 \epsilon X_{\lceil C_0R\rceil}^2+2X_L X_{\lceil C_0R\rceil}.
$$
由[临界位置估计](../infrared/scale.md)，$X_{\lceil C_0R\rceil}\le C X_R$ 且 $X_R\to\infty$，故先取 $R\to\infty$ 再取 $\epsilon\downarrow0$ 即得。这里无需对 $X_{\delta R}/X_R$ 作任何小量估计。

对任意有限子图 $V$，边强可逐条削弱到 $[0,\beta_\chi]$，记 $G^V$ 为其自由二点。给定 $S\subset V$，删除后核向外补零。若 $0\le w\le1$ 且 $S$ 与其支撑之并直径至多 $C_0R$，则
$$
          0\le (w,(G^V-G^{V\setminus S})w)
                       \le o(X_R^2)\, |S|.                            \tag{4}
$$
小阶只依赖 $C_0,R$ 及模型。由[首达测度的证明](firstsurface.md)，避免 $S$ 的普通开迹在原图的质量不超过删除后自由二点。故每对端点的损失至多为访问 $S$ 的质量。若端点在 $S$ 中同样成立。对每个 $x\in S$ 用[普通单访恒等式](../switch/visit/ordinary.md)并用 Ginibre 放大到全格，得 $H_{uv}(x)$ 上界。对 $x=u=v$ 也可直接用一。求和并用 (3) 即得。此处不要求 $w$ 或 $S$ 的几何规则。

## 应用于深部折叠孔集

以下再假设 W，即按方差定标的磁场各标度子列的四点都满足 Wick 分解。固定各边长为正的闭长方体 $B\Subset\{x_1>0\}$，$B_R=RB\cap\mathbb Z^3$。在独立的对称自由盒中取镜面 $x_1=0$ 的[折叠真空](../sector/fold.md)，记 $S$ 为 $B_R$ 内的触面点集。先固定 $R$ 送折叠盒趋于全格。对 $B_R$ 上任意 $0\le w_R\le1$ 一致有
$$
 \boxed{\quad
 \limsup_{\rm box}\mathbb E(w_R,(G^{B_R}-G^{B_R\setminus S})w_R)
                               =o(X_R^3).
 \quad}                                                               \tag{5}
$$
此处已经**没有荷二条件**。若荷二比沿某列离零，直接用[自由长方体 (1)](freehole.md)。否则由 (4) 及
$$
 \limsup_{\rm box}\mathbb E |S|\le 2\sum_{x\in B_R}g(2x_1)\le C_B X_R
$$
即得，第一步用[同点局部时间 (2)](../sector/residue/fold-moment.md)的 Beta 混合。后一支不需要 W。

于是沿任意 $D_R=O(1)$ 的列，(5) 右侧都是 $o(R^3 X_R)$，去掉了[原先 (3)](freehole.md)在小荷二比分支中对 $X_R Y_R/R^2$ 的限制。记 $\vartheta$ 为镜面反射，$G^-(x,y)=G(x-y)-G(x-\vartheta y)$。由折叠 (2) 及非负源的单调性，
$$
         (w_R,G^{B_R}w_R)\le(w_R,G^-w_R)+o(R^3X_R).
$$
特别地，若[临界容量二分 (6)](criticalcapacity.md)给出的坏列有 $D_R$ 有界的子列，则沿该子列出现[无孔的外部删点反例 (5)](freehole.md)。这条推论不再需要单独估计随机孔的容量。临界性用于纪录发散、单端唯一性及所引相遇输入。对于 $D_R\to\infty$ 的坏列，(5) 仍缺相对于 $R^3X_R$ 的小阶。本文没有证明外部删点比较或全尺度平方泡图比较。
