# XY 中实际异号无穷簇接触有有限期望即唯一

**研究推导，待复核。** 三维最近邻铁磁 XY，固定 $\beta>0$、$m_*(\beta)=0$，$\eta$ 为任意零场 Gibbs 态。在一根预选轴 $X$ 上作[实际符号开边](subspace.md)，令 $I_+,I_-$ 为全部正、负无穷开簇的点集，$C$ 为一端在 $I_+$、另一端在 $I_-$ 的最近邻边集。则
$$
               \boxed{\quad
                   \widehat\eta_X|C|<\infty
                             \quad\Longrightarrow\quad\eta=\pi .
                     \quad}                                        \tag{1}
$$
没有接触位置权，没有增开，也没有平移假设。[Goel 引理 10.1、命题 10.2](https://zenodo.org/records/25484460/files/xy_heisenberg_continuous_transition_v1.pdf#page=18)由接触数几乎必然有限推出逃逸平移的局部极限。本页在一阶矩条件下处理指定位置。只用几乎必然有限的版本仍待证。本页是纸面推导，不属于该文的形式化范围。

证明揭示整份 $I_+$，但让 $I_-$ 保持随机。剩余图只有一组 $X$ 端点，洞壁则产生任意实 $Y$ 场的混合。关键是把远壁换成第二组同号 $X$ 源，用[两组同号源](wall.md)估计第一组单独到达根的概率。换源代价只计原壁和第一组的接触。

## 一条有限图不等式

用[外墙图](wall.md)的记号。只在 $U$ 有外墙 $X$ 源 $A$，可附带该处所述的辅助符号点。$Y$ 场分为外墙场 $B$、一个总绝对值为 $L$ 的实表 $B^0$、任意实表 $b$。允许三张表的支撑重叠，$A$ 和辅助号的场皆非负。把所有 $A$ 端接到同一枚指定正号的鬼点 $a$。先不放第二枚鬼点，记这个实际图的 $X_i$ 均值为 $m_i\ge0$。令 $H$ 为[外墙磁化式 (1)](wall.md#两组同号源中只接外墙的-xy-磁化)所用的同向外场上界，只按 $A,B$ 和辅助号边强选取，不计 $B^0,b$。有绝对常数 $C_1$ 使
$$
              \boxed{\quad
                 m_x\le 2\sqrt2\,e^{2L}m_x(H)
                           + C_1\sqrt{\sum_i |b_i| m_i}.
                    \quad}                                         \tag{2}
$$
特别地，无论点数、$b$ 的最大值或总量有多大，右端第二项只用原来场下的磁化。

## 在右半平面移动远壁

把 $a$ 的号改成自由公平先验。各点另加场 $H_i(z)X_i+K_i(z)Y_i$ 及一处 $tX_x$，取代原来的 $b$，保留 $B+B^0$。记
$$
 \begin{aligned}
     D_i&=|b_i|,\qquad
     H_i(z)=\frac{2 D_i z}{1+z^2},\qquad
     K_i(z)= b_i\frac{1-z^2}{1+z^2},\\
     G(z,t)&=\langle\sigma_a\rangle_{z,t}.
 \end{aligned}
$$
$H_i(z)$ 是移动中加的 $X$ 场，与 (2) 中的外墙上界 $H$ 用参数区别。$z=0$ 对应原图留 $a$ 自由，$z=1$ 时 $b$ 已由同号源 $D$ 代替。$D_i>0$ 时
$$
             H_i(z)\pm\mathrm iK_i(z)
                      =\pm\mathrm i b_i+
                         \frac{2D_i^2 z}{D_i\pm\mathrm i b_i z}
$$
都把开右半平面送入开右半平面。可视为[两列荷的半平面变场](../interface/mobius.md#直接取零点处的导数)中目标强度等于改变量绝对值的一种特例。

若 $t=\mathrm i u$，$u$ 为实数且 $|u|\le1/4$，则 $G(\cdot,\mathrm i u)$ 在开右半平面全纯，实部非负。为核对这一步，给 $a$ 临时另加场 $h$。普通圆周点用两列荷的 Lee–Yang 稳定性，辅助 Ising 点及鬼点可直接用 $\cosh$ 的纯虚根乘积。各实 $Y$ 场和虚 $X$ 场只加两列荷的虚部。圆周键是非负的异列配对，$X$ 单轴键是各列非负组合的配对，按[两列荷多项式逼近](../../../ising-to-o-n/work/lee/response.md#单点谱表示)均保右半平面无零性。具体地 Ising 点可用一列场变量，$X$ 与其相接时用圆周两列导数的非负组合，因各求导算子交换，可分别按非负系数操作。

先给每点添任意小的正 $X$ 场，再取极限。由 Hurwitz，$\Re z>0,\Re h>0$ 的配分无零点，在 $h=0$ 恢复的配分对 $\Re z>0$ 也无零点。两次都不恒零，因为取实 $z>0$ 和相应实 $h$ 时，只多一处虚场，配分实部至少为去掉虚场的正配分乘 $\cos u$。写全配分为 $e^h Z_++e^{-h}Z_-$，这里两项按 $a$ 的号区分。故 $|Z_-|\le |Z_+|$，得
$$
                \Re G(z,\mathrm i u)
                    =\Re\frac{Z_+-Z_-}{Z_++Z_-}\ge0 .
$$

## 只在零探针处支付壁磁化

在 $(z,t)=(0,0)$，把 $a$ 及所有 $X$ 号一起翻转给 $G(0,0)=0$。$H_i'(0)=2D_i$，$K_i'(0)=0$，所以
$$
      \partial_t G(0,0)=m_x,\qquad
      \partial_z G(0,0)=2\sum_i D_i m_i=:\epsilon .
$$
右半平面 Schwarz–Pick 对 $G(\cdot,0)$ 在正实轴给
$$
                   0\le G(s,0)\le \epsilon s,\quad s>0 .          \tag{3}
$$
确实除非恒零，它在正实轴上严格正，$G(s,0)/G(s',0)\le s/s'$ 对 $s>s'>0$ 成立，送 $s'\downarrow0$。对 $G(\cdot,\mathrm i u)$ 在 $s,2s$ 两点用同一不等式，得到
$$
       |G(2s,\mathrm i u)-G(s,\mathrm i u)|
                                   \le C\Re G(s,\mathrm i u).
$$
这是因为两点的半平面伪双曲距离为 $1/3$。若像落在虚轴，则函数恒为常数，仍适用。

实 $s>0$ 时 $G(s,t)$ 是正概率下
$\mathbb E_s[\sigma_a e^{tX_x}]/\mathbb E_s[e^{tX_x}]$，故在 $|t|\le 1/4$ 有统一 Taylor 二阶余项界。在 $t=0$ 的一阶导数为实数，从而
$$
            \Re G(s,\mathrm i u)\le\epsilon s+C u^2.
$$
对上面的两点差取虚部，再作差商，
$$
   |\partial_tG(2s,0)-\partial_tG(s,0)|
                       \le C(\epsilon s/u+u),\qquad 0<u\le 1/4 .
$$
当 $\epsilon\le1/16$ 时取 $u=\sqrt{\epsilon s}$，$s=2^{-j}$，$j\ge1$。$\epsilon=0$ 时直接送 $u$ 到零。求和得
$$
                    |m_x-\partial_tG(1,0)|\le C\sqrt\epsilon .
                                                                    \tag{4}
$$
有限图在 $(0,0)$ 的解析性保证了左端的极限。$\epsilon>1/16$ 时 (2) 直接用 $m_x\le1$。这里特意没有在非零虚探针处求壁的边界导数，后者会多出根所在有限簇到壁的二点。

## 换源后的两种到达

在 $z=1,t=0$ 时把 $D$ 接到另一枚指定正号 $d$，$a$ 仍自由。用实际符号开边，给定垂直投影及开闭，未接 $d$ 的分量各有独立公平号。故
$$
 \begin{aligned}
       G(1,0)&=\Pr(a\leftrightarrow d),\\
       \partial_t G(1,0)
         &=\mathbb E[|X_x|\mathbf1_{\{x\leftrightarrow a\}}]
                      -G(1,0)\mathbb E X_x \\
         &\le \Pr(a\leftrightarrow d)
                 +\mathbb E[|X_x|\mathbf1_{\{x\leftrightarrow a,\,
                                                    x\not\leftrightarrow d\}}].
 \end{aligned}
$$
末项事件上 $a$ 是公平号，故该项至多为钉正 $a$ 后相应均值的两倍。由 (3)、[外墙界](wall.md)及额外有限场 $B^0$ 的密度比，右端至多 $\epsilon+2\sqrt2\,e^{2L}m_x(H)$。代入 (4) 得 (2)。

## 在真实联合律中揭示一个号

现在取 $X$ 为给定的符号轴，$Y$ 为其垂直轴。揭示 $P=I_+$ 以及 $P$ 内的自旋、开闭，令 $S=P^c$。在 $S$ 上再揭示 $Q_R$ 外的垂直投影、外部诱导图的开闭及其无穷簇号。这些无穷簇若有，必全为负。记 $U_R=S\cap Q_R$。将 $X$ 的符号在 $S$ 上统一反转来记，故负无穷外簇都接到正鬼点 $a$，外部有限簇各只给一枚自由辅助号。$U_R$ 内没有其它固定 $X$ 源。

给定上述记录，$U_R$ 内使用原 XY 作用，$S$ 内向盒外的穿边是 (2) 的外墙项。触及 $P$ 的边必须关闭，在每个 $i\in U_R$ 留下因子
$$
         e^{b_i^0Y_i-\lambda_i|X_i|},\qquad
           b_i^0=\beta\sum_{j\in P:\,j\sim i} Y_j,\quad
           \lambda_i=\beta\sum_{j\in P:\,j\sim i}|X_j|.             \tag{5}
$$
为验证随机域条件，可先按 $U_R$ 取有限分割。给定其补图的全部开闭与无穷号后，补图中所有正无穷簇的点集须恰为所揭示的 $P$。原图在 $U_R$ 中没有正无穷簇点，故删除 $U_R$ 不影响任何正无穷簇。反过来只要穿到 $P$ 的边全关，接回有限多个点不可能使其它正有限簇变成无穷簇。于是对补图原有无穷号之外，只需施加这些闭边要求。删去触及 $U_R$ 的作用后，补图的自由有限簇号可独立翻转，按[外部记录的有限图规则](contact.md#只给定外部记录)接回。给定自旋时开闭独立，闭边的 $X$ 作用恰为 $-\beta|X_iX_j|$，得到 (5)。

## 洞壁因子的实场表示

对 $|y|<1$、$r=\sqrt{1-y^2}$、$|b^0|,\lambda\le6\beta$、$\lambda\ge0$，可取正有限测度 $\rho$ 使
$$
 \begin{aligned}
        \int e^{vy}\,d\rho(v)&= e^{b^0y-\lambda r},\\
        r\int |v| e^{vy}\,d\rho(v)&\le C_\beta e^{b^0y-\lambda r}.
 \end{aligned}                                                       \tag{6}
$$
$\lambda=0$ 取 $b^0$ 处的点质量。否则用
$$
        e^{-\lambda r}=\frac{\lambda}{2\sqrt\pi}
           \int_0^\infty t^{-3/2}e^{-\lambda^2/(4t)-t r^2}\,dt .
$$
该积分由高斯积分换元可得。把 $e^{-t r^2}$ 写成 $e^{-t}\mathbb E e^{y\sqrt{2t}Z}$，$Z$ 标准正态，取 $v=b^0+\sqrt{2t}Z$ 即得第一式。在 $e^{vy}$ 加权后，给定 $t$ 的 $v$ 为均值 $b^0+2ty$、方差 $2t$ 的正态，且 $t$ 的均值为 $\lambda/(2r)$，由对 $r^2$ 微分得到。这给出第二式。

在整份真实样本上，对每个 $i\in S$ 按 (6) 的 $e^{vY_i}$ 加权归一律独立抽 $v_i$，没有接触 $P$ 的点取 $v_i=0$。这张表可对所有 $R$ 共用。再给定 $U_R$ 内的 $v$ 时，(5) 就替换成实 $Y$ 场 $v_i$。刚才的有限图中，原场读数 $m_i$ 恰是 $|X_i|\mathbf1_{\{i\in I_-\}}$ 在这些资料下的条件均值，因为每个无穷簇都须有一支留在有限盒外，且所有未接 $a$ 的有限簇号独立公平。若 $i\notin S$，约定 $m_i=0,v_i=0$。

## 先送外墙，再送固定窗

固定根 $x$，取 $K=Q_k$。在 (2) 中用 $K$ 内的 $v$ 作 $B^0$，其余作 $b$。写
$$
              L_k=\sum_{i\in K}|v_i|,\qquad
              T_{k,R}=\sum_{i\in U_R\setminus K}|v_i|m_i .
$$
$L_k$ 几乎处处有限，且不依赖 $R>k$。$T_{k,R}$ 用塔式法则及 (6) 给出
$$
  \begin{aligned}
       \mathbb E T_{k,R}
         &=\mathbb E\sum_{i\in U_R\setminus K}
                       |v_i|\,|X_i|\,\mathbf1_{\{i\in I_-\}}\\
         &\le C_\beta\,
             \widehat\eta_X\#\{ij\in C:i\in I_-\setminus K\}.
  \end{aligned}
$$
这里的期望包括所加的壁场记录。因 $U_R$ 是原格删点图，辅助号只接外层，在 $R$ 充分大时 (2) 给出
$$
    \widehat\eta_X[|X_x|\mathbf1_{\{x\in I_-\}}]
       \le \mathbb E\min(1,C_x e^{2L_k} R^{-\kappa})
                     + C_1\sqrt{\mathbb E T_{k,R}} .
$$
先送 $R$ 趋于无穷，首项由有界收敛消失，无须 $e^{2L_k}$ 可积。再送 $k$ 趋于无穷，由 (1) 的前提第二项趋零。对每个固定点成立，且点上 $|X_x|=0$ 为零测。于是负无穷开簇几乎必然不存在。[Goel 定理 9.1](https://doi.org/10.5281/zenodo.25484460) 的 XY 单轴结论即给出 (1)。这里只使用了该文的无异号共存判据，未将任意边界视为同向外界。
