# 大实场下任意移动窗的全部累积量

**研究推导，待复核。** 有限零场铁磁球面图，固定整数 $N\ge2$，单位球面先验。用[单窗比较](../decay/one.md)结合[二元实稳定行列式](../../plateau/pencil.md#二元实稳定多项式)，在探针窗和主磁窗可以完全分离时，比较强实场与零场的**整个有限维律**。允许探针在格距变化时移动、缩小甚至只剩单个点。零场探针本身可以有非高斯极限。

## 范围和结论

令 $X_i=\sqrt2 s_i^1$，$Y_i=\sqrt2(s_i^2,\ldots,s_i^N)$，$G$ 是单实色零场协方差。取非负窗 $f,u$，写
$$
 M=X_f,\qquad D(v)=G(v,v)^2-\langle X_v^4\rangle/3,\qquad
 \eta=D(f)^{1/4},\quad r=D(u)^{1/4},\quad \sigma=\sqrt{G(u,u)} .
$$
以 $e^{tM}$ 倾斜再归一，$t\in\mathbb R$，记期望和累积量为 $\langle\cdot\rangle_t,\kappa_t$。取任意实向量探针 $A_j=X_{v_j}+\sum_i c_{ji}\cdot Y_i$，逐点 $|v_{ji}|+|c_{ji}|\le u_i$，不限制 $u$ 和 $f$ 的相对大小。令 $\tau=|t|\eta\sigma$。有
$$
 \boxed{\begin{aligned}
  |\langle A_1\rangle_t-tG(f,v_1)|&\le C |t|^3\eta^3\sigma,\\
  |(\kappa_t-\kappa_0)(A_1,A_2)|&\le C\tau^2,\\
  |(\kappa_t-\kappa_0)(A_1,\ldots,A_m)|
      &\le m! C^m \tau (r+\tau)^{m-1}\qquad(m\ge3).
 \end{aligned}}                                                     \tag{1}
$$
这里 $C$ 可依赖固定的 $N$，各式适用于全部 $t$。例如对任一非负窗 $u$ 的纵向方差和横向二点，分别有与零场相差至多 $Ct^2\sqrt{D(f)}\,G(u,u)$ 的估计。这里得到的是窗的二次型比较，并未得到每个矩阵元都随场强不增。

特别在 $|t|\eta\to0$ 时，任取有限组移动探针，若各自的非负包络窗有有界单色方差，则
$$
   \big(A_j-tG(f,v_j)\big)_j\text{ 在倾斜律下}
           \quad\text{与}\quad (A_j)_j\text{ 在零场下}
                                                                     \tag{2}
$$
全部固定混合矩相差 $o(1)$，两律的有界 Lipschitz 距离趋零。只要零场有联合极限，带场平移后也有同一极限。这把[主磁窗支配下的大场估计](../response/ising.md#单层与实场)的一部分推广到不受主窗支配的测试，代价是场强范围缩小。下文还将对纯纵向测试给出由首个零点决定的另一范围。

## 用两对的正性估计交叉块

以 $S$ 表[两对变量的正性](../../summable/average.md#两对变量的正性)所用的四线性型，所有实色带 $\sqrt2$。于是
$$
    S(f,f;f,f)=\eta^4,\qquad S(u,u;u,u)=r^4,\qquad
    B=S(f,f;u,u)\le51\eta^2\sigma^2 .
$$
末式用[单窗比较 (1)](../decay/one.md#只用一窗的四阶亏损控制另一窗)。若 $0\le v,w\le u$，则
$$
 \begin{aligned}
  0\le S(f,f;v,w)&\le B,\\
  |S(f,v;f,w)|^2
      &\le S(f,f;f,w)S(v,v;f,w)
       \le \eta^2\sqrt B\ r^2\sqrt B .
 \end{aligned}
$$
确实固定非负的一对，另一对有 Cauchy 不等式。对第二个因子按最后一对 Cauchy 得
$$
  S(v,v;f,w)\le\sqrt{S(v,v;f,f)S(v,v;w,w)}\le\sqrt B\,r^2 ,
$$
其中两次放大都在另一对是相同窗时使用。又 $S(f,f;f,w)\le\eta^2\sqrt B$。分正负部及使用 $r\le\sigma$，可知任意两枚由 $u$ 支配的实轴或横向向量探针与两枚 $M$ 的四阶累积量都受 $C\eta^2\sigma^2$ 控制。这里不同横向分量的交叉项为零，对各轴上界相加时可允许常数依赖固定的 $N$。同理四根均由 $u$ 支配时受 $C r^4$ 控制。

## 二元实稳定行列式

先限于
$$
       W=X_v+\mathrm i\sum_i c_i\cdot Y_i,\qquad
                       0\le |c_i|\le v_i\le u_i .
$$
由[实向量锥管及多项式逼近](../../../continuity/cone-source.md#实铁磁图)，
$\langle\exp(-\mathrm i xM-\mathrm i yW)\rangle$ 是二元实稳定多项式在紧集上一致的极限。确实 $\Im x,\Im y>0$ 时纵向实部为 $f_i\Im x+v_i\Im y$，横向虚部范数至多 $v_i\Im y$。可先给 $f$ 加处处正的小背景再趋零。按[二元行列式表示](../../plateau/pencil.md#二元实稳定多项式)，每个逼近为常数乘
$$
      \det(C+xA+yB_0),\qquad C=C^\mathsf T,\qquad A,B_0\succeq0 ,
$$
原点非零，略去开头有限个逼近。记
$$
   P=A^{1/2}C^{-1}A^{1/2},\quad
   Q=B_0^{1/2}C^{-1}B_0^{1/2},\quad U=A^{1/2} C^{-1}B_0^{1/2}.
$$
下文 $\|\cdot\|_k$ 为 Schatten 范数，$o(1)$ 仅指固定图、固定窗与场强后送逼近阶数。由二阶及四阶导数，
$$
 \begin{gathered}
    \|P\|_4\lesssim\eta+o(1),\qquad
    \|Q\|_4\lesssim r+o(1),\qquad \|Q\|_2\le \sigma+o(1),\\
    2\|U\|_4^4+4\operatorname{tr}(P U Q U^\mathsf T)
                       =-\kappa_0(M,M,W,W)+o(1).
 \end{gathered}
$$
末式直接取对数行列式的 $x^2y^2$ 项。由 Schatten Hölder，迹项绝对值至多 $\|P\|_4\|Q\|_4\|U\|_4^2$。用上节的交叉界并解二次不等式，得到
$$
                      \|U\|_4^2\lesssim\eta\sigma+o(1).               \tag{3}
$$
控制的是连接 $M$ 与 $W$ 的矩阵块。在 $u/f$ 任意大时不需将 $A$ 的逆放在 $B_0$ 旁边。

## 保留零场的高阶项

设 $R_t=(I+\mathrm i t P)^{-1}$，则 $\|R_t\|_{\rm op}\le1$ 且
$$
      Q_t=B_0^{1/2}(C+\mathrm i t A)^{-1} B_0^{1/2}
                =Q-\mathrm i t U^\mathsf T R_t U.
$$
因此 $\|Q_t-Q\|_2\lesssim\tau+o(1)$。对数行列式在 $x=\mathrm i t,y=0$ 的第 $m$ 阶 $y$ 导数为 $(-1)^{m-1}(m-1)!\operatorname{tr}Q_t^m$。$m\ge3$ 时对 $\operatorname{tr}(Q_t^m-Q^m)$ 作望远镜求和，差因子取二范数，其余因子各取 $2(m-1)$ 范数，均由四范数上控。这给 (1) 的最后一行在重复 $W$ 下的版本。过逼近极限时分母为正的实场配分。

二阶差只须取实部，因为 $W$ 的带场二阶累积量为实。写
$\Re(Q_t-Q)=-t^2U^\mathsf T P(I+t^2 P^2)^{-1}U$，则
$$
 \big|\Re\operatorname{tr}(Q_t^2-Q^2)\big|
       \le \|Q_t-Q\|_2^2+
                    2t^2\|U\|_4^2 \|P\|_4\|Q\|_4 .
$$
一阶读数取 $\Re(\mathrm i\operatorname{tr}Q_t)$，其中 $t\operatorname{tr}U^\mathsf T U$ 趋于 $tG(f,v)$。误差至多
$$
          |t|^3\|U\|_4^2\|P\|_4^2 .
$$
这证明重复 $W$ 下的前两行。每枚 $A_j$ 可拆成四枚上述 $W$ 的有界系数线性组合，纵向取正负部，横向用 $v_i=|c_{ji}|$ 的两种相反横向方向之差。再对非负子和用极化，任意至多 $m$ 项之和除以 $m$ 后仍在同一锥中。极化代价至多 $2^m m^m/m!$，可吸收到 $C^m$，得到 (1)。

为得 (2)，把有限个包络相加用作 $u$，$\sigma$ 仍有界。零场下每个分量的全部固定矩有界，且有一致指数矩，先用符号展开放大成非负单轴窗、再用实源 Lee–Yang 乘积即得。有限个分量合用 Hölder。因此零场的任一弱极限由矩确定。(1) 和矩累积量分割式给平移后混合矩的比较及全部固定矩的一致有界性。在共同收敛子列上两份极限必相同，得到 (2)。

## 纯纵向可用首个零点

令 $\ell$ 为 $x\mapsto\langle e^{-\mathrm i x M}\rangle$ 的最小模零点的模倒数，无零点时置零。则 $\ell\lesssim \eta$。若探针全是纵向，在 (1) 的二阶及更高阶中可改取
$$
                         \tau=|t|\ell\sigma.                         \tag{4}
$$
一阶误差可改为 $C |t|^3\ell\eta^2\sigma$。因此用真实均值中心化时，纯纵向的 (2) 只需 $|t|\ell\to0$。

取 $W=X_v$，$0\le v\le u$。上述逼近有 $\|P\|_{\rm op}\to\ell$，由原点附近无零及 Hurwitz 直接得到。令 $Q_t=E-\mathrm i F$，其中 $E,F$ 实对称。对每个固定 $t$，
$$
 \begin{aligned}
   \|E\|_2&\le \sigma+t^2\|P\|_{\rm op}\|U\|_4^2+o(1),\\
   \|F\|_2&\ge\frac{|t|}{1+t^2\|P\|_{\rm op}^2}\|U\|_4^2 .
 \end{aligned}
$$
第二行由 $F=tU^\mathsf T(I+t^2P^2)^{-1}U$ 的矩阵序。关键是
$\|E\|_2^2-\|F\|_2^2=\Re\operatorname{tr}Q_t^2\to\operatorname{Var}_t(X_v)\ge0$。故对 $\ell>0$ 取 $t=1/(4\ell)$ 可吸收，得
$$
                       \|U\|_4^2\lesssim\ell\sigma+o(1).
$$
$\ell=0$ 时先固定任意 $t>0$ 过逼近再送 $t\to\infty$。将新界用于以上推导的任意 $t$，二阶的交叉项改用
$\|U\|_4^2\|P\|_{\rm op}\|Q\|_2$，即得 (4)。此处实纵向的方差非负不可直接用于复探针。

## 横向与覆盖窗的首个零点界

还有以下加强。记 $b=\ell\sigma+\eta r$，则
$$
   \boxed{\quad B=S(f,f;u,u)\lesssim b^2,\qquad
          \text{式 (1) 的二阶及更高阶可取 }\tau=|t| b .\quad}       \tag{5}
$$
确实令 (4) 的纵向方差比较除以 $t^2$ 再送 $t\to0$，得到
$$
   |B+2S(f,u;f,u)|
      =|\kappa_0(M,M,X_u,X_u)|\lesssim \ell^2\sigma^2 .
$$
上文已证 $|S(f,u;f,u)|\le\eta r\sqrt B$，吸收得第一式。再回到复探针，$\kappa_0(M,M,W,W)$ 的绝对值现在至多为 $C b^2$。二次不等式给 (3) 右端可改为 $C b+o(1)$，全部高阶证明照用。二阶的迹交叉项有 $\|P\|_4\|Q\|_4\lesssim\eta r+o(1)$，故同样适用。这个版本也能从二元行列式直接开始证明，实纵向块只用带场方差的非负性，之后用两对变量的正性恢复 (5)。

在[两尺度比较](../decay/one.md#窗的加法和两尺度比较)的临界设定下，固定两枚非负非零光滑紧支体窗 $f,g$，也可用盒窗。把各自采样除以单实色标准差，记 $\ell_R(f)$ 为归一后的首个零点的模倒数，$d_R(f)$ 为归一后的单实色亏损。有
$$
 \boxed{\qquad d_R(g)\lesssim_{f,g}\ell_R(f)^2
                        \lesssim_{f,g}\sqrt{d_R(f)} .\qquad}         \tag{6}
$$
确实在该文覆盖中取同一半径。归一化 $g$ 被有界个归一化 $f$ 的平移 $f_j$ 之和 $h$ 乘固定常数支配。$G(h,h)$ 有界，又 $d_R(f)\le 2\ell_R(f)^2$，因为零场行列式给 $\operatorname{tr}P^2\to1$，$2\operatorname{tr}P^4\to d_R(f)$。固定实支撑后送热力学极限时，单变量整函数局部一致收敛，故 $\ell$ 也可传递。对 $S(h,h;\cdot,\cdot)$ 用三角不等式和 (5)，得
$$
    D(h)\le\left(\sum_j\sqrt{S(h,h;f_j,f_j)}\right)^2
       \lesssim_{f,g}\ell_R(f)^2+\sqrt{d_R(f)D(h)} .
$$
吸收并用 $D$ 的单调性，便得 (6)。因此在这些固定体窗间，(5) 有 $b\lesssim_{f,g}\ell_R(f)$，扣除真实均值后，所有分量的 (2) 都只需 $|t|\ell_R(f)\to0$。若 $f,g$ 的归一化窗已经彼此支配，可直接用[有号大场估计](../response/ising.md#单层与实场)。这里允许两者的支撑完全分离。

## 与临界问题的联系

取[周期磁化率端点与归一化](../decay/README.md#模型和量词)，先对固定半径送周期热力学极限，所用有限支撑磁场的所有固定阶矩和配分均可传递。$f$ 为固定非负非零光滑紧支体窗按单色标准差归一。若沿一列四点 Wick，则 $D(f)\to0$。对任何 $t=o(D(f)^{-1/4})$，结论 (2) 允许同时观察标准差归一的其它非负体窗、任意随尺度移动的单点自旋，以及任意由固定个这类读数形成的多项式。标准差归一的窗可有不同中心和不同半径。这里的比较保留了这些读数在零场中的原有依赖。

这给出检验 W 的一个途径。若在此场强范围内发现任一有界方差包络的探针在扣除线性预测后发生非消失的固定阶矩变化，则该列不可能四点 Wick。尚未证明存在这样的探针。特别是[两个横轴平方的方差](../../longitudinal/variance.md#一个有限图判据)涉及发散个数的格点二次项，归一化后逐项相加的损失尚未消去。
