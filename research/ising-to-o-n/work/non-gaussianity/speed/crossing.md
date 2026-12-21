# 普通链首次穿越的低尾及其所需的混合振幅

**研究稿，待复核。** 取[浅层估计](layer.md)的三维临界 XY 自由态和记号。沿二进半径 $R=2^i\to\infty$ 假定
$$
 A=2+\max_{0\le j\le i}2^{-3j/2}X_{2^j}=R^{o(1)},
                  \qquad A\le C A_i.                               \tag{1}
$$
令
$$
 m_R=R^3\sqrt{K(Re_1)},\quad
 \ell=i-\lceil C_*\log_2 A\rceil,\quad
 W_R=D_R q_\ell^*,\quad D_R=X_R^2/R^3,\quad a_R=X_R/R^3 .
$$
$C_*$ 固定如[局部折叠 (1)](local.md)，必要时增大，故由[浅层下界 (1)](layer.md)有 $W_R\gtrsim1$。由[平滑荷比 (1)](../../large-charge/chargeratio.md)，
$$
       m_R\le R^{3/2} V_i,\qquad
       a_R R^{3/2}V_i=A_i V_i\lesssim W_R\lesssim A^2 .
                                                                    \tag{2}
$$
取任意端点 $a,b$，$cR\le|a-b|\le CR$，$c,C$ 为正常数。$\mathbb P_{ab}$ 表有限自由盒的普通桥概率。固定位置先取自由盒穷竭，下文各结论对满足条件的端点一致。[普通纪录的固定倍率比较](../../large-charge/conedrop.md#纪录处的轴差分)给出 $G(a-b)\asymp a_R$。

## 结论

令 $N_0$ 为从起点到首次碰到 $a+\partial Q_{\lfloor cR/4\rfloor}$ 以前访问的不同点数。另取平行于坐标面的层带 $S$，宽度及两端到它的距离均在 $[c'R,C'R]$，两端分居两侧。$N_S$ 计从起点到首次碰到层带远边以前在 $S$ 中访问的不同点，横向无限制。对任意固定的充分小 $t>0$，
$$
 \boxed{\begin{aligned}
   \limsup_{\rm box}\mathbb P_{ab}\{N_0\le t/(a_R W_R)\}
                       &\le C_1 t+o_R(1),\\
   \limsup_{\rm box}\mathbb P_{ab}\{N_S\le t/(a_R W_R^3)\}
                       &\le C_M t+C_2/M+o_{R;M}(1)
                         \qquad(M\ \text{固定且充分大}).
 \end{aligned}}                                                      \tag{3}
$$
第二式也可只数 $S\cap(a+Q_{\lfloor MR\rfloor})$ 中的点。若再有
$$
                         \sup_R W_R<\infty,                          \tag{4}
$$
则
$$
 \boxed{\qquad
 \lim_{\eta\downarrow0}\limsup_R\limsup_{\rm box}
              \mathbb P_{ab}\{N_S\le\eta\,m_R\}=0 .
 \qquad}                                                            \tag{5}
$$
由 (2)、(3) 先固定 $M$，再令 $\eta\downarrow0$，最后 $M\to\infty$ 即可。这里计到首次通过，不依靠远边以后的回返。即使没有 (4)，(3) 在 (1) 下也给出 $N_S\ge R^{3/2-\epsilon}$ 以概率趋于一，对每个固定 $\epsilon>0$ 成立。由[有限桥 (3)](../../large-charge/finitebridge.md)和下文的六面截断，还有 $N_S\le R^{3/2+\epsilon}$ 以概率趋于一。

(1)、(4) 是额外条件。$m_R$ 在 (1) 下是 $\sqrt{K(Re_1)}X_R/g(R)$ 的量级。[零融合](../../xy-threshold/zero.md)使这个量级严格小于 $X_R$。本页没有从 Wick 反设推出 (4)。

## 两种停止

起点盒的版本在 $a+Q_s$ 六面各取两份独立[折叠](../../sector/fold.md)，$s$ 从 $[cR/10,cR/5]$ 中均匀选整数。先舍弃满足
$$
             |s-|b_k-a_k||< c R/200,\quad k=1,2,3
$$
中任一条件的 $s$，余下仍有 $\gtrsim R$ 个值。这样六个面到两端的距离均至少固定正倍数的 $R$。沿链每次到达按固定顺序试验，重访用新随机数。至迟首次到面即失败，首停必在 $N_0$ 计数范围内。

层带版本在 $S$ 中间三分之一均匀选一张格面，取两份独立折叠，只在 $S$ 内试验，外部把生存参数恢复成一。首次到这张面时必已失败，首停点属于 $N_S$ 计数范围。给定 $M$，可先限制路径留在 $a+Q_{\lfloor MR\rfloor}$。由[六面预测](../mirror/window.md#穿过窗口与绕开窗口)，盒上极限的损失至多 $C/M$。具体地，对每个面用[同号预测 (1)](../../continuity/predict-ward.md)，两个条件期望的二阶矩在自由极限皆至多 $C g(\lfloor MR\rfloor)$，再用 Cauchy–Schwarz、[滑动红外](../../infrared/scale.md)和 $G(a-b)\asymp a_R$。这也给出了上文对总访问次数使用有限桥四次矩时所需的截断，在固定横向倍率的盒内四次矩至多 $C_M(R^{3/2}V_i)^4$。

## 深度求和

在两个版本中分别写 $p=1,3$，令 $\kappa=(C_3 t/W_R^p)^2$，$C_3$ 取充分大的固定数。限制 $t$ 使 $\kappa$ 充分小。写 $e$ 为致停面深度。先证
$$
 \limsup_{\rm box}\Pr\{e<\kappa R,\ \text{首停在截断区域}\}
             \le C_M W_R^p \sqrt\kappa+o_{R;M}(1).
                                                                    \tag{6}
$$
起点盒无需截断，常数不依赖 $M$。可先固定所选的面。首停在 $y$ 时，致停的一份必在 $y$ 触面，同面另一份至少在首次到 $y$ 以前一直生存。前一事件在 $e>0$ 时概率至多 $2g(2e)$，见[触面概率](../../sector/residue/fold-moment.md)，且与后一份及普通链独立。

对起点盒，在 $d\le e<2d$、$d\ge R/A^8$ 的二进组用[浅层 (3)](layer.md#只付到小盒以前的折叠生存)的第二种位置，首停概率至多
$$
 C\frac{R^2 d\,g(d)}{G(a-b)}\,\frac dR a_R^2 q_\ell^*
                 \lesssim W_R\sqrt{d/R}.
$$
更小深度及面上用同文的入边估计，去掉 $q_\ell^*$ 后几何和为 $O(A^{-2})$，得 (6)。

对层带版本，先计 $d\le e<2d,\ d\ge R/A^{32}$。把该组限制在截断区域，用[两端环境 (3)](factor.md)的小盒 $E$ 覆盖，总格点数 $O_M(R^2d)$。取 $P=Q=1$，只把同面另一份在 $S$ 内的生存参数作为 $W$，该文可取 $L=1000,N=1000$。在小盒及其延伸邻域，深度至少 $d/2$，满足该文 (2)。其中 $U_b\lesssim a_R$。对 $U_a$，从 $x\in E$ 向 $a$ 使用[局部折叠 (1)](local.md)，局部半径取 $R$ 的一个固定小倍数，使 $x$ 的二倍局部盒仍在 $S$ 内，余下位置可按 Ginibre 把参数改为一。于是
$$
       U_a\lesssim a_R W_R^2 \max\{d/R,A^{-32}\}.
$$
对这组应用 (3) 的一访估计、乘致停面的触面概率、除以 $G(a-b)$，得到
$$
       C_M W_R^3 (d/R)^{-1/2}\max\{d/R,A^{-32}\}
                  +C_M A^{-998}(d/R)^{-1/2}.
                                                                    \tag{7}
$$
在 $d\ge R/A^{32}$ 使用 (7)，相应各组之和至多 $C_M W_R^3\sqrt\kappa+o(1)$。

对 $d<R/A^{32}$ 及面上，改用[外端停止 (4)](../../large-charge/outerstop.md#一块平面附近的局部吸收)及[入边切开](../../large-charge/stopcluster.md)。在原图把首次到 $y$ 的入步切下，前段核保留端点生存因子，局部半径仍取 $R$ 的固定小倍数，后段只付 $C a_R$。因此这一组的概率上界为
$$
       C_M A^6 (d/R)^{1/4},
$$
面上并入 $d=1$。几何和为 $O_M(A^{-2})$，得 (6)。

## 随机选面和低尾

固定整条路径。若点 $y$ 导致深度至少 $\kappa R$ 的首停，则某份折叠在该点的参数小于一。每个给定深度、给定朝向至多对应一个面位置。选面并对折叠平均后，这个点的代价至多
$$
       \frac C R \sum_{j\ge\kappa R}^{C'R}g(2j)
                            \le C_4 a_R/\sqrt\kappa .
$$
两个版本中 $C'$ 取到覆盖所有被计数的点到面可能的深度。即使重访也只付一次。$\kappa R\to\infty$ 由 (1)、(2) 保证。记 $E$ 为 (3) 相应的低尾事件，先限制路径完全留在截断盒内，起点版无需此限制。则候选点数至多 $t/(a_R W_R^p)$，深层首停的条件概率至多 $C_4 t/(W_R^p\sqrt\kappa)$。取 $C_3\ge2 C_4$，在上述路径上浅层首停概率至少一半。代入 (6)，再加截断损失，即得 (3)。

## 标记时间

[带噪开路](../../continuity/noisy-path.md#一条带削弱参数的路)在 $N=2$ 时取 $s=u^2$，未归一总质量相差 $1/2$，归一后与普通桥的步列和参数同律。由该文[最后一次参数的条件界](../../continuity/noisy-path.md#每个走过的点)，给定步列，在 $n$ 个不同点上有
$$
 \mathbb E\left[\exp\!\left(-\tfrac12\sum_x(1-p_x^2)\right)
                            \,\middle|\,\gamma\right]\le e^{-c_5 n},
$$
左侧只在这 $n$ 点求和。故 (3) 的相应低尾也适用于全程层带内 $\sum_{x\in S}(1-p_x^2)$，把阈值乘固定小常数并用指数 Markov 即可。给定整条步列后，各点首次穿越以前的末次参数未必是全程末次，这里先取全程版本。[连通集的重数估计](clock.md#首次穿越以前的标记时间)再给出首次穿越以前的标记时间版本。

于是当 (1) 成立时，给层带全体格点的每个实分量精度 $\lambda a_R W_R^3$，先取盒极限、再取 $R\to\infty$ 的上极限、最后 $\lambda\to\infty$，[带噪开路 (2)](../../continuity/noisy-path.md)右侧的生存系数趋零。只观测有限横向部分时，最后再令横向倍率 $M\to\infty$。该估计也适用于[磁窗的混合桥](../mirror/passage.md)及每条桥上方差归一后的真实响应上界。这把按最短路使用 $1/R$ 的精度改成 $a_R W_R^3=R^{-3/2+o(1)}$，仍与固定倍率 $1/X_R$ 差 $D_R W_R^3$ 倍。没有得到这两个精度之间的真实响应比较。
