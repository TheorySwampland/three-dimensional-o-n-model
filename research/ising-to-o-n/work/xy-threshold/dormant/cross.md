# 两种单臂相互削弱后的长腿

取[剩余物理配对](physical.md)的三维最近邻零场 XY 和低一阶空窗假设。假定有非零剩余流。记 $\mathbf P_i^L,\mathbf P_i^Q$ 为剩余、普通两种带时间物理射线的测度，质量依次是 $h(i),1$。这两个测度均含全部停留时间。整条射线的剩余半径写 $p_v=\sqrt{1-T_v}$。沿用[混合二荷](inward.md)的 $H(i,j)$。以下推导待复核。

对任意确定的 $0<r_v\le1$，记
$$
   h_i(r)=\inf_{D\ {\rm 有限}} L^{r|_D}(i),\qquad
   \Lambda_i(r)=\inf_{D\ {\rm 有限}} a_i^{r|_D}.
$$
这里 $r|_D$ 在 $D$ 外置一，改动有限处时用[重数乘子](physical.md#任意有限削弱下的比较)作定义。两者对半径均单调，尤其沿一条链的前缀 $p^{(k)}$ 有 $h_i(p^{(k)})\downarrow h_i(p)$，$\Lambda_i(p^{(k)})\downarrow\Lambda_i(p)$。事实上每个固定点的实际时间最终不再变化。

## 结论

对任意固定 $i,j$，令
$$
   B(i,j)=\int p_j\Lambda_j(p)\,d\mathbf P_i^L .
$$
则
$$
 \boxed{\begin{aligned}
        B(i,j)&=\int p_i h_i(p)\,d\mathbf P_j^Q,\\
        H(i,j)&=B(i,j)+B(j,i),\\
         0&\le h(i)-B(i,j)\le 2h(j).
 \end{aligned}}                                                       \tag{1}
$$
尤其 $B(i,i)=H(i,i)/2$，这个数在 $(0,h(i)/2]$。更强地，在各自的整条链上有

$$
 \boxed{\begin{array}{ll}
  \mathbf P_i^L\text{ 几乎处处} & \Lambda_j(p)>0 \quad \text{对所有 }j,\\
  \mathbf P_i^Q\text{ 几乎处处} & h_j(p)>0 \quad \text{对所有 }j .
 \end{array}}                                                        \tag{2}
$$

与此同时 $\mathbf P_i^Q$ 下 $\Lambda_j(p)=0$ 对全部 $j$ 几乎必然成立，见[普通臂的最后离盒](../../embedding/association/last-exit.md#结论)。故若存在剩余流，普通臂去掉的半径对两类长腿会给出不同的零与非零判定。反过来，若能证明剩余臂也使普通长腿在正概率下消失，就排除了剩余流。

## 物理射线的似然比

两种根线包含时间后的测度互奇。确实若它们有共同非零部分，可按[删迹后的真空 (1)](physical.md#结论)的共同条件核补齐未用箭头，再加上根线自身的箭头。这样会给出 $\mathcal L_i$ 与 $\mathcal Q_i$ 的共同非零部分，违背[剩余与普通的分解](residual.md#结论)。

给定从 $i$ 开始的 $k$ 步前缀及离开各点前的时间，令 $a$ 为当前位置，$r=p^{(k)}$。在此前缀上两种测度由[前缀密度 (6)](physical.md#后段根远去时的局部真空)互相绝对连续，因而有
$$
 \begin{aligned}
  \frac{\Lambda_a(r)}{h_a(r)}&\longrightarrow0
                                &&\mathbf P_i^L\text{ 几乎处处},\\
  \frac{h_a(r)}{\Lambda_a(r)}&\longrightarrow0
                                &&\mathbf P_i^Q\text{ 几乎处处}.
 \end{aligned}                                                       \tag{3}
$$
只须在两种有限测度之和下，求各自密度的前缀条件期望，令前缀增大到整条带时间射线。在这里仅用箭头表的尾事件还不能推出 (3)；删迹后条件核的识别使互奇性传到了带时间射线上。

## 一枚负腿的两种连接

固定 $w$ 和一组只改有限处的正半径 $r$。在一份 $\mathcal L^{\,r}_{i+j-w}$ 流中给 $i,j$ 两枚编号正腿和 $w$ 一枚负腿，按物理方向逐点均匀配对。记 $M^r(i,j;w)$ 为 $i$ 走到无穷、$j$ 接 $w$ 的质量。任意标号重合时仍保留外腿及可能的零长度连接。写 $M=M^{\mathbf1}$。由[排除额外入向尾](physical.md#排除额外入向尾)有
$$
      M^r(i,j;w)+M^r(j,i;w)= L^r(i+j-w).
$$
其中
$$
 \boxed{\quad
    h_i(r)G^r(j,w)-2h_j(r)G^r(i,w)
       \ \le\ M^r(i,j;w)\ \le\ h_i(r)G^r(j,w) .
 \quad}                                                              \tag{4}
$$
先披露全部 $j$ 至 $w$ 的有限段及时间，令 $t$ 为它留下的相对半径。把余图求和得
$$
       M^r(i,j;w)
         =G^r(j,w)\,\mathbb E^{\,r}_{jw}[t_i h_i(rt)] .
$$
这是单条有限开迹的[普通时间密度](../../os/vector/suffix.md#时间密度)乘上余图的单源读数。选定所用的编号副本和配对，各点阶乘按前缀证明消去，另一个正外腿给 $t_i$。余图有唯一射线，因此没有更多连接限制。由 $h_i(rt)\le h_i(r)$ 得上界。另一方面[两份流的换腿下界 (9)](residual.md#剩余部分上的换腿)同样适用于有限改图，故
$$
          L^r(i+j-w)\ge h_i(r)G^r(j,w)-h_j(r)G^r(i,w).
$$
减去 $M^r(j,i;w)$ 的上界即得 (4)。

## 先读无穷的那一支

在 $M(i,j;w)$ 中先读从 $i$ 出发的 $k$ 步。到点 $a$ 时照旧记剩余半径 $r$。有精确式
$$
             M(i,j;w)
                =\int r_j r_w\,\frac{M^r(a,j;w)}{h_a(r)}
                                             \,d\mathbf P_i^L.        \tag{5}
$$
事实上指定前缀后，余图要保留 $a$ 的无穷射线和 $j$ 至 $w$ 的有限段。与一枚外腿的前缀密度相比，$r_a$ 和真空乘子都一样，多了 $r_j r_w$，且源质量由 $h_a(r)$ 换为 $M^r(a,j;w)$。这个计算只要求已读的 $k$ 步是射线的前缀，没有假设该前缀与另一条有限开迹不交。

将 (5) 除以 $G(w)$，固定 $k$ 送远 $w$。由 (4)，积分内含分母 $G(w)$ 的量，上极限至多 $r_j\Lambda_j(r)$，下极限至少
$$
         r_j\Lambda_j(r)-
           \min\left\{1,\ 2h(j)\frac{\Lambda_a(r)}{h_a(r)}\right\}.
$$
这里 $r_w$ 最终为一，$G^r(j,w)/G(w)\to\Lambda_j(r)$ 取自有限改动的普通端，且 $r_j\Lambda_j(r)\le1$。上界的支配只须 $G(j-w)/G(w)\to1$。由 (3) 再令 $k\to\infty$，得
$$
                \lim_{|w|\to\infty}\frac{M(i,j;w)}{G(w)}
                                     =\int p_j\Lambda_j(p)\,d\mathbf P_i^L .
                                                                        \tag{6}
$$

## 再读通向远点的那一支

改为先读从 $j$ 出发的 $k$ 步。只考虑 $w$ 离 $j$ 大于 $k$ 时。用 $\mathbf P_j^Q$ 读这个前缀，仍写 $a,r$ 为前缀末点和剩余半径。相同的计算给
$$
             M(i,j;w)
                =\int r_i r_w\,\frac{M^r(i,a;w)}{\Lambda_a(r)}
                                             \,d\mathbf P_j^Q .
$$
对固定 $k$ 送 $w$ 远去。由 (4)，除去 $G(w)$ 后，积分量的上极限至多 $r_i h_i(r)$，下极限至少
$$
          r_i h_i(r)-
           \min\left\{h(i),\ 2\frac{h_a(r)}{\Lambda_a(r)}\right\}.
$$
此处不能只因分母处处正就用有界收敛。对固定 $k$，上界为
$C_k h(i)/\Lambda_a(r)$，因 $a$ 在 $j$ 附近有限点集中，$G^r(a,w)\le G(a-w)$。该量在 $\mathbf P_j^Q$ 下可积，恰因前缀密度含 $\Lambda_a(r)$，其余因子有界，步列有限多，时间积分域体积有限。于是可先在积分外得上、下极限的界，再按 (3) 送 $k\to\infty$，得 (6) 的左边也等于 $\int p_i h_i(p)\,d\mathbf P_j^Q$。两种编号相加，再用 (4) 于原图，证得 (1)。

## 几乎必然的存活

给任意确定 $p$，$\Lambda_i(p)$ 是否正与 $i$ 无关，$h_i(p)$ 亦然。由[改图上的单访率](physical.md#任意有限削弱下的比较)即有
$$
                 h_i(p)\ge G^p(i,j)h_j(p),
$$
普通系数同理，任何固定两点用有限路有 $G^p(i,j)>0$。选 $j$ 使 $h(j)\to0$，这是[剩余的好壳平均](residual.md#结论)的推论。按 (1)，在 $\mathbf P_i^L$ 下 $p_j\Lambda_j(p)$ 的积分趋于总质量 $h(i)$，被积函数至多一。故普通长腿全部消失的事件为零。这一步没有对剩余流假设尾平凡。

为证另一条，先说明 $h_i(p)>0$ 对有限处正半径改动不变。若本来的值为 $c>0$，先用有限改动 $r=p|_D$ 逼近它。任一固定有向边在 $\mathcal L_i^r/h_i(r)$ 下的重数期望一致有界，因为降阶乘将其分子写为边率乘一个固定表的 $L^r$，由单调性至多为未改图的相应值，分母至少 $c$。因此再乘一组固定有限处的正削弱，按 Jensen 至多损失一个固定乘法常数，真空分母的相应比至多一。让 $D$ 耗尽保持正性。恢复固定半径只会增大读数，比较两组半径的逐点最小值即得断言。

在 $\mathbf P_i^Q$ 下 $p_i h_i(p)$ 的积分为 $H(i,i)/2>0$。其正性是普通单源整图上的尾事件。确实图中只有一条无穷根线，有限处改动半边、编号和配对只能改变有限多段以及有限个圈，射线的无穷尾保持不变；时间可由逐点独立均匀数给出，故剩余半径也只改有限处。由[单源整图尾平凡](../../embedding/association/source-tail.md#结论)该事件概率为一。至此得 (2)。

特别按[普通长腿在尾部无损](../../embedding/association/tail-cost.md#结论)，对 $\mathbf P_i^L$ 几乎每条链，同时对全部固定 $j$ 有
$$
                      \Lambda_j(p|_{Q_R^c})\longrightarrow1 .
$$
这里没有将固定 $j$ 换成射线上的移动位置。取 (3) 时末点 $a$ 正在随前缀移动，这两个量词并不等价。
