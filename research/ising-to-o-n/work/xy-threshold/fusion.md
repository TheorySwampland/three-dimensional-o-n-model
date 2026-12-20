# 单臂访问的极限系数与二荷分支

[固定点二荷融合定理](zero.md)现已证明 $\kappa=0$。下文包含反证所需的正分支条件推导。

取三维最近邻零场铁磁 XY 的自由立方盒极限，固定 $\beta_\chi\le\beta\le\beta_m$。沿用[一荷秩一](separation.md)的记号，$G(x)=c(0-x)$，$X_R=\sum_{Q_R}G$，$|x|=|x|_\infty$。另记
$$
 K(x)=c(2\delta_0-2\delta_x),\qquad k(R)=K(Re_1),\qquad
 H_{uv}(x)=c(2\delta_x-\delta_u-\delta_v),\qquad a_R=X_R/R^3 .
$$
下标为荷表的 $a_p$ 仍表示[一荷系数](separation.md#结论)。所谓普通链指一份物理有向流在各点均匀配对后，从唯一正外腿出发的开迹。以下为研究推导，尚待复核。

## 两次极限

固定 $x$，从原点到 $b$ 的普通链在 $x$ 的一访概率是 $H_{0b}(x)/G(b)$，见[单流访问](../switch/visit/ordinary.md)。先取全空间再令 $|b|\to\infty$，由一荷秩一及对称性可定义
$$
        A(x)=\lim_{|b|\to\infty} H_{0b}(x)/G(b)
             =a_{2\delta_x-\delta_0}
             =a_{2\delta_0-\delta_x}.
$$
存在 $\kappa\in[0,1]$，使
$$
 \boxed{\qquad
 \lim_{|x|\to\infty}\frac{A(x)}{G(x)}=\kappa,\qquad
 \kappa>0\quad\Longleftrightarrow\quad
                 \limsup_{|x|\to\infty} K(x)/G(x)^2>0 .
 \qquad}                                                             \tag{1}
$$
在 $\kappa=0$ 的分支，有一致消失
$$
 \sup_{|u|,|v|\ge L}
 \frac{H_{uv}(0)}{G(u)G(v)}\ \longrightarrow0 .                      \tag{2}
$$
在 $\kappa>0$ 的分支，任取固定 $C_0,\alpha>0$，沿所有充分大的满足
$$
           X_r\le C_0 (r/R)^\alpha X_R\qquad (1\le r\le R)             \tag{3}
$$
的半径，每个固定 $0<c<C$ 都有
$$
 \boxed{\quad
           K(x)\asymp G(x)^2\asymp a_R^2\qquad(cR\le |x|\le CR).
 \quad}                                                             \tag{4}
$$
判别 $\kappa>0$ 只需某一列点的相对二荷下界，结论却传到全部满足 (3) 的半径。

若 $\beta=\beta_\chi$，由[二荷增长判据](../large-charge/chargecriterion.md)得到下列非高斯重构子列的充分条件，
$$
 \boxed{\quad
       \limsup_{|x|\to\infty}K(x)/G(x)^2>0,\qquad
       \limsup_{R\to\infty}\frac{\log X_R}{\log R}>\tfrac32 .
 \quad}                                                             \tag{5}
$$
两条上极限无须在同一列尺度上实现。确实只须在 $X_R/R^{3/2+\eta}$ 取无界纪录，$\eta>0$ 充分小，便有 (3) 及 $\sum_{Q_R}K\gtrsim X_R^2/R^3\ge R^{2\eta}$ 于一列半径，最后的不等号只取充分大的该列。与[一个远端的增长判据](../large-charge/outerleg.md)相比，这里不要求 $X$ 在全部半径对上有正幂增长下界，另用了第一条上极限。只知道[严格端点](../large-charge/strictendpoint.md)尚不能断言 (5) 的第二条。

## 从弱极限读同一臂

由[背景矩阵不等式 (2)](../switch/background.md)，有实 Hilbert 空间中范数至多一的向量 $v_u$，满足
$$
       \langle v_u,v_v\rangle
                  =1-\frac{H_{uv}(0)}{G(u)G(v)} .
$$
取这些向量的闭线性张成。固定 $u$，由一荷秩一，
$$
     \lim_{|v|\to\infty}\langle v_u,v_v\rangle=1-A(u)/G(u).
$$
一致有界和稠密性给出全方向弱极限 $v_\infty$。再令 $|u|\to\infty$ 得 $\kappa=1-\|v_\infty\|^2$。特别
$$
            \limsup_{|x|\to\infty}K(x)/G(x)^2\le\kappa
$$
由范数弱下半连续即得。若 $\kappa=0$，则 $v_u$ 实际依范数收敛到 $v_\infty$，从而有 (2)。此结论尚未交换两次极限来断言 $\kappa>0$ 时也有同样的强收敛。

正场还有
$$
        \limsup_{h\downarrow0}\frac{\mu_h z_0^2}{M(h)^2}\le\kappa .    \tag{6}
$$
在带场图上把鬼点也作为一个向量指标。普通位置的内积趋于上式的零场内积。对于一端是鬼点、另一端是固定 $u$ 的内积，由[正场的一荷辨认](separation.md#正场的一端)趋于 $1-A(u)/G(u)$。沿任意令鬼点范数平方收敛的子列，极限 Gram 矩阵仍半正定，故新向量在旧空间上的投影恰为 $v_\infty$。鬼点向量范数平方是 $1-\mu_h z_0^2/M(h)^2$，即得 (6)。

## 后一次访问的离开边

证明从 $\kappa>0$ 到 (4) 的关键是，同一条普通链上相继访问两处，第一段仍须付出普通链的一访，不能只把两次访问都拆成二点函数。固定 $z\ne w$，$w\ne b$，有
$$
 G(b)\Pr_{0b}\{\text{先有一次访问 }z,\ \text{随后有一次访问 }w\}
        \le H_{0w}(z)\sum_{t\sim w}\frac{\beta}{2}G(b-t) .           \tag{7}
$$
先在有限自由图取图内读数和相邻点。选取符合要求的一次 $w$ 的离开步 $w\to t$，按可能的选择求和只会增大。用[逐步删除](../infrared/scale.md)的连续标记权，在这一步之前停止。原前段加上 $w$ 的离开标记，正是以 $w$ 为终点的完整普通链标记，带有访问 $z$ 的限制。余图从 $t$ 至 $b$ 的全部质量由 Ginibre 至多为未削弱的 $G(b-t)$，出边权至多 $\beta/2$。亦可由[单链步列权 (3)](../large-charge/twotrail.md)直接核对。前段在 $w$ 的终点出现计一次，后段从 $t$ 开始，故各点的配对次数为两段次数相加。按先前段、再后段的顺序分配单纯形份额，前段分配后各点尚余的比例为 $s_x$。后段的积分体积付 $\prod_x s_x^{h_x'}$，其中 $h_x'$ 为后段配对次数。它正等于后段使用 $J_{uv}\sqrt{s_us_v}$ 所付的步因子再乘 $\sqrt{s_t s_b}\le1$。真空比也按剩余比例拆成两段。这给出上述切路上界。前段普通链一访的总质量恰为 $H_{0w}(z)$，证得 (7)。

取任意固定有限集 $D$，$b\notin D$，在一条普通链上令 $N_D$ 是所访的 $D$ 中不同点数。由 $N_D(N_D-1)/2$ 至多为存在这种先后访问的有序点对数，先在有限图用 Jensen 和 (7)，再取自由极限、再令 $|b|\to\infty$。用[固定平移](separation.md#二点的固定平移和好壳)得
$$
  \left(\sum_{z\in D}A(z)\right)^2
   \le \sum_{z\in D}A(z)+6\beta
                  \sum_{\substack{z,w\in D\\z\ne w}}H_{0w}(z).       \tag{8}
$$
这里不需要先证明访问时间在长链极限中紧。

## 好壳上的两臂

设 $\kappa>0$，$R$ 满足 (3)。取 $D=Q_R\setminus Q_{\lfloor R/2\rfloor}$。由[轴向对数凸性的固定倍率推论](record.md#纪录上的固定倍率)，$G(z)\asymp a_R$ 在 $D$ 上成立。故 $\sum_D A(z)\gtrsim_\kappa X_R$。由 (8)，
$$
                 \sum_{z,w\in D}H_{0w}(z)\gtrsim_\kappa X_R^2 .       \tag{9}
$$
对 $|z-w|\le\epsilon R$ 的对，使用 $H_{0w}(z)\le G(z)G(z-w)$，总贡献至多 $X_R X_{\lfloor\epsilon R\rfloor}$。由 (3) 先固定充分小的 $\epsilon>0$，这部分不超过 (9) 下界的一半。在其余点对上用[逐腿反射 (1)](../large-charge/pointmirror.md)和普通二点的固定倍率比较，
$$
        H_{0w}(z)\le C\sqrt{k(\lfloor\epsilon R/8\rfloor)G(z)G(z-w)}
               \le C_\epsilon a_R\sqrt{k(\lfloor\epsilon R/8\rfloor)}.
$$
从而 $k(\lfloor\epsilon R/8\rfloor)\gtrsim a_R^2$。在上述半径一半处，$k\le g^2\lesssim_\epsilon a_R^2$，$g(s)=G(se_1)$。轴向转移给 $k$ 对数凸且不增，故下界传到任意固定倍数处。由 $K(x)\ge k(|x|_1)$ 即得 (4)。由[反射下界 (4)](../os/reflection.md)总有一列满足 (3) 的半径，故 (1) 也得证。

(9) 另给出沿 (3) 的定量下界。以 $M_R=\sum_{u\in Q_{3R}}z_u/\|\sum_{u\in Q_{3R}}z_u\|_2$ 记普通磁窗，则
$$
                \langle M_R^2\bar z_x^2\rangle\gtrsim_\kappa a_R
                             \qquad (x\in Q_R).                     \tag{10}
$$
把 (9) 每项平移 $x-z$，普通两端分别落在 $x-z,x+w-z$，这对位置唯一决定 $z,w$。其余项非负，归一分母至多 $C R^3 X_R$。所以 (10) 成立。特别可以把 (10) 代入[相遇计数](../large-charge/encounter.md)。仍须处理 $Y_R=\sum_{Q_R}K$ 远大于 $R^3a_R^2$ 的情形，不能只凭 (10) 得到一致的四阶亏损。

## 全尺度的平方泡图

若 $\kappa>0$，写 $B_R=\sum_{Q_R}G^2$，$Y_R=\sum_{Q_R}K$，则在**全部**半径上
$$
                         Y_R\asymp_\beta B_R .                       \tag{11}
$$
上界由 $K\le G^2$。证明下界只须使用 (4) 中一组固定的好半径。对整数 $j\ge0$ 置 $D_j=2^{-3j}X_{2^j}^2$，固定 $0<\alpha<3/2$。称 $j$ 为纪录，若 $2^{-\alpha j}X_{2^j}$ 不小于此前全部值。设 $i\le j$ 是不超过 $j$ 的最后一次纪录，便有
$$
       D_j\le 2^{-(3-2\alpha)(j-i)}D_i .
$$
每个纪录半径有 (3)，常数可取 $2^\alpha$。故除有限多项外 $D_i\le C\sum_{Q_{2^i}\setminus Q_{2^{i-1}}} K$。另一方面，由[轴向上界](../infrared/scale.md)和盒和的固定倍率比较，
$$
              B_{2^n}\le C\sum_{j\le n}D_j
                       \le C_\alpha\sum_{i\le n,\ i\text{ 为纪录}}D_i
                       \le C'_\beta Y_{2^n}.
$$
有限项由 $Y_R\ge1$ 吸收，非二进半径用 $B_{2R}\lesssim B_R$ 即可，这一倍增界只用外壳上 $G\lesssim X_R/R^3$ 与 Cauchy–Schwarz。

以下说明仅用 (11) 时剩余的情形。该情形现已由[同尺度饱和与三分之一上界](third.md)排除。在 $\beta_\chi$，若 $\kappa>0$ 且没有非高斯重构子列，则由[二荷增长判据](../large-charge/chargecriterion.md)有 $B_R=R^{o(1)}$，再由[反射下界 (3)](../os/reflection.md)得
$$
             G(x)=|x|^{-3/2+o(1)},\qquad X_R=R^{3/2+o(1)} .
$$
此时 $K(x)=|x|^{-3+o(1)}$。事实上对任意固定 $\delta>0$，最后一次不超过 $R^{1+\delta}$ 的上述纪录必至少为 $R$，否则 $2^{-\alpha j}X_{2^j}$ 的幂次 $3/2-\alpha>0$ 在这两个半径间矛盾。用 (4) 与 $K(x)\ge k(|x|_1)$ 得 $|x|^{-3(1+\delta)+o(1)}$ 的下界，再令 $\delta\downarrow0$ 即得。没有把这些幂次换成两侧纯幂比较。
