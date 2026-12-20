# 自由长方体的平均单端律与深部孔集的删除

**研究稿，待复核。** [深部首次命中](firstdeep.md)处理全格普通开迹，两个端点都远离候选命中盒。这里把探针改为**有限自由长方体自身**的普通开迹，允许磁窗端点靠近孔。自由边界下的回避概率未使用体积单调性。关键是先混合两端，用平移求和恢复单端律。

## 结论

取三维最近邻零场铁磁 XY，自由态磁化率阈值 $\beta_\chi$。全格自由二点与荷二二点记作 $G(x),K(x)$，轴值为 $g(r),k(r)$。记
$$
 X_R=\sum_{|x|_\infty\le R}G(x),\quad A_R=X_R/R^3,\quad
 D_R=X_R^2/R^3,\quad Y_R=\sum_{j=1}^R jg(j),\quad Z_R=X_R Y_R/R^2 .
$$
固定各边长为正的闭长方体 $B\Subset\{x_1>0\}$，$B_R=RB\cap\mathbb Z^3$。在关于 $x_1=0$ 对称的另一自由盒中取[单份折叠真空](../sector/fold.md)，$F$ 是触面迹走过的点集，$D=B_R\setminus F$。$G^{B_R},G^D$ 都在所示诱导子图上取自由二点，后者向外补零。先固定 $R$，仅让折叠真空所在的盒穷竭，记该上极限为 $\limsup_{\rm box}$。

假设 W，即方差定标的磁场每个标度子列极限的四点均满足 Wick 分解。任意 $0\le w_R\le1$ 支于 $B_R$，置
$$
 L_R=\limsup_{\rm box}\mathbb E
       \langle w_R,(G^{B_R}-G^D)w_R\rangle .
$$
有以下两条估计，常数及小阶对 $w_R$ 一致。

* 若 $\limsup_{|x|\to\infty}K(x)/G(x)^2>0$，则沿全部尺度
$$
                    L_R=o(X_R^3).                                    \tag{1}
$$
* 若 $K(x)/G(x)^2\to0$，则对任意固定 $0<\delta<1/10$，
$$
     L_R\le C X_R^2 X_{\lceil\delta R\rceil}+o_\delta(X_R^3).         \tag{2}
$$
其中 $C$ 与 $\delta$ 无关，第二条不需要 W。

因 $D_R\lesssim Z_R$ 及 $X_s\lesssim sY_s$，两条都给出
$$
 \boxed{\qquad L_R=o(R^3X_R)\quad\text{沿任意 }Z_R=O(1)\text{ 的列}.\qquad}       \tag{3}
$$
事实上 (2) 首项除以 $R^3X_R$ 至多为 $C(\delta+R^{-1})Z_R$，先让 $R$ 增大再令 $\delta\downarrow0$。在第一条下 (3) 只需 $D_R=O(1)$。

特别地，记 $\vartheta$ 为镜面反射，$G^-_{xy}=G(x-y)-G(x-\vartheta y)$。由[折叠式 (2)](../sector/fold.md)和 Ginibre 单调性，$\mathbb E G^D\le G^-$ 在自由盒极限中逐项成立。因此在 (3) 的适用列上有
$$
 \langle w_R,G^{B_R}w_R\rangle
          \le \langle w_R,G^-w_R\rangle +o(R^3 X_R).                \tag{4}
$$
若同一列还有[正源障碍 (6)](criticalcapacity.md)的固定试探势 $v$、正源 $w$ 与正间隙，取 $B$ 包住两个支撑，则沿此列最终
$$
 2X_R\langle w_R,v_R\rangle-X_R^2 E(v_R)
     -\langle w_R,G^{B_R}w_R\rangle\ge 3\epsilon R^3X_R,             \tag{5}
$$
沿用该文的 $E,\epsilon$ 和取样记号。有界正源用常数倍缩放 (4) 即可。故在这些列上只剩**无孔长方体的外部删除**，不必先估计孔集的容量。

## 自由长方体中混合两端

在 $B_R$ 上记 $J_R(a,u)=G^{B_R}(a,u)$，$\mu^R_{au}$ 是从 $a$ 到 $u$ 的[普通单份开迹](../switch/visit/ordinary.md)的未归一测度，总质量 $J_R(a,u)$。保留有源物理流的有向边重数。将起点移回原点后令
$$
              \nu_R=\frac1{R^3 X_R}\sum_{a,u\in B_R}\mu^R_{au}.
$$
其质量一致有界，因为 $J_R\le G$ 且 $X_{CR}\lesssim_C X_R$。取任一质量趋于 $m$ 的子列，则
$$
              \nu_R\ \longrightarrow\ m q                            \tag{6}
$$
在每个固定有限边集的物理流重数上作全变差收敛，其中 $q$ 为[全格任意方向单端律](densityfree.md)。因此在根处按通常配对核读出的任意固定步数普通前缀也收敛。这里不要求有限长方体内的点对二点有统一下界。

证明沿用[两端读数的闭圈法](endpointkernel.md)，说明改变体积后所需的每一步。若 $m=0$ 则已得结论。固定有限位移 $x$，约定盒外 $J_R=0$，则
$$
 \frac1{R^3X_R}\sum_{a,u\in B_R} J_R(a+x,u)\longrightarrow m .          \tag{7}
$$
将 $a+x$ 改作求和变量只损失 $O_x(R^2)$ 个起点，每点行和至多 $C X_R$。距盒壁固定厚度的起点也可舍去。距起点固定距离内的终点贡献为 $O(1/X_R)$，临界性给 $X_R\to\infty$。对任意固定 $x,y$，当 $a$ 距边界趋于无穷，$J_R(a+x,a+y)$ 一致趋于 $G(x-y)$，由自由小盒和全格夹逼。因此在 (7) 的和内还可乘任一这样的局部二点因子，极限相应乘以 $G(x-y)$。

给每份有源流加独立真空，在和方向均匀配对，令 $I_x$ 表示辅助开迹访问 $a+x$。在扩充的 $\nu_R$ 上记积分为 $\nu_R[\cdot]$。由[一访与二访 (2)](endpointkernel.md)，用 (7) 分别求和，在几何平均项用 Cauchy–Schwarz 得
$$
 \begin{aligned}
 \lim_R \nu_R[I_x]&=mG(x),\\
 \limsup_R\nu_R[I_xI_y]&\le
 m G(x-y)\big(\sqrt{G(x)}+\sqrt{G(y)}\big)^2 .
 \end{aligned}                                                         \tag{8}
$$
若有点在盒外，其指示量取零。令 $S_r=\{x:r\le |x|_\infty<2r\}$，$N_r=\sum_{S_r}I_x/\sum_{S_r}G(x)$。取 $r_j$ 为二进 $r^{5/2}g(r)$ 的递增历史纪录半径。按[辅助开迹壳平均 (3)](endpointkernel.md)，
$$
 \limsup_R \nu_R\left[\left(\frac1l\sum_{j=1}^l N_{r_j}-1\right)^2\right]
              \le C m/l .                                            \tag{9}
$$
确切地，固定壳先取 $R$ 极限，(8) 给每壳均值 $m$，二阶矩上界 $Cm$。纪录壳内 $G\asymp A_r$，对 $s\ge4r$ 两纪录有 $A_s/A_r\lesssim r/s$。对 $y\in S_s$ 求和时将壳平移 $x\in S_r$ 只多出两圈总质量 $O(rs^2A_s)$，故交叉矩上极限至多 $m(1+C\sqrt{r/s})$。求和即为 (9)。

固定根旁一组有限有向边，将两份物理流在这些边上的各副本独立以概率 $1/2$ 保留。第一份的指定稀疏表为 $U$，第二份要求为反向表 $\bar U$。按[闭圈权重 (4)](endpointkernel.md)把这些副本两两配成二步闭圈，取事件指示乘以指定配对概率的倒数，记为 $W_U$。读数遇盒外边时置零。$W_U$ 的二阶矩对 $R$ 一致有界，因为倒数至多为局部重数的固定次多项式，所需有源重数界见[有源指数矩 (3)](shellpower.md)。同一界给物理重数在固定边集上的紧性。

沿物理重数的任一局部收敛子列，令 $p^\circ(U)$ 表极限有限测度的稀疏表质量，$\rho(U)>0$ 表全格真空中该表的概率。真空局部收敛由有限边阶乘矩和指数矩得到，固定边的阶乘矩只涉及有限 Fourier 荷，故在离壁趋远时一致。于是
$$
                    \nu_R[W_U]\longrightarrow p^\circ(U)\rho(U).
$$
对 $y\in S_r$ 不在读数支撑，令 $b=a+y$。闭圈换向恒等式给
$$
 \nu_R[W_U I_y]=\frac1{R^3 X_R}\sum_{a,u}
 J_R(a,b)J_R(b,u)\Pr^R_{a-b}(U)\Pr^R_{u-b}(\bar U),                  \tag{10}
$$
读数都在 $a$ 旁，舍去缺少读数边的起点。固定 $y$，$\Pr^R_{a-b}(U)$ 在内区趋于全格 $\pi_y^\circ(U)$，同样由阶乘矩求得。最后一个概率与真空概率的差乘以 $J_R(b,u)$ 后，绝对值至多
$$
                  C_U A_r\sum_{v\in T}G(a+v-u),                      \tag{11}
$$
其中 $T$ 是读数的固定顶点集并入原点。事实上用[中性读数分离](endpointkernel.md#中性局部读数的分离)的 Fourier 展开，将 $\bar U$ 的中性荷团与 $u-b$ 分开。若跨组连到 $b$，付一条 $O(A_r)$ 的腿，余矩中 $u$ 再接回局部团。若跨组连到 $u$，则余下 $b$ 接回局部团。负偏差由换号及 Ginibre 控制，标签数的多项式可由 Fourier 系数吸收。该论证使用当前自由图上的交换，最后增边放到全格。特别地 (11) 不含可能很小的有限盒二点作分母。

将 (11) 对 $u$ 求和至多 $C_U A_r X_R$。故 (7)、(10) 给
$$
 \limsup_R\left|\nu_R[W_U N_r]
   -m\rho(U)\frac{\sum_{y\in S_r}G(y)\pi_y^\circ(U)}
                       {\sum_{y\in S_r}G(y)}\right|\le C_U A_r .
$$
依次对前 $l$ 个纪录平均，再令 $l\to\infty$。由 (9) 及 Cauchy–Schwarz，左边的测试读数平均可换成 $\nu_R[W_U]$ 的极限。全格单端唯一性给 $\pi_y^\circ(U)\to q^\circ(U)$。消去 $\rho(U)$ 得 $p^\circ(U)=m q^\circ(U)$，由二项稀疏的单射性即得 (6)。

## 从首达处反向读取

$L_R$ 由逐项单调性至多为 $w_R=\mathbf1_{B_R}$ 的值。一个端点已在 $F$ 的代价至多
$$
 C X_R\sum_{a\in B_R}g(2a_1)\le C X_R^2,
$$
这里使用[触面概率的去偏](deepcapacity.md)及 $g(2a_1)\lesssim_B A_R$。以下固定 $S=F\cap B_R$。若两端在 $D$，仅保留避免 $S$ 的普通开迹，其全图质量至多为 $D$ 的自由二点。这是因为未走到 $S$ 的每条带标记路径在删点后配分比只会增加，见[首达面证明](firstsurface.md)。故差值至多是命中 $S$ 的质量。

先设荷二比有正上极限。对从 $u$ 到 $v$ 的普通开迹按首次命中 $a\in S$ 分解，在该次到达后的离开边 $a\to y$ 切断。依照[首次命中式 (6)](firstdeep.md)，对 $v$ 求和后代价至多
$$
 C X_R\sum_{a\in S}\mu^R_{au}\{\text{离开起点后不再访 }S\}.           \tag{12}
$$
切口之前把 $a$ 当作最后一次停止，并把这段反向，保留原来的回避条件。余段用 Ginibre 去掉路径削弱，再用全格行和界。此处 $u,v\in D$，故原路首次到达 $a$ 后必有离开边。

将 (12) 对 $u$ 求和并对 $F$ 平均。取固定步数 $p$，距盒壁不超过 $p$ 的 $a$ 用去偏命中概率与行和界，代价 $O_B(pX_R^3/R)$。对其余 $a$，按折叠局部时间 $\Lambda_a$ 偏置并选出经过 $a$ 的触面迹。原路的回避要求使反向前缀的前 $p$ 步与该触面迹从根出发的两条前缀各前 $p$ 步至多共用起点。若普通链不足 $p$ 步则暂计为坏事件，这部分在 (6) 中趋零。由[根处去偏与二阶矩](rootisolation.md)，在固定的普通探针前缀 $\eta$ 下，所需的折叠概率至多
$$
 C g(2a_1)\sqrt{\Pr_{*,a}(\text{上述两种前缀至多共用起点}\mid\eta)} .
$$
确实条件于几何，$\Lambda_a$ 的均值在命中时至少为 $1/(k_a+1)$，$k_a$ 为接合总数，在根偏置下有一致二阶矩。这里已对折叠盒取上极限。

由[任意端距的双端独立](enddirection.md)，固定 $p$ 时，根偏置前缀律一致趋于两份独立单端律 $q$ 作和方向重配得到的根前缀律。它与独立探针一起使用，误差对探针前缀一致。用 $g(2a_1)\le C_B A_R$、Cauchy–Schwarz 与 (6)，将 (12) 的总和除以 $X_R^3$ 后，上极限至多为
$$
 C_B\sqrt{\Pr\{\text{独立无限根与普通无限探针的前 }p
                          \text{ 步至多共用起点}\}} .
$$
这里 $X_R A_R R^3 X_R=X_R^3$，$\nu_R$ 的质量一致有界，可逐子列取质量极限。最后令 $p\to\infty$，由[发散势相遇 (1)–(2)](densityescape.md)右端趋零，证明 (1)。

## 荷二比趋零

只用普通开迹的一访并集界。给定 $a$，在 $B_R$ 中从 $u$ 到 $v$ 访问 $a$ 的质量等于 $\langle z_a^2\bar z_u\bar z_v\rangle_{B_R}$，见[一访恒等式](../switch/visit/ordinary.md)。由 Ginibre 可放大到全格，且至多为 $G(a-u)G(a-v)$。任一端距 $a$ 不超过 $\lceil\delta R\rceil$ 的总和至多 $C X_R X_{\lceil\delta R\rceil}$。若两端都更远，由[逐腿反射 (1)](pointmirror.md)及 $k(r)=o(g(r)^2)$，每项至多
$$
 C\sqrt{k(\lfloor\delta R/8\rfloor)G(a-u)G(a-v)}
           =o_\delta(A_R^2).
$$
因此远端总和是 $o_\delta(X_R^2)$。乘上 $a$ 被触面迹访问的概率再对 $a$ 求和，代价至多再乘 $C X_R$，证毕。

临界性在 (6) 的纪录壳、单端极限及 W 下的根相遇输入中使用。式 (4) 尚未给出长方体外部删除的逆能量上界。若荷二比趋零而 $D_R$ 有界、$Z_R$ 无界，还要控制 (2) 的近端项，此处没有假定 $X_{\delta R}/X_R$ 一致趋零。
