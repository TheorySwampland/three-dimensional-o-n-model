# 比扩张端部更宽的两相流

**研究定理，推导待复核。** 原 GG 取固定物理参数的正恒源平台 $h>0$，不用小量幂律。考查[两排有限个端团](reed.md#两排有限个端团)的几何、[横向放大流](passage.md#结论)的读数和实际带荷积分。以下先给 GG 的充要条件，再与实际升温 XY 比较。

## 端部费用与尺度

置 $F(s)=A(se_1)-hs$。取任意固定 $c>0$，
$$
          q_c(r)=\frac{F(c/r^2)}{c/r^2},\qquad
          U_c(R)=\int_1^R\sqrt{q_c(r)}\,dr,\qquad R\ge1 .
$$
轴向 $D\to\infty$，横向 $W=o(D)$，$\lambda=W^2/D\to\infty$。则下列两式等价，
$$
       U_c(W)=o(\lambda)
                \quad\Longleftrightarrow\quad
                    M(D)-hD=o(\lambda),                            \tag{1}
$$
右侧 $M$ 为[单位反荷对的距离费用](edge.md#结论)。两式又等价于改用任一对[共同直径和面增长界的实际端团](pairing.md#固定费用的端部)的最小费用读同一右端。这里先只用同轴、两端总量为 $1,-1$ 的阵列。

确实由[谱边两面界 (5)](edge.md#下界)，右侧等价于某 $r_D\ge1$ 使
$$
                         U_c(r_D)+D q_c(r_D)=o(\lambda).
$$
若有该式，则 $U_c(W)\le U_c(r_D)+W\sqrt{q_c(r_D)}=o(\lambda)$。反向直接用 $q_c(W)\le U_c(W)^2/(W-1)^2$。端团的情形由所引端团两面界。由此 (1) 对任一 $c$ 等价，且对固定 $b>0$，
$$
          U_c(bW)=o(\lambda),\qquad
                          D q_c(bW)=o(\lambda).                    \tag{2}
$$
这里用 $q_c$ 非增。

## 真磁通的动能率

固定端团数，使用[横向读数 (1)–(2)](passage.md#结论)的几何和符号 $\alpha,\beta,l,m$，将 $\mu$ 换成 $h$。采用下述任一种 GG 实现。

* 每团用[真实单位磁通点阵](../current/transport.md#结论)，位置及面增长按[两端实验](pairing.md#两端实验)。即第一重物理坐标 $x$ 中各端团保持共同的有界直径，总变差面增长常数共同有界。端团中心为 $(0,W a_i)$ 与 $(lD,W b_j)$。
* 每团一枚[真实大荷点单极](../determinant/absolute.md#结论)，荷量除以 $L^2$ 后趋于相应带号系数，第一重位置趋于上述各中心，逐表精确中性。保留真实逐点乘子。

每层先取相应无偏正方偶周期热力学聚点，先固定 $D,W$ 送 $N,L\to\infty$，相对速度任意。点情形也可固定 $L$ 先取连续单侧再送 $L$。最后放大 $D,W$。

若 (1) 成立，则乘 $\exp(h l m D L^3)$ 后，在速度 $L^3\lambda$ 得到[相同的完整好率与实窗公式](passage.md#结论)，只将 $\mu$ 替为 $h$。即未归一费用为
$$
  \boxed{\quad
     \frac h2\int |du/d\rho|^2\,d\rho ,
        \qquad
     \partial_t\rho+\operatorname{div}_y u
                =\delta_0(dt)\alpha-\delta_l(dt)\beta .
  \quad}                                                           \tag{3}
$$
要求 $\rho\ge0$，$u\ll\rho$，两者均是有限测度。实倾斜再归一的好率为费用减去读数再减最小值。特别左、右阵列的平方距离配对无需唯一。反向若只在同轴的单位一对上成立未归一公式的零窗一项，已推出 (1)，因为该对的最小动能为零，逐点常数除以 $\lambda$ 后消失。

## 变分下界

在第一重坐标的费用上先作[与 XY 相同的横向换元](passage.md#传至横向尺度)。对阵列原费用是 $\int A(v)$，减去 $h l mD$ 再除以 $\lambda$，下界逐字适用，且动能吸收保留任意固定实倾斜。对真点用[单点有限部分](../match/part.md#单点减除)，每个点的固定乘子只增加有界常数。端点在第一重坐标的共同最小间距趋于无穷。故每个单位球内按[端内超额 (3)](smooth.md#端内的改进估计)再用 $h\int|v|$，共同加法常数与 $D,W$ 无关。其余只需 $A(v)\ge h|v|$。因此也有同样的动能下界、紧性和实窗吸收。

## 任意动能的恢复

取 (3) 的有限动能流。先按[时间与空间平滑](dynamic.md#从任意有限作用量回到真实点端)，在 $t<0$ 和 $t>l$ 延为静止的 $\alpha,\beta$，作半径 $\sigma$ 的空间卷积和支在 $(-\sigma,\sigma)$ 的时间卷积，再把 $[-2\sigma,l+2\sigma]$ 仿射压缩到 $[\sigma,l-\sigma]$，$\sigma$ 固定充分小。得到中段光滑有界且可积的 $(\rho,u)$，其动能至多原值乘 $1+O_l(\sigma)$，两个边界截面各为端点表卷以同一平面概率核 $\sigma^{-2}\phi(y/\sigma)$，$\phi$ 光滑紧支。质量和横向流以第一重坐标还原，记 $m_D=(\rho^2+(W/D)^2|u|^2)^{1/2}$。由动能不等式，
$$
 \begin{aligned}
     \frac1\lambda\int_{\rm 中段}h(|v|-v_1)\,dx
                   &\le \frac h2\int |u|^2/\rho,\\
     \frac1\lambda\int_{\rm 中段}F(|v|)\,dx
                   &\le \frac{D}{\lambda}q_{C_\sigma}(W)
                                      \int m_D=o(1).
 \end{aligned}
$$
第二式用 $m_D\le C_\sigma$ 和 (2)。

在左侧每个端各自的 $x_1=t_0$ 到 $\sigma D$，用[膨胀截面](edge.md#上界)。对于端量 $b>0$，以横向中心为原点，置
$$
       v_1=b r^{-2}\phi(x_\perp/r),\qquad
        v_\perp=v_1\, x_\perp\,r'/r .
$$
其中 $r=r(x_1)$，导数对 $x_1$。选固定 $c>2b\|\phi\|_\infty$，$r_0$ 固定充分大使 $q_c(r_0)\le1$。从 $r(t_0)=r_0$ 起，令
$$
                r'=\max\{\sqrt{q_c(r)},2 W/D\}
$$
直到 $r=\sigma W$ 即停，必在 $\sigma D$ 前到达。$\phi$ 可取支在单位圆盘内，所以 $|v|\le c/r^2$。如端团固定费用试场，单位轴长的 $\int [A(v)-h v_1]\,dx_\perp$ 不超过 $C[r'^2+q_c(r)]$。扩张段费用至多
$$
        C\int_{r_0}^{\sigma W}
                    [\sqrt{q_c(r)}+2W/D]\,dr
                    \le o(\lambda)+C'\sigma\lambda .
$$
停止段至多 $C D q_c(\sigma W)=o(\lambda)$。$t_0$ 固定足够大，采用[两种封口](pairing.md#固定费用的端部)或[真实点端](edge.md#上界)，各付 $O(1)$ 即可接回端点。右侧镜像。

同端不同中心相距 $\gtrsim W$，固定 $\sigma$ 足够小时各端管始终互离。各自按 $D,W$ 换元后的流，纵向和横向总变差至多 $C\sigma+o(1)$，因为纵向时间长度至多 $\sigma D$，扩张段的横向流积分至多常数乘半径增量。故取 $\sigma\to0$ 的对角列，回到欲恢复的分布。合并得 (3) 的上界。固定 $D$ 的真实大偏差和实偏置再由[同一紧性与恢复过程](dynamic.md#真实磁通)传到第二重放大。

## 所有共同倍率的判据

以一份固定长度校准使 $h=\mu>0$，另一侧采用[只要求 $M=\mu$ 的真实 XY](passage.md#结论)。则对**全部**
$$
             \sqrt D\log D\ll W\ll D
$$
在本页两端实验上有同一完整未归一费用 (3) 和实窗公式，当且仅当
$$
          \boxed{\qquad U_c(R)=O(\log^2(2+R)).\qquad}             \tag{4}
$$
这里 $\ll$ 表比值趋零。充分性由 (1)。若 (4) 不成立，选 $W\to\infty$ 使 $U_c(W)/\log^2 W\to\infty$，取 $D=W^2/U_c(W)$。因 $q_c\to0$，$U_c(W)=o(W)$，所以 $W/D\to0$。又 $\log D\le2\log W$，故 $W$ 落在所列范围，但 $\lambda=U_c(W)$ 违反 (1)。只看真实端点同轴一对的总质量已足够产生差别。

若 XY 另有 $I_{\rm mag}=I$，可直接对 $F(s)=I(s)-\mu s$ 用[二次上界](onset.md#全温段)和本页的证明。上界只用 $I\ge\mu|\cdot|$，恢复时在有界密度上用 (2)，短接处可用同一[面积增长封口](pairing.md#固定费用的端部)。此时 $U_c(R)=O(\log(2+R))$，所以所列范围可改成 $\sqrt{D\log D}\ll W\ll D$，GG 对全部这些倍率的充要条件也改成 $U_c(R)=O(\log(2+R))$。两条判据比较的都是扣去线性距离费用后仍保留总质量的实验，不单是归一后的概率。
