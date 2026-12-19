# 四端传递与两条同层通路之间的指数差

本页考察[单个接线点的通行概率平方](terminal.md)的一种可能增强。固定偶重图，在接线点以外配对。四个标号端头的两个符号积之间的协方差恰为**不同颜色**的双通路概率的两倍。若要求两条路同时出现在一次普通配对中，即使允许任意绝对常数，逐重图的反向比较也不成立。

## 四端协方差

端头 $i,j,a,b$ 都指向同一接线点 $v$，彼此为不同的边副本。$\sigma$ 为均匀平衡定向，在 $v$ 外均匀配对进出半边。端头开迹及闭迹都可独立反向。置
$$
 A=\{i\leftrightarrow j\},\quad B=\{a\leftrightarrow b\},\quad
 C=\{i\leftrightarrow a,\ j\leftrightarrow b\}
 \cup\{i\leftrightarrow b,\ j\leftrightarrow a\}.
$$
这里 $\leftrightarrow$ 只指两端头属于同一条开迹。令
$$
 \tau=\operatorname{Cov}(\sigma_i\sigma_j,\sigma_a\sigma_b)
     =\Pr(C)+\operatorname{Cov}(\mathbf1_A,\mathbf1_B).                 \tag{1}
$$
后一式由开迹独立反向得到。取同一图上独立的第二套定向 $\delta$，两定向相同的副本为红，其余为蓝，均取第一套方向。给定分色，两套是各自图上的独立均匀平衡定向，各自独立作上述配对。那么
$$
 \boxed{\qquad
 \tau=2\Pr(\text{两色配对中发生 }C\text{ 且两条开迹异色}).
 \qquad}                                                             \tag{2}
$$
事实上 $2\tau$ 为
$(\sigma_i\sigma_j-\delta_i\delta_j)(\sigma_a\sigma_b-\delta_a\delta_b)$ 的期望。两括号同时非零要求 $i,j$ 异色且 $a,b$ 异色。此时乘积是 $4\sigma_i\sigma_j\sigma_a\sigma_b$，对两色的独立反向求和即得 (2)。

退火时用[正场双份律](../lee/partner.md)，令四个源腿的起点依次为 $x,y,z,w$，对应的源耦合为 $h_x,h_y,h_z,h_w$，可在同址使用不同的标签。$K_{xz}=\langle Y_xY_z\rangle$ 为单份的横向核。则
$$
 \mathbb E\sum_{i,j,a,b}^{*}\tau
 =4h_xh_yh_zh_w\big(K_{xz}K_{yw}+K_{xw}K_{yz}\big).                    \tag{3}
$$
求和按指定位置取互异的有序标号副本。确实 (2) 中两色恰为两份独立的原图流。在单份中，指定两点的成对源腿数期望为 $h_xh_zK_{xz}$，由源腿的方向负积或直接插入两个正弦得到。每种配对有两种分色。

## 双边链

取 $n+2$ 个排成直链的顶点，每对相邻点之间有两条带标号平行边，每点另有两条源腿。左端两腿记为 $i,j$，右端两腿记为 $a,b$。各点不计接线点时，端点度四，内点度六。则
$$
 M=\begin{pmatrix}2&2\\2&4\end{pmatrix},\quad
 u=\sqrt2\binom12,\quad u'=\sqrt2\binom{-1}2,\quad Z_n=u^\mathsf T M^n u,
$$
其中 $Z_n$ 是平衡定向数。有
$$
 \Pr(C)=\frac{4(2/3)^n}{Z_n},\qquad
 \tau=\frac{64\cdot4^n}{Z_n^2},\qquad
 \frac{\tau}{\Pr(C)}=\frac{16\cdot6^n}{Z_n}\longrightarrow\infty .      \tag{4}
$$

**定向计数。** 双边沿链的净流 $q$ 取 $-2,0,2$，对应重数 $d(q)=1,2,1$，其他 $q$ 的重数为零。相邻两个割之间的源腿定向数等于 $d(q-q')$。将割重数的平方根分给两侧，传递矩阵为
$\sqrt{d(q)d(q')}d(q-q')$。端点向量是 $d(q)^{3/2}$。在偶子空间，取 $q=\pm2$ 两态的归一化和以及 $q=0$ 态为基，就得到 $M,u$。插入 $-\sigma_i\sigma_j$ 时，$q=0$ 取正，$q=\pm2$ 取负，故把 $u$ 换成 $u'$。右端同理。于是
$$
 \tau=\frac{(u'^\mathsf T M^n u')(u^\mathsf T M^n u)-
                  (u'^\mathsf T M^n u)^2}{Z_n^2}
      =\frac{\det(u,u')^2(\det M)^n}{Z_n^2}.
$$
这给出 (4) 的中式。

**配对计数。** 发生 $C$ 时两个从左到右的开迹都要经过链上每个割，所以每个割的两条边恰各用一次。每个顶点上两种穿行分配均可选，内点剩下的两条源腿彼此配对。因此有 $2^{n+2}$ 种无向配对，每种形成 $n+2$ 条开迹，无闭迹，给出 $2^{n+2}$ 种定向。均匀进出配对的分母为 $(2!)^2(3!)^n$，得 (4) 的首式。由于 $M$ 的特征值为 $3\pm\sqrt5$，且最大特征值小于六，末式为指数增长。

## 切开一条内部边

回到一般偶图，先在 $v$ 外做无向配对，令 $c$ 是内部边副本，$O$ 为它在某条开迹上的事件，$Q=\Pr(O)$。$A$ 仍表示两条源腿 $i,j$ 相配，$p=\Pr(A)$。置
$$
 s=\Pr(\text{连接 }i,j\text{ 的开迹经过 }c),\qquad t=\Pr(A\cap O).
$$
将 $c$ 切成接到 $v$ 的两条新腿 $a,b$，用撇号表示新图。局部配对分母不变。原先 $c$ 在闭迹上时，闭迹变成开迹，可定向数不变。在开迹上时则分成两条开迹，可定向数加倍。因此
$$
 \Pr'(B)=\frac{1-Q}{1+Q},\quad
 \Pr'(A)=\frac{p+t-2s}{1+Q},\quad
 \Pr'(A\cap B)=\frac{p-t}{1+Q},\quad
 \Pr'(C)=\frac{2s}{1+Q}.
$$
代入 (1) 给
$$
 \tau'=\frac{2(2s+pQ-t)}{(1+Q)^2}.
$$
故 $t-pQ\le2s$。但若有统一 $pQ-t\le C_0s$，则上图的 $\tau'/\Pr'(C)$ 一致有界，与 (4) 矛盾。应用反例时，为使接回边 $c$ 不成为自环，可先把右端一条源腿细分一次，二度点的定向和配对都被强制，不改变读数。此例仅排除逐图控制，不排除三维临界加权后的估计。
