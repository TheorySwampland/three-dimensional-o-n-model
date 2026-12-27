# 只扣磁层的真实传递在两种一阶下的余项

**研究推导，待复核。** 采用[移动参照的原格真壁](../analytic/mobile.md#场模板及移动投影)，允许聚点 $Q$ 有任意多种非磁荷。保留 $\mu,S_j,r_j,T_j,m_j,f_j,g_j,C_j,P_j,A_j,R_j$ 的记号。$\mu$ 是全格角律，$r_j=\epsilon_0 S_j$ 为观察壁，$t_j=\log r_j$，$\ell=\log b$。输入为本壁函数或其内测，$\Gamma$ 不变且全格均值零。记 $n_j$ 为本壁上[真一阶](small.md)，$R_j=b^3 T_j(1-P_j)$，$P_j$ 只扣去对称非真空**磁层**至三。本文的 $M_j=m_I(t_j)$ 是访问深度。

## 结果及窗口

给 $0<\epsilon<1/4$，固定任意 $C_*>1$。取 $z\downarrow0$，$L_z=\log(e/z)$。以下对 $0\le l\le C_* L_z$ 给出估计，需要 $q$ 侧在前后固定倍 $C_{**}L_z$ 的窗口上趋于 $Q$，各处 $M_j/L_z\to\infty$，且
$$
                \|(1-\Pi)\mathbf Z_{t_j}\|_{\eta_a}\le z .
                                                                    \tag{1}
$$
可令 $C_{**}=C_*+C_0$，$C_0$ 仅依赖三以下的谱隙和已选步长。固定偏移处的 (1) 可多付常数，按[真实重标](reserve.md#用一枚附加磁词读出梯度)即有。所用偏移表须足够大以应用[准确行](row.md)和[非磁列](small.md)，带宽取决于 $\epsilon$，不随 $C_*$ 增高。下列结论也可在所需全部固定倍的窗口中直接使用同一份表。

对起始本壁函数 $X$，令 $Y_l=R_{i+l:i}X$，步间按真实预测识别。存在固定 $\theta<1$ 与常数 $C$ 使
$$
 \boxed{\begin{aligned}
        m_{i+l}(Y_l)&\le C\theta^l m_i(X)
                                   +C z^{1-\epsilon}\|X\|_\infty,\\
        n_{i+l}(Y_l)&\le C\theta^l m_i(X)
                                   +C z^{2-\epsilon}\|X\|_\infty .
 \end{aligned}}                                                      \tag{2}
$$
$\theta$ 不随 $C_*$ 改变。门槛可以在 $C_*$ 选定后提高。此处保留两种不同的幂，原因是角方向的实际列在自由一阶只知有界，在真一阶则有另一份小量。对内测只需将上确界取在给到本壁之后。

## 在同一远壁拆开全部非磁低层

取本窗口右端以后的一张共同远壁 $u$，可留 $(u-\max t_j)/L_z\to\infty$。在深处取[准确远壁行](terminal.md#一张固定的远壁)至能量三。置
$$
     \alpha_{h,j}=P_{\rm x}\lambda_{h,t_j},\qquad
     U_{h,j}=W_h(t_j)|_{\rm x}-\mu W_h(t_j)|_{\rm x},\qquad
          \alpha_j=(\alpha_{h,j})_{h\le3},\quad U_j=(U_{h,j})_{h\le3}.
$$
$U_j$ 取横向排列，与 $\alpha_j$ 相乘是低秩算子。所有列先给到本壁。由真空的准确行列关系，$\alpha_j U_j=1$。设 $\epsilon_1<\epsilon/10$，$q=z^{1-\epsilon_1}$。由[准确行的非磁部分 (1)](row.md#结论)及[实际非磁列 (1)](small.md#结论)，
$$
 \|\alpha_j\|_{m\to\mathbb R^r}+\|U_j\|_{\mathbb R^r\to m}\le C,
       \quad \|\alpha_j\|_{\infty\to\mathbb R^r}
                  +\|U_j\|_{\mathbb R^r\to n}\le Cq .              \tag{3}
$$
$r$ 是这里所列非磁方向数。内模板 $f_j$ 可用任意选定的有界磁窗版本，(3) 作用于它无须在真格撤去窗口。外模板仍取[有界及整体平移二阶差](../analytic/mobile.md#场模板及移动投影)的版本。

下面两条一步估计需要不同的高度条件。对中心化不变输入，
$$
 \begin{aligned}
               m_{j+1}(R_j Z)&\le\theta\,m_j(Z)
                         &&\text{若 }\alpha_j Z=0,\\
        |\alpha_{<3,j} X|&\le \eta\,m_j(X)+C_\eta e^{-cM_j}\|X\|_\infty
                         &&(\eta>0\text{ 任意固定}).
 \end{aligned}                                                       \tag{4}
$$
第一行对没有高度约束的一阶输入使用。第二行先定 $\eta$ 再提高门槛。为证，取本壁 $m=1$ 的任意列。在趋于 $Q$ 的窗口上，$\lambda_{h,t_j}$ 对该列的极限是完整物理球面的低层系数。确实由[扣尽全带 (3)](terminal.md#扣尽全带后的衰减)，减去有界的准确低列后在任意足够远固定倍数 $H$ 的壁上至多 $C H^{-3-\delta}$。对壁上原始输入直接用该处的整步式即可。用[完整径向展开](filter.md#厚壁插入和外端梯度)在各该壁的固定大倍球面取系数，乘回 $H^h$ 送 $H\to\infty$，故各低层相消。该论证也可对最坏列取超滤。末壁距离须趋于无穷，已由选择保证。

于是首行在极限中已经没有非磁低层。由[同一批磁模板的构造](both.md#同一批磁模板和两种范数)，先定内模板，再定充分大的 $b$，最后令外模板的低层逼近足够精确。用[低带相消后的单镜上盖](orbit.md#回到完整转移)，完整带至三以上有严格隙，乘回 $b^3$ 仍可保留固定 $\theta<1$。原输入的非磁低投影为零，减去的磁窗也始终在磁空间。故与[原移动模板](../analytic/mobile.md#场模板及移动投影)的全部固定长度极限和低层可逆性相容。若第二行失败，由粗界及 $m=1$ 可选取高度 $\le C e^{cM_j}$ 的反例列。$c$ 取小于[低底荷的高度门槛](restriction.md#结论)，故所有底能严格小于三的非磁投影都在该极限消失，矛盾。

## 一次递推及可任意减小的增长率

暂令 $Y$ 是中心化不变输入，记
$$
         Z=Y-U_j\alpha_jY,\quad Y'=R_jY,\quad
                 Z'=Y'-U_{j+1}\alpha_{j+1}Y' .
$$
$Z$ 可能没有所需的高度上盖，因而只在 $Z$ 上用 (4) 首行。对每个 $h\le3$ 写
$$
      D_{h,j}=b^{3-h}P_{\rm x}T_h(t_j,\ell)|_{\rm x}.
$$
对任意小 $\kappa>0$，在晚期有 $\|D_{3,j}\|\le1+\kappa$。对 $h<3$，$\|D_{h,j}^{-1}\|\le e^{-2\gamma}$，$\gamma>0$ 预先固定。若任一组为空就省去有关项。逐层真实传递给出
$$
 \begin{aligned}
     |\alpha_{h,j+1}Y'-D_{h,j}\alpha_{h,j}Y|&\le C q m_j(Y),\\
              m_{j+1}(Z')&\le(\theta+Cq)m_j(Z)+Cq|\alpha_j Y| .
 \end{aligned}                                                       \tag{5}
$$
首式直接把 $Y-P_jY$ 输入同一远壁。换基矩阵从磁到非磁的块为 $O(z)$，由[实际表换基](small.md#只解非磁的方程)在固定步上得到。$\alpha_j P_jY$ 至多 $Cq m_j(Y)$，因模板有界。次式先对 $Z$ 用 (4) 首行，再扣其新非磁低项，后者只需 $Cq m_j(Z)$。对 $U_j$，裸传递 $A_j U_j$ 严格是全部**中心化**的原格列乘换算，因条件期望保持真实均值。扣除非磁块后只剩 $O(z)$ 的磁块。又 $\|P_j U_j\|_\infty\le C n_j(U_j)\le Cq$，故 (5) 成立。

写 $Z_l=Y_l-U_{i+l}\alpha_{i+l}Y_l$。由 (4) 次行可在 $Y_l$ 上将 $\alpha_{<3}$ 按任意小的 $\eta$ 付还 $m(Y_l)$，另加 $O(z^N)\|X\|_\infty$，$N$ 任意预定。因整个加长窗口内 $\|Y_l\|_\infty\le C_1^l\|X\|_\infty$ 及 $M_j/L_z\to\infty$，故可取到所述精度。先取 $\eta$ 吸收，即有
$$
   m(Y_l)\le C\big(m(Z_l)+|\alpha_{3,i+l}Y_l|\big)
                             +O(z^N)\|X\|_\infty .
$$
将 (5) 两式中次式和 $h=3$ 的首式相加。由 $q\to0$ 和 $\theta<1$，得到在加长窗口内
$$
             m(Y_l)\le C e^{3\kappa l}m_i(X)
                                   +O(z^N)\|X\|_\infty .            \tag{6}
$$
可在起始先提高 $N$，以支付求和及 $e^{3\kappa l}$。$\kappa$ 可以在 $b,C_{**}$ 固定后任意减小。

## 从未来压住三以下的非磁行

对 $h<3$ 将 (5) 首式反解，末端取 $k=\lfloor C_{**} L_z\rfloor$，得
$$
     |\alpha_{h,i+l}Y_l|
        \le C e^{-2\gamma(k-l)}m(Y_k)
              +Cq\sum_{n=l}^{k-1}e^{-2\gamma(n-l)}m(Y_n).
$$
若没有三以下非磁行则不必加长。否则先令 $2\gamma C_0>4$，再令 $4\kappa C_{**}<\epsilon_1$。由 (6) 及 $m_i(X)\le\|X\|_\infty$，上式为 $O(z^{1-3\epsilon_1})\|X\|_\infty$。对 $h=3$ 直接从起点 (3) 前推 (5)，用 (6) 求和，亦为此上盖。两种方向都只需 $0\le l\le C_* L_z$。

在 (5) 次式将 $\theta+Cq$ 以某个固定 $\theta'<1$ 上盖。代入上述全非磁低行的界，便有
$$
           m(Z_l)\le C(\theta')^l m_i(X)
                         +C z^{2-4\epsilon_1}\|X\|_\infty .
$$
把 $U_{i+l}\alpha_{i+l}Y_l$ 以 (3) 的两种范数分别加回，重命名 $\theta'$ 即证 (2)。整个证明中三以下荷的实际行未被置零，只有在逐列极限的 (4) 中用到它们消失。
