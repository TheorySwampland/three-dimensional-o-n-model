# 只付当前距离的多链标记比较与重配概率

三维最近邻零场铁磁单位球面 $O(N)$，本页取 $N=2,3,4$。取[周期磁化率端点](../continuity/endpoint.md) $\beta_*$ 的平移不变态，XY 也可取 $\beta_\chi$ 的全空间自由态。所有几何实验先在相应有限图进行，固定尺度和所有整数阶数取热力学极限，最后才令尺度增大。

令 $z=s^1+\mathrm i s^2$，$G(x)=\langle z_x\bar z_0\rangle,\ K(x)=\langle z_x^2\bar z_0^2\rangle$，$g,k$ 是相应的第一坐标轴值。记 $Q_R=[-R,R]^3\cap\mathbb Z^3$，距离取最大范数，$X_R=\sum_{Q_R}G,\ Y_R=\sum_{Q_R}K$。在 $Q_R$ 上取非负磁窗 $f$ 和标记权 $0\le w_x\le1$，满足
$$
 M=\sum f_x z_x,\quad \langle |M|^2\rangle=1,\quad
 X_R\|f\|_{\ell^2}^2\le C_0 .
$$
方差单位的等权磁窗符合此条件。写
$$
 D_n=\langle |M|^{2n}\rangle/n!,\quad d=1-D_2,\quad
 Q=\sum w_x z_x^2,\quad H_x=\langle M^2\bar z_x^2\rangle,\quad
 a_k=\frac{\langle M^{2k}\bar Q^k\rangle}{(2k)!},\qquad
 A=a_1=\tfrac12\sum_x w_x H_x .
$$

## 结论

取二进尺度 $R=2^j$，令 $b=\sqrt{k(R)},\ B=R^3 b,\ v_i=2^{3i}k(2^i)$。只在当前尺度要求
$$
 X_l/X_R\le C_0(l/R)^\rho\quad(1\le l\le R),\qquad
 v_i\le C_0 2^{\sigma(j-i)}v_j\quad(0\le i\le j),
 \qquad 0<\sigma<\rho\le2 .                                        \tag{1}
$$
没有向外的条件。每个固定整数 $k\ge2$ 都有 $0\le a_k\le A^k$，且
$$
 \boxed{\quad A\le C B,\qquad
 0\le A^k-a_k\le C_k A^{k-2} B^2
 \begin{cases}
 C_\delta\,d^{1/2-\delta},& N=2,\quad 0<\delta<1/2,\\
 d^{1/4},& N=3 .
 \end{cases} \quad}                                                  \tag{2}
$$
对 $N=4$，沿满足 (1) 且每个固定 $n$ 有 $D_n\to1$ 的序列，
$$
              0\le A^k-a_k\le o(1)A^{k-2}B^2 .                      \tag{3}
$$
$k=2$ 时约定零次幂为一。常数只依赖固定模型、$C_0,\rho,\sigma$ 及注明的参数。与[两标重配](rejoining.md)及[三、四分量的同号比较](heisenbergmark.md)相比，整盒的误差尺度从 $R^3Y_R$ 换成 $B^2=R^6 k(R)$。这两者的比值 $R^3k(R)/Y_R$ 允许趋零。没有在整盒荷二场的二阶矩上作这种替换。

特别地，取等权磁窗和 $w=1_{Q_R}$，固定 $(\rho,\sigma)=(7/4,5/4)$。在 (1) 上若普通磁场有高斯矩极限（以体积平均除以 $\sqrt{X_R/|Q_R|}$ 作测试定标），则
$$
                 A\asymp B,\qquad a_k/A^k\longrightarrow1.         \tag{4}
$$
这里允许一般的高斯协方差，且在 XY 中仅要求 $d\to0$ 即可。具体地，在 XY 的[独立标点后差方向重配](rejoining.md#重配概率)实验中，两个双荷标记间有至少一条直连开迹的概率至多 $C_\delta d^{1/2-\delta}$，对满足 (1) 的全部充分大尺度成立。为此无需预先知道两条单链相遇的概率。

## 多条链中一条链的高矩

记
$$
 J(l)=\frac{\sqrt{g(\lfloor l/4\rfloor)}}{X_l}
 \sum_{r=0}^l(1+r)^2\sqrt{g(r)k(\lfloor r/64\rfloor)},\qquad
 B_\epsilon^*=\max_{1\le l\le R}(R/l)^\epsilon l^3 J(l).
$$
这里的 $J$ 是[逐腿估计 (2)](tensorhardy.md)的距离权。先不要求 (1)。在球面配对图上取 $n$ 根正磁腿与 $n$ 根负磁腿，指定依次配对，保留真空配分归一，所得测度 $\Pi_n$ 总质量为 $D_n$。开放链按正端编号，给定图后逐点独立抽
$$
 (p_{0x},p_{1x},\ldots,p_{nx})\sim
 {\rm Dirichlet}(N/2+g_{0x},g_{1x},\ldots,g_{nx}),
$$
其中 $g_{0x}$ 是闭圈在 $x$ 的接合数，$g_{ix}$ 是第 $i$ 链的接合数，包含外端，参数为零的份额恒为零。令 $Z_i=\sum w_x p_{ix}$。在有限图中磁窗按实际方差重新定标。在 XY 中也可直接用有向流逐点配对表示，见[重配中的份额公式 (3)](rejoining.md)。两种表示相符，因为 $N=2$ 时每个闭圈权二恰为两种定向，开链的定向由外腿规定，边权和球面系数分别给每步 $J_e/2$ 与每点 $1/r_x!$，$r_x$ 为总接合数。

任意固定 $\epsilon>0,p\ge2$ 有
$$
 \boxed{\quad
 \limsup_{\rm vol}\int Z_1^p\,d\Pi_n\le C_{p,\epsilon}D_{n-1}(B_\epsilon^*)^p .
 \quad}                                                             \tag{5}
$$
关键是常数不依赖链数 $n$。先证明下述稀疏标记界。固定两两相距至少 $l$ 的 $m$ 个标记 $x_i\in Q_R$，$1\le l\le R$，令 $E$ 表示首链的两外端距所有标记至少 $l'=\max(1,\lfloor l/3\rfloor)$。则
$$
 \limsup_{\rm vol}\int 1_E\prod_i p_{1x_i}\,d\Pi_n
                       \le C_m D_{n-1} J(l')^m .                    \tag{6}
$$

对 $N=3,4$，把其余 $n-1$ 条链的端向量换成 $\sqrt2 e_3$，每条权仍是二。在首链每个指定位置选一个接合切开，沿链按次序给各切口两枚同号标签，依次为双负、双正、双负等，原终端在奇数次切开时改成正。每次切开多出一个内积二，乘上球面权比给 $1/(N/2+r_x)$，再计 $g_{1x}$ 个选择正是该点的条件份额均值。闭圈权不变。保留切口端头标签，可接回恢复原链。枚举至多 $2^m$ 种符号后，舍去平面各段的连接要求，垂直外腿按所有配对等权求和，得到平面标签矩与 $T^{2n-2}$ 一起积分，再除以 $(2n-3)!!$，其中 $T=\sqrt2\sum f_i s_i^3$，$(-1)!!=1$。

由[两块振幅比较](../os/vector/cluster.md)与[垂直磁腿 (6)](heisenbergmark.md)，上述每项至多为单独的平面标签矩乘 $D_{n-1}$。确实给定平面振幅平方后，两块方向独立。平面中性矩随各振幅平方递增，正交块是 Ising 或 XY，其 $T^{2n-2}$ 条件均值递减，振幅律满足 FKG。外端限制只作用于首链两端的位置，故在逐对外端比较时保留。对 XY 用[披露首链 (4)](rejoining.md)，披露后其余链总质量为削弱的 $D_{n-1}^s\le D_{n-1}$，再在单链作相同切口。

取热力学极限后，在每个平面矩中按[逐腿估计](tensorhardy.md)只把标记距离截至 $l'$，每个标记付 $C_m J(l')$。两普通端 $u,v$ 的权之积至多为
$$
 C_m [U(u)+D(|u-v|\vee1)][U(v)+D(|u-v|\vee1)],\qquad
 D(t)=\sqrt{g(\lfloor t/4\rfloor)},\quad U(u)=\sum_i D(|u-x_i|\vee1).
$$
这里 $D(t)$ 是距离权，区别于矩 $D_n$。两端重合也适用。由轴值和比较 $\sum_{Q_R}U^2\le C_m X_R$ 且 $\sup_v\sum_{u\in Q_R}D(|u-v|\vee1)^2\le C X_R$（$v\in Q_R$）。把两端按 $f_u f_v$ 求和，第一项用两次 Cauchy–Schwarz，交叉项先对只有距离权的端求和，平方项用对称核的行和，共付 $C_m X_R\|f\|_2^2\le C_m C_0$，如[独立两链的外端估计 (6)](exposed.md)。于是 (6) 成立。

取整数 $m\ge p$ 使 $m\epsilon>3$。边长 $r=L^h\le R$ 的半开格 $D$ 分为边长 $l=r/L$ 的子格。记 $S_D=\sum_{x\in D\cap Q_R}p_{1x}$，令 $V_D$ 为在该格内对 (6) 中所有合格的有序 $m$ 元组求和的样本值，包括指示函数。逐图有
$$
 S_D^m\le C_m\sum_{D'\text{ 直接子格}} S_{D'}^m+C_m V_D .
$$
若 $S_D>0$，按份额比例有放回抽 $m+2$ 点。只要至少一半概率两两相距至少 $l$，每个外端至多排除一个点（$l'=1$ 时只排除同点）。余下一个合格 $m$ 元组，对抽样槽位求并，得到 $1/2\le C_m V_D/S_D^m$。否则有一对过近的概率超过一半，此概率至多 $27(m+2)^2\max_{D'} S_{D'}/S_D$，取最大子格即可。

令 $F(r)=\limsup_{\rm vol}\sum_D\int S_D^m\,d\Pi_n$。由 (6)，$l'\ge l/5$，有
$$
 \begin{aligned}
 F(r)&\le C_m F(r/L)+C_m D_{n-1}(R/r)^3[r^3 J(l')]^m\\
 &\le C_m F(r/L)+C_{m,L}D_{n-1}(B_\epsilon^*)^m(r/R)^{m\epsilon-3}.
 \end{aligned}
$$
在 $r=1$ 用 $p_{1x}\le1$ 及 $D_n\le D_{n-1}$，得到 $F(1)\le C R^3 D_{n-1}$。这符合第二项，因为 $B_\epsilon^*\ge R^\epsilon J(1)$。取 $L$ 足够大使 $C_m L^{3-m\epsilon}<1/2$，迭代至不超过 $R$ 的最大 $L$ 幂。此时至多 $C_L$ 格覆盖 $Q_R$。由 $Z_1\le S_{Q_R}$ 得到 $m$ 阶界，再用 Hölder 和总质量不超过 $D_{n-1}$ 得 (5)。

在 (1) 下，由[单链有序二访 (6)](orderhit.md)的二进求和，
$$
 J(l)\le C b(R/l)^{3/2+\sigma/\rho}.
$$
该式的求和只用 $\sigma<\rho$ 和临界滑动红外 $X_d/X_l\le C(d/l)^2$（$l\le d$）。取 $\epsilon=3/2-\sigma/\rho>0$，得 $B_\epsilon^*\le C B$。因此 (5) 的全部固定阶均可用 $B$ 定标。这是本页使用临界性的主要环节，有限图本身不作临界尺度假设。

## 传到不同链上的标记

由[份额公式与余链比较](heisenbergmark.md)及其 [XY 版本](rejoining.md)，
$$
 \int Z_1\,d\Pi_1=A,\qquad
 \int Z_1\cdots Z_k\,d\Pi_n
 =\frac{\langle M^{n+k}\bar M^{n-k}\bar Q^k\rangle}{(n+k)!}
 \le a_k D_{n-k},\qquad n\ge k.
$$
每条指定链各切一次，变成两条从磁腿到对应标记的链，所有正磁腿同权给出阶乘。余链比较与 (6) 的处理相同。逐标记 $a_k\le A^k$ 已由所引两文证明。由 (5) 取 $n=1$ 得 $A\le C B$。

记 $\mathbb E_n$ 为除以 $D_n$ 后的概率平均。用[去掉重复编号 (9)](heisenbergmark.md)，对任意 $n\ge k$，
$$
 \mathbb E_n Z_1\cdots Z_k
 \ge k A^{k-1}\mathbb E_n Z_1-(k-1)A^k
                 - C_k A^{k-2}\mathbb E_n Z_1^2/n .                  \tag{7}
$$
这是对样本平均值的 $k$ 次幂用切线下界，再扣除有放回抽取时重复编号的代价。在有限图内用有限图上的 $A$，固定 $n$ 过热力学极限。(5) 使 (7) 的末项乘以 $D_n$ 后至多损失 $C_k A^{k-2}B^2/n$。

对 $N=4$ 先沿题设序列，固定 $n$ 用[同号插入传递 (1)](ratioinsert.md)，得 $\int Z_1\,d\Pi_n=(1+o(1))A$，这是相对误差。故 $(A^k-a_k)/(A^{k-2}B^2)$ 的上极限至多 $C_k/n$，再送 $n\to\infty$，得 (3)。$A=0$ 直接用逐标记上界。对 $N=3$ 由[稳定交错下界](heisenbergmark.md#下界与极限)，
$$
 \int Z_1\,d\Pi_n\ge
 (1-(n-1)\sqrt{2d}-\tbinom{n-1}{2}d) A .
$$
将 (7) 乘 $D_n\le1$，用 $D_{n-k}\le1$，取 $n=\lfloor d^{-1/4}\rfloor$ 即证 (2)。这里只在 $d$ 充分小时如此选择。

对 XY 再用[首链密度偏差 (5)](rejoining.md)，当 $n^2 d<1$ 时有
$$
 \mathbb E_n Z_1\ge A-C_p B(nd)^{1-1/p},\qquad
 D_{n-k}/D_n\le1+2knd,\qquad D_n\ge1/2 .
$$
第一式由首链密度相对单链的负偏差积分至多 $2nd$ 及 (5) 得到。于是
$$
 A^k-a_k\le C_{k,p} A^{k-2}B^2
                  \big[(nd)^{1-1/p}+1/n\big].
$$
取 $n=\lfloor 1/(2\sqrt d)\rfloor$，再取 $1/(2p)\le\delta$ 得 (2)。两种定量界在 $d$ 过大时用 $a_k\ge0,\ A\le CB$ 即可，$d=0$ 时固定 $n$ 取极限后再送 $n\to\infty$。这一段的各个误差界也都允许用 $B_\epsilon^*$ 代替 $B$ 而撤去 (1)。

## 在磁场高斯假设下保住分母

等权磁窗满足 $\langle|\sum_{Q_R}z_x|^2\rangle\asymp R^6 a$，这里 $a=X_R/|Q_R|$。高斯矩收敛使[四盒判据 (8)](orderhit.md)的第一项趋零，由 (1) 保证相应的固定倍率界。对等权磁窗的 $D_n$ 同样有 $D_n\to1$。具体地，光滑逼近盒窗时，厚度 $\gamma R$ 的边界层方差除以 $R^6 a$ 至多为 $C(\gamma+1/R)$，由 $X_{2R}\le C X_R$ 得出。各固定高阶矩由[普通配对上界](labelexchange.md)一致控制，故可用插值。在 XY 仅有 $d\to0$ 时，逐项的复 Wick 亏损非负，四个分离小盒的两个亏损平均各至多 $C a^2 d$，同样足够。

故至少一组三盒的 $H_{uv}(x)$ 平均不小于 $c ab$。将三盒求和放大到 $Q_R^3$，非负性和上述方差比较给 $A\ge cR^3 b$。于是 (2)–(3) 给出 (4)。在 XY 中，若 $d$ 小于固定正常数，刚才的四盒估计已经给出同样的 $A$ 下界。由[重配直连恒等式 (1)](rejoining.md)，所述概率为 $1-a_2/A^2$，代入 (2) 即得；其余 $d$ 用概率不超过一。

因此，在这些尺度上排除高斯性的一条充分条件，是证明独立单链按访问点标记后重配时，两个标记直连的概率不趋零。新估计免去了原来要求 $R^3k(R)$ 与 $Y_R$ 可比的条件。它没有把原图上的几何相遇换成重配后必然直连，亦没有给出直连概率的正下界。
