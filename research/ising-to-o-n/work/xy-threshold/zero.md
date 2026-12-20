# 一荷在固定点的二荷融合系数为零

三维零场最近邻铁磁 XY，取自由盒热力学极限。记 $\beta_\chi$ 为点积磁化率发散阈值，$\beta_m$ 为体自发磁化起点。下文固定任意
$\beta_\chi\le\beta\le\beta_m$，不假设区间退化。令 $z_x=e^{\mathrm i\theta_x}$，
$$
 \begin{aligned}
   G(x)&=\langle z_0\bar z_x\rangle,\qquad
   K(x)=\langle z_0^2\bar z_x^2\rangle,\qquad
   H(x,y)=\langle z_0^2\bar z_x\bar z_y\rangle,\\
   X_R&=\sum_{Q_R}G,\qquad Y_R=\sum_{Q_R}K,\qquad B_R=\sum_{Q_R}G^2 .
 \end{aligned}
$$
在一份有向流中逐点均匀配对，取从零出发的普通单臂，$A(x)$ 表示它访问 $x$ 的概率。先取固定端点的自由态，再送终点到无穷，见[单臂构造](arm.md)。以下为研究证明，待复核。

## 定理

有
$$
 \boxed{\begin{gathered}
    \kappa:=\lim_{|x|\to\infty} A(x)/G(x)=0,\qquad
    \lim_{r\to\infty}\ \sup_{|x|,|y|\ge r}
                         \frac{H(x,y)}{G(x)G(y)}=0,\\
    K(x)=o(G(x)^2),\qquad Y_R=o(B_R).
 \end{gathered}}                                                     \tag{1}
$$
允许 $x=y$，也允许两个远点之间的距离任意变化。取两份独立的单源流，和方向有两条从根发出的射线且无其它无穷轨道，差方向几乎必然全是有限圈。这里的和与差都是在合并的编号箭头上各自再作独立均匀配对。

## 证明

[融合系数](fusion.md#两次极限)已给出极限存在、$\kappa\in[0,1]$ 和第一行两项消失的等价性。设 $\kappa>0$。以下用 $k_\alpha$ 记和方向中根射线之外的双向无穷轨道数，$k_\delta$ 记差方向双向无穷轨道数。

1. [和方向的入向尾](../embedding/association/inward.md)给 $k_\alpha=0$。若有额外轨道，以根处的一次通过为锚，沿入向尾走，方盒内的总出现次数期望至多 $C\sum_{Q_R}G^2\le CR$。反转到锚的有向段后，远处的一段过去在局部极限中服从零速度的根射线律。据此得到整条入向尾的次线性位移，违背小比例方盒内的同一次数上界。此步使用三维红外上界，不需要严格的次线性泡图。
2. [无向切口](../embedding/association/undirected-cut.md)给 $k_\delta=1$。在差方向的远端间开迹上标记一次经过根的配对，按度数校正后迭代极限质量为 $\kappa/2$。切开后两套无向配对在交换下对称，所以由第一步知切开后差方向也没有额外无穷线。由于只改了一对，切开前恰有一条双向无穷线。轨道数的尾平凡将正质量结论传给原来的两份独立流。
3. 在这两个轨道数下，[二荷局部秩一](../embedding/association/rank-two.md)、[四荷小量](../embedding/association/four-charge.md)和[同号场四阶系数](../embedding/association/three-mode.md)给出
   $$
        \sum_{Q_R}\left(K(x)-\tfrac{\kappa^2}{3}G(x)^2\right)_+
                                                               =o(B_R).
   $$
   这里常数 $1/3$ 使用了[第二根腿的移动](../embedding/association/motion.md)和[一条普通臂后的精确剩余系数](../embedding/association/exact-cost.md)。只使用逐点的 $K\le G^2$ 不足以得出此式。
4. 另一方面，在普通臂上对两个有先后次序的停留时刻分别作切口，[同尺度平均饱和](../embedding/association/ordered-time.md)给出
   $$
        \sum_{x,y\in Q_R}|H(x,y)-\kappa G(x)G(y)|=o(X_R^2).
   $$
   [反射传递 (3)–(6)](third.md#二荷沿轴下界)使二荷在每个增长纪录半径上沿轴满足 $K(Re_1)/G(Re_1)^2\ge\kappa^2/2-o(1)$，并将严格超过 $\kappa^2/3$ 的差传到总平方泡图中固定比例的质量。这与第三步矛盾。

故 $\kappa=0$。在第一行取 $x=y$ 得第二行的逐点结论，$B_R\to\infty$ 给盒和结论。由[差方向无穷轨道的访问判据](../embedding/association/difference-line.md#结论)，$k_\delta=0$。对和方向，此时直接使用[入向尾计数 (2)](../embedding/association/inward.md#每一枚切口)，其右侧对 $x\in Q_R$ 求和至多 $C\sum_{Q_R}A(x)^2=o(B_R)=o(R)$。该式只用有限反向，不用正融合；$\kappa>0$ 在该文后半只为识别反向局部极限而用。如果额外轨道以正概率经过根，其前 $R$ 个入向步全部在 $Q_R$，与上式矛盾。经过别处可用同文的有限绕行移到根。

## 温度和外场的推论

* [联合极限 (5)](coherence.md#融合系数的上半连续性)把 (1) 的远点小量推广至温度也趋于 $\beta$ 及允许齐次正场趋零的情形，可以用共同鬼点代替远点。尤其 $s\to\beta$，$h\downarrow0$ 时，令 $M_s(h)=\langle\cos\theta_0\rangle_{s,h}$，在全格和同时长大的偶周期立方体上都有
  $$
                 \langle\cos(2\theta_0)\rangle_{s,h}=o(M_s(h)^2).
  $$
  固定支撑的任一总荷二读数也有同阶小量。沿有序侧 $s\downarrow\beta_m$，先取同向正场选态再令场强降零，仍有这个小量，分母用 $m_*(s)^2$。
* 对全格的固定 $\beta\in[\beta_\chi,\beta_m]$，以及从高温侧趋向磁化率起点，有
  $$
      \boxed{\quad
        \lim_{h\downarrow0}\frac{M_\beta(h)^3}{h}=\infty,\qquad
        \lim_{s\uparrow\beta_\chi}(\beta_\chi-s)\chi(s)=\infty .
      \quad}                                                          \tag{2}
  $$
  前者用[二荷响应下界](../large-charge/companion.md)及[适用的极限条件](susceptibility.md#零融合系数时倒数导数消失)，后者用同节的 (7)–(8)。这两式不排除幂律指数取均场值而伴有缓变因子。
* [正场倒数 (9)–(10)](susceptibility.md#同时趋近的正场倒数)给出全格 $s,t\to\beta$、$s\ne t$、$h\downarrow0$ 时
  $$
            |h/M_s(h)-h/M_t(h)|=o(|s-t|).
  $$
  若真有中间温区，[五次方增压改进](coherence.md#对增压估计的改进)适用其中任意正长度闭区间，不再需要指定正测度的温度子集。

## 仍需控制的量

固定二荷探针的衰减不直接控制在格距缩小时同时分开的四个普通自旋。因而 (1) 既未证明高斯性，也未证明非高斯性。若要从[荷二增长判据](../large-charge/chargecriterion.md)得到非高斯子列，需要 $Y_R$ 在某列有正幂增长。$Y_R=o(B_R)$ 与此条件可以并存。温度方面也还未得到 $\beta_\chi=\beta_m$。
