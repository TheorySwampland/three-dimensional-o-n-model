# 平面半径下截取边缘并排除三块

**研究推导，待复核。** 取[坏点对外的多点首项](bound.md#小窗上的首项)的三维最近邻零场球面，固定有限 $N\ge4$，在偶周期磁化率端点 $\beta_*$ 先取偶周期热力学极限，假设 W，沿可积二荷纪录及主磁窗 $f$ 的共同子列用大周期逼近，给第四轴加 $tX_f^4$，$t^2\tau$ 留在固定正紧区间。在这一范围内任意取剂量。按[场桥律](row.md#结论)抽出旧桥，实际余表为 $a$。取[分割事件](../continuation/link/copies.md#少有跨越的每块都要承担一份完整的二荷方差) $A_m(\zeta,\delta)$，分割可按全部旧桥选择。则
$$
    \boxed{\quad
       \lim_{\delta\downarrow0}\limsup_R
                 \Pr(A_m(\zeta,\delta))=0,\qquad m>2,\quad\zeta>0 .
         \quad}                                                     \tag{1}
$$
$N=3$ 的结论见[两块反序的证明](../continuation/link/boxes.md)。本页只用给定平面半径后的角度 Ginibre，无须半径本身正关联。

## 真实余图中的两种点权

在给定 $a$ 的零场余图上，再给定第一、二轴平面在各点的实际半径 $\rho$。角度条件律是零场铁磁 XY，记期望为 $C$。记 $\mathbb E$ 是旧桥及 $\rho$ 的总平均，故 $\mathbb E C$ 在平面读数上就是带实场的原图期望 $\langle\cdot\rangle_t$，见[留空轴的展开 (2)](../duplicate/field.md#额外的零方向)。$z=s^1+\mathrm i s^2$ 含实际半径。写
$$
          H_i=C(z_i^2\bar z_f^2),\qquad
          K_{il}^\rho=C(z_i^2\bar z_l^2) .
$$
两种均非负实数。在任意固定的内支格盒 $I$ 上，
$$
 \boxed{\qquad
          \frac{\mathbb E K_{il}^\rho}{b^2},\qquad
          \frac{\mathbb E H_i H_l}{b^2}
         \quad\text{关于 }\omega_i\omega_l\text{ 一致可积},\quad
         \omega_i=R^{-3},\quad b=b_R .
 \qquad}                                                            \tag{2}
$$
第一项见[二荷谱估计](../duplicate/spectral.md#结论)。对第二项，在每张角图用[余弦的 Ginibre 比较](../continuation/link/boxes.md#有限图上乘积的方向)，再取平均，
$$
        \mathbb E H_i H_l \le
          \tfrac12\left\langle z_i^2 z_l^2\bar z_f^4
                              +z_i^2\bar z_l^2 |z_f|^4\right\rangle_t .
$$
第一项是 $4!\, W_{il}(t)$。第二项至多为 $16\langle z_i^2\bar z_l^2 e^{X_f^1}\rangle_t$，因为 $X_f^1=(z_f+\bar z_f)/\sqrt2$，展开逐项非负。在总场 $tX_f^4+X_f^1$ 下，按[接场的腿数 (2)](../larger/pair.md#有限图上按磁端接法分开)，
$$
 \frac{\langle z_i^2\bar z_l^2 e^{X_f^1}\rangle_t}
      {\langle e^{X_f^1}\rangle_t}
                 =K_{il}(T)+l_{il}(T)+\tfrac14 W_{il}(T),
                           \qquad T=\sqrt{t^2+1}.
$$
每根接场的腿只见第一轴的分量，未接标记的场用转动不变性合成 $T$。分母至多 $e^{1/2}$，用 $P((t^2+1)/2)/P(t^2/2)$ 和 $(\log P)'\le1$，其中 $P$ 如[点对表的构造](bound.md#构造点对表)。由[一访双访 (1)](../harmonic/sharp.md#结论)以及第一项已经得到的结论，证明 (2)。这里没有用两枚同号复荷直接作 Ginibre 乘积。

## 一窗的磁平方投影

取 $n$ 个互异内点，在这些点分别放[小窗](bound.md#小窗上的首项) $w_j$，半径 $u$ 充分小，$\mathcal C_j=2\alpha^2\int w_jG^2w_j$。以下把各窗归一为单副本二阶矩一，写
$$
       v_{ji}=\frac{\omega_i w_j(i/R)}{b\sqrt{\mathcal C_j}},\qquad
       Q_j=\sum_i v_{ji} z_i^2,\qquad
       \nu_j(i,l)=v_{ji}v_{jl}K_{il}^\rho,\qquad
       Y_j=\|\nu_j\|=C(|Q_j|^2).
$$
由[横向单窗常数 (2)](../harmonic/sharp.md#结论)，每个固定 $n,u$ 有 $\limsup_R\max_j\mathbb E Y_j\le2$。

取 $\delta_R\downarrow0$，$A=A_m(\zeta,\delta_R)$。任给 $\eta>0$，可取只看旧桥的 $A'\subset A$，$\Pr(A\setminus A')\to0$，和依旧桥选取的磁平方多项式 $P_j$，使在 $A'$ 上
$$
    2\langle Q_j\overline{P_j}\rangle_a-\langle|P_j|^2\rangle_a\ge m-\eta,
       \qquad \langle|P_j|^4\rangle_a\le C_m,\qquad
    0\le C(z_i^2\overline{P_j})\le c_* H_i .                         \tag{3}
$$
$C_m$ 不依赖 $n,u,\eta$，$c_*$ 可依赖这些参数。确实按[分别投影](../continuation/link/copies.md#分别投影)和[全部分量的一访行](row.md#对分割的用途)，在高斯极限用正求积逼近
$\alpha\sum_{\ell=1}^m{:}\mathcal Z_\ell^2{:}(w_j)/\sqrt{\mathcal C_j}$，它的二阶矩为 $m$。归一分块以及高斯逼近见[投影式 (2)](decorate.md#在不同块上逐桥插入一枚二荷)。这里只用一枚二荷的情形，该式直接由一访行得出，无需先对剂量积分。磁读数的四阶及八阶收敛按[指定配对 (1)](../arrival/linear.md#结论)。二阶齐次高斯多项式的四阶矩由二阶矩的平方乘绝对常数控制，故可用上述 $C_m$。每个近似多项式只含非负系数和非负端窗，每根端窗在 $A'$ 上逐点由主窗的固定倍数支配。展开后用角图荷矩非负即得末式。固定 $n$ 个窗的例外集合可一起去掉。

## 截取边缘

固定 $M,L\ge1$。若 $Y_j>M$，令 $\widetilde\nu_j=0$。否则只保留两端都满足下式的点对，得到 $\widetilde\nu_j$，
$$
                 \sum_l\nu_j(i,l)\le L v_{ji} H_i .
$$
记 $\widetilde Y_j=\|\widetilde\nu_j\|$。于是
$$
    0\le\widetilde Y_j\le M,\qquad
    \liminf_R\{\mathbb E[\mathbf1_{A'}\widetilde Y_j]
                         -(m-\eta)\Pr(A')\}
                  \ge -C_m M^{-1/4}-C c_*/L.                       \tag{4}
$$
事实上，在每张角图上对删点后的 $Q_j$ 和原来的 $P_j$ 用平方差非负，包括整个窗删掉时。相比 (3)，只需支付删掉的 $2 C(Q_j\overline{P_j})$ 的相应部分。若 $Y_j\le M$，损失至多 $2 c_* Y_j/L$。若 $Y_j>M$，损失在 $A'$ 上积分至多
$$
        2(\mathbb E Y_j)^{1/2}
           \Pr(Y_j>M)^{1/4}
             \big(\mathbb E[\mathbf1_{A'} C(|P_j|^4)]\big)^{1/4},
$$
由两次 Cauchy 即得。用 (3) 及 Markov 证明 (4)。这一步可以先选 $M$，再选窗数、半径、投影精度，最后取 $L$。

给任意固定 $k\le n$ 个不同下标的集合 $J$，
$$
      \limsup_R\mathbb E\prod_{j\in J}\widetilde Y_j
                       \le 2^k(1+o_{u\downarrow0}(1)).              \tag{5}
$$
右侧与 $M,L$ 无关，小量可依赖固定的中心组。取[坏点对表 (1)](bound.md#删除只涉及一两个点)的 $r=2k$，先删去乘积展开中含有任意坏点对的元组。若这一对来自同一窗，损失至多
$$
           M^{k-1}\sum_{(i,l)\in E}\mathbb E \nu_j(i,l).
$$
若来自不同窗 $j,h$，对每一窗先把另一端求和，损失至多
$$
        M^{k-2} L^2\sum_{(i,l)\in E}v_{ji}v_{hl}\mathbb E H_i H_l .
$$
在固定窗、固定 $M,L$ 下，由 (2)，这些量的上极限都随 (1) 中的坏对测度门槛趋零而趋零。

在全为好对的元组上，可去掉每个角图的截取指示作上界。对各窗的一对荷取实部，角图中每项的期望非负，且由余弦 Ginibre，这些期望之积至多为实部乘积的期望。再平均得到带场初图相同矩。判别好对的条件只依赖图、剂量及位置，可在平均以后保留。用[分离小窗主项 (4)](bound.md#小窗上的首项)，再送坏对门槛趋零，得到 (5)。

## 在多窗平均上取幂

若 (1) 失败，可取 $\delta_R\to0$ 和剂量子列使 $\Pr(A')\to P>0$。置 $T=n^{-1}\sum_j\widetilde Y_j$，对事件 $A'$ 用 Jensen 及 (4)，
$$
    P\left(m-\eta-\frac{C_m M^{-1/4}+C c_*/L}{P}\right)_+^k
             \le \liminf_R\mathbb E T^k .
$$
右边的 $n^k$ 项中，含重复下标的比例至多 $k(k-1)/(2n)$，对每项用 $M^k$。其余项用 (5)。先令 $L\to\infty$，再送 $u\downarrow0$，随后令 $n\to\infty$。其中 $k$ 与 $M$ 一直固定，$c_*$ 的依赖只在第一步出现。最后让 $M\to\infty$、$\eta\to0$，得 $P m^k\le2^k$。每个固定 $k$ 都成立，与 $m>2$ 矛盾。这就证明了 (1)。没有把不同窗在角图内或给定旧桥后视作相互独立。
