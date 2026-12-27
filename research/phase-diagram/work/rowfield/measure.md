# 加权两端的损失及场路总时

研究推导，待复核。取[稀疏余程](sparse.md#结论)的条件。使用 $V,m,U,\lambda,R,F,A$ 及有限盒 $\Lambda$。$E$ 表平均真实半径律，若只写角读数或路径积分，均先固定整表。以下数值指数给出一组可用的宽余量。$R$ 只是假设的截后横向行上盖，实际会逐次减小。

## 两类起点权

以 $a,b$ 为两枚指定普通标签，$\mu_{ab}$ 和 $\Pi_{ab}$ 如[真实配偶](label.md#两个弱端以外只收互不相交的横向核)。从 $a$ 开始读一条路，在按已读内容选取的到达步停止，未读该次停留和终止与否。未能停止的部分计零。设前缀权 $d\alpha$，活动端 $u$，余图 $p$，写 $K=K_p(u,b),H=H_p(u,b)$。$K\,d\alpha$ 是指定直配的停下部分，$H\,d\alpha$ 则是从 $a$ 读一条场臂、另一端 $b$ 也去场的停下部分。两者用同一前缀权，见[停时约定](../../../ising-to-o-n/work/xy-cft/pulse/damage.md#两种停时)。$Z,W$ 按[稀疏余程 (1)](sparse.md#结论)记。以下考察两种积分
$$
   d\nu=\frac1{VB} E\sum_{a,b}\phi_{ab}(K+H)d\alpha .
$$
$E$ 的意思是在所有相关读数上也同时取表均值。

* 普通两端时 $B=m^2$，$\phi\ge0$ 支于 $F\times F$，各行各列和至多一，$V^{-1}E\sum\phi_{ab}G_{ab}\le D_0 m^2$，$D_0\ge1$。允许 $\phi$ 依赖整表。
* 同根时 $B=U$，$\phi_{ab}=\mathbf1_{\{a=b\in A\}}$，要求停止前已到达距 $a$ 至少 $s$ 的点。也允许只读 $H$ 部分，此时不需要该出盒条件，$D_0=1$。

有
$$
          \int e^{c Z}d\nu\lesssim D_0,\qquad
          \int W d\nu\lesssim
                      \begin{cases}1&\text{普通两端},\\
                              1+\sqrt R&\text{同根}.
                       \end{cases}                                 \tag{1}
$$
[端点核 (3)](label.md#稀疏矩和剩余的三种读数)中的 $\psi\in\Psi_t$ 均可取 $D_0=C(s/t)^3$。验证这一点只需用
$$
 \begin{gathered}
   G_{ij}\lesssim m^2(1+D_{ij})\qquad(i,j\in F),\\
   \sum_{j\in F}D_{ij}^2\lesssim s^3,\qquad
   \sum_{j\in F}K_{ij}^2\lesssim m^4/\lambda.                       \tag{2}
 \end{gathered}
$$
这里 $D_{ij}$ 如[单点普通行 (2)](support.md#点集和少量例外位置组)，它与路径时间 $D$ 无关。第一条平方和用 $P_0>2$ 和正支撑数。第二条平方和的低值部分用 Ward $h\sum_j K_{ij}=m_i$。因此有平滑的核，用平滑一侧半径 $2t$ 的 $G_{ij}$ 平均 $\lesssim m^2(s/t)^3$；未平滑的 $J$ 直接用 $W_{ij}D_{ij}$ 的单点和及 $\lambda s^3\le1$。

## 同根触面

初始同根路径有
$$
             E\mu_{xx}\{\text{出 }Q_{s-1}(x)\}\lesssim U
                   \qquad (\mathrm{dist}(x,\Lambda^c)\ge h^{-2}).   \tag{3}
$$
先在真实有场的偶周期图，取距 $x$ 为 $s$ 的过点面和其对面。按[真实过点面 (1)](../enhancement/mirror.md#过点面的误差)，给定面上全部真自旋，记侧内条件均值为 $\rho$。其证明的实球形协方差允许额外保留原来的 $hX$。在 $x=y$ 时仍有
$$
            \rho|P_x|^2-2K^\circ_{xx}(\rho)\le|\rho(P_x^2)|.
$$
在标记路上禁止使用原场和面场，故左边平均等于 $E_h P_x^2$ 加两倍的触面直配质量。确实整图上 $2K_{xx}=\langle |P_x|^2\rangle-U_x$，未触面部分按条件配分消去后与标记开迹完全相同。这里 $E_h$ 表真实自旋均值。反射和条件独立给右端平均至多
$\sqrt{E_h P_x^2\bar P_{\vartheta x}^2}$。故每面在周期极限后的上界为 $C U$，用[真实两荷 (2)](../enhancement/spar.md#结论)。不需要固定表逐张反射。

从真周期图删成 $\Lambda$ 时，完全留在 $\Lambda$ 的同根指定步列，路径权只增，因[真实抽路](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)的余图配分比随背景增边不增。因此有限图触面质量至多原触面质量加删图后的同根总量增量及出 $\Lambda$ 的原质量。总量变化和过长步列都比 $h$ 的任意幂小，由[截断 (1)、(3)](../passage/local.md)；远处边只需比较 $U_x$。最后固定 $h$ 及 $\Lambda$ 取表聚点，有限图的路径事件概率连续，因同一步尾可截成有限步。六面并合得 (3)。

## 磁化与二点损失

把停下部分接回，径直读至整桥或两臂结束。$Z,W$ 只增。在前缀和余程中保留所有剩余平方半径。仿[磁化损失 (2)–(3)](../../../ising-to-o-n/work/xy-cft/conductance/duration.md#磁化损失的指数矩)，
$$
       c Z\le \int_{1/2}^1 h\sum_i(m_i(vh)-m_i^{p'}(vh))\,dv ,
$$
$p'$ 为末态，$i\in F$ 的低磁点用 $m_i(vh)\ge v m_i(h)$。乘该右侧的指数等于在该张表把路径改在 $h/2$ 上计费，忽略两臂的常数四。普通两端在小场的质量和至多 $G_{ab}$。同根的两臂部分至多 $U_a$；同根桥触面在减场后的增加至多
$K_{h/2}(a,a)-K_h(a,a)\le U_a/2$，因为每一条固定路径的密度均增加。用 (3) 即得 (1) 第一式。

以下对所有表都在原场 $h$。取任意第二个非负核 $\eta$，亦支在 $F\times F$、各行各列和至多一。写 $S_{ab}=X_aY_b+Y_aX_b$，$C_{ij}^{-}=X_i X_j+Y_i Y_j$，$C_{ij}^{+}=X_i X_j-Y_iY_j$。对任意这样的 $\eta$，
$$
      \Big\langle\Big(\sum\eta_{ij} S_{ij}\Big)^2\Big\rangle
                            \lesssim V m^4/\lambda .               \tag{4}
$$
事实上每项先读互配的两根 $Y$，余图的纵向二点至多 $G$。因此只要估计和式
$\sum\eta_{ab}\eta_{ij}K_{ai}G_{bj}$ 及端点换向。$G$ 中的 $C m^2$ 用 Ward；其余用 $m^2 D_{bj}$，两次 $\eta$ 在 $\ell^2$ 上的算子范数至多一，Hilbert–Schmidt 的 Cauchy 和 (2) 给 (4)。同号次乘给 $\sum\eta_{ij}C^+_{ij}$ 的方差至多左端。[两份之差 (2)](../../../ising-to-o-n/work/lee/energy.md#两份的差)允许非负纵场，把系数对称化并除以二后，同样控制 $\sum\eta_{ij}C^-_{ij}$ 的方差。普通 $\phi$ 也有这三个结论。同根 $\phi$ 直接用 (1) 的[暂界](label.md#两个弱端以外只收互不相交的横向核)，$\sum\phi_{ab} S_{ab}$ 的二阶矩及 $\sum\phi_{ab}Y_aY_b$ 的方差分别至多 $V R U^2/\lambda$ 和该数的四分之一。后一项因 $2Y_a^2=r_a^2-C^+_{aa}$，给定表后 $r_a^2$ 是常数。

对固定测试对 $i,j$ 应用[末态两点损失 (2)–(3)](../../../ising-to-o-n/work/xy-cft/pulse/damage.md#固定一对测试点)。在直配 $\mu_{ab}$ 上，$G_{ij}-G_{p'}(i,j)$ 的积分等于 $-\operatorname{Cov}(Y_aY_b,C^-_{ij})$ 加两项指定交叉直配。在 $\Pi_{ab}$ 上至多
$$
       C m^2\sum_{x\in\{a,b\},\,y\in\{i,j\}}K_{xy},
$$
同根时还至多 $C m[P_a(i)+P_a(j)]$。此处所有外端在 $F$，故原证明中放开的一枚或两枚磁端仍分别付 $C m$ 或 $C m^2$。对这些差用 $\phi_{ab}\eta_{ij}$ 求和。两项指定直配由 $C\langle S_{ab}S_{ij}\rangle$ 逐项上盖，故与协方差一起用 Cauchy 及 (4)。接场的上盖用两个 Ward 行和 $m_a/h,2U_a/h$。合计除以 $VB$ 后普通两端至多 $C m^2/\lambda$，同根至多 $C (1+\sqrt R)m^2/\lambda$。

在每个 $t$ 档取 $\eta$ 为 $i\in A$ 到距它 $[t,2t]$ 的 $F$ 点的均匀环带核，按原环带体积归一。若停时在 $i$ 处失去辅助条件，则因 $p'$ 更弱，至末态损失的 $\eta$ 行至少 $c g_t$。事实上初始有固定比例可用的好对，由[共同条件 (3)](support.md#点集和少量例外位置组)。因此对应的 $\lambda$ 倍坏点数只多付 $\lambda/g_t$，用 $g_s/g_t\lesssim t/s$ 可与 (1) 中的 $(s/t)^{1/2}$ 权求和，得到 (1) 次式。

## 按核心点时间取样的场路

记 $\mu_{hh}$ 为两端按 $h$ 求和的一条有序真实横向路。对任意预先固定的 $k\ge1$ 有
$$
     \frac1{V\lambda} E\int (D/T_*)^k\,d\mu_{hh}\lesssim_k R^k.
                                                                    \tag{5}
$$
特别地在 $k=2$ 时可改成 $C R^{2/3}$。因[两个时间切口](../../../ising-to-o-n/work/xy-cft/antibubble/remote.md#一条实色路)，先验上二阶至多 $C R$。确实 $i\ne j$ 时
$$
     \int T_iT_j\,d\mu_{hh}\le2L_{ij},\qquad
     \int T_i\,d\mu_{hh}=2U_i ,
$$
同点 $T_i^2\le T_i$。用 (1) 的行暂界和 $T_*\to\infty$ 即得先验估计。在本节只用此先验估计付一个开方的价格。

取实际场端 $z$，记 $J_z=T_{Q_{2s}(z)}/\Gamma_s$。有
$$
            \frac1{V\lambda} E\int J_z^k\,d\mu_{hh}\lesssim_k1.     \tag{6}
$$
反读路径，$z$ 固定时若 $z\in F$ 就是[局部时间 (4)](sparse.md#任意起点到一只局部盒)。不在 $F$ 中时按同一证明的盒选择，先舍掉 $A$ 限制，再**取表均值**。切口后的角词补满到真表全格，期望至多 $C_k a_r b_r^k$，对任意 $r\le s$、任意 $z$ 成立，由[真实分离词 (2)](../enhancement/spar.md#结论)。该处不需好位置，反而可去掉 $3/P_*$ 的损失。底层及小阶插值用 $E m_z\le m$。于是以 $h$ 对 $z$ 求和给 (6)。这还说明 $\mu_{hh}/(V\lambda)$ 的平均质量至多一。

用 $D/(2VU)$ 加权 $\mu_{hh}$ 并作整表平均，所得测度 $\pi$ 质量至多常数。沿所读的 $A$ 时间均匀取切口。按[场路接回 (2)](../../../ising-to-o-n/work/xy-cft/pulse/path.md#在一个标记切开)，等价于取
$$
      d\nu_*=\frac1{VU}E\sum_{x\in A} d\mu_{xh}(\alpha)\,m_x^p ,
$$
再给定前臂按 $\mathbb E_x^p$ 读后臂。这里 $\alpha$ 是整根前臂，$p$ 是读后余图，前后臂在 $x$ 的两次停留拼成原来的一次。若 $\pi$ 未归一，以下范数仍用测度本身。由先验二阶、(6)、Cauchy 和条件 Jensen，
$$
              \|J_s^+\|_{u,\nu_*}
                       \le\|J_z\|_{u,\pi}\lesssim_u R^{1/(2u)}
                           \qquad (u\ge1).                          \tag{7}
$$
(1) 的同根 $H$ 部分直接适用 $\nu_*$。等价地可先把 $p$ 的损失放大到完整两臂损失，再用 $\Pi_{xx}$ 的同根估计。由[余程 (2) 首行](sparse.md#结论)及 Hölder，若 $\epsilon$ 预先按固定 $u$ 取足够小，
$$
       \|\mathbb E_x^p D^+/T_*\|_{u,\nu_*}\lesssim_u R^{2/3},
                                                                    \tag{8}
$$
$D^+$ 只计后臂。确实单独的 $J_s^+$ 用 (7)，另一项外付 $R^{1/2+\epsilon}$，两个小幂中 $W$ 只需一次矩，$J_s^+$ 用 (7)，$1+Z$ 有全部固定阶。将 $\epsilon$ 再缩小可使总幂低于 $2/3$。

最后切口沿 $A$ 时间均匀，令 $D^-$ 为前臂在 $A$ 的时间。对 $u\ge1$，
$$
      \int (D/T_*)^u d\pi
         =u(u+1)\int (D^-/T_*)^{u-1}
                                \mathbb E_x^p (D^+/T_*)\,d\nu_* .
$$
用 Hölder、$D^-\le D$ 及 (8) 即得 $\|D/T_*\|_{u,\pi}\lesssim_u R^{2/3}$。由于 $U=\lambda T_*$，得 (5) 及二阶改进。所有除法都先在有限图上，质量为零时直接省去。
