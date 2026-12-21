# 局部折叠可在整段小深度上保留一次幂

**研究稿，待复核。** 取[两端环境](factor.md)的三维临界 XY，沿满足其 (1) 的普通上纪录半径。记
$$
          W_R=D_R q_\ell^*,\qquad
 \ell=i-\lceil C_*\log_2 A\rceil,\qquad D_R=R^3a_R^2\asymp A^2 .
$$
将 $C_*$ 取到足够大，以下所有调用都只须固定有限的幂次。由[浅层下界 (1)](layer.md)有 $W_R\gtrsim1$。[外端停止 (4)](../../large-charge/outerstop.md#一块平面附近的局部吸收)以两次停止给出深度的 $3/4$ 次幂，代价为 $A^4$。这里利用[两端独立的折叠一访 (3)](factor.md)在同时保留两端小因子的估计中建立自洽不等式。

## 两端估计

设 $R/A\le r\le R$，$|a-b|\ge8r$。以 $a$ 为心，在 $a+Q_{2r}$ 内取一张格面的独立[折叠参数](../../sector/fold.md)，$a$ 在保留侧，距面 $j\ge1$。盒外改为一，所得场记 $P$。可一起取另一张格面的独立折叠参数 $Q$，这次用完整半空间，$a,b$ 都在保留侧，$a$ 距该面至少 $4r$，$b$ 距面 $k\ge1$。两份中任一份均可省去，省去时对应深度取无穷。记
$$
 U=\max\{A^{-32},\min(1,j/r)\},\qquad
 V=\max\{A^{-80},\min(1,k/r)\}.
$$
则
$$
 \boxed{\qquad
 \limsup_{\rm box}\mathbb E G^{[PQ]}_{ab}
        \le C W_R^2 a_R (R/r)^{128}\, U V .
 \qquad}                                                           \tag{1}
$$
这里 $[PQ]$ 是两场逐点相乘、按平方根削弱边。对于固定比例的 $r$，关键是 $U,V$ 都以一次幂保留。$(R/r)^{128}$ 只用于在小尺度停止递推。

完整半空间场 $T$ 的一个简单估计后面会反复使用。若 $|x-y|\ge s$，$s\le R$，一端到面的深度为 $j$，则
$$
 \limsup_{\rm box}\mathbb E G^{[T]}_{xy}
    \lesssim A s^{-3/2}\min\{1,(j+1)/s\}.                            \tag{2}
$$
两端各读一步，用[镜像差 (8)](../../large-charge/shallowtriangle.md#浅层平均)消去端点因子。若法向位移较小而横向位移大，仍有同样的绝对差分界。具体地，在实现最大位移的坐标作时间方向，由[联合谱锥的单点表示](../../large-charge/relativegradient.md#一侧有界的插值)，各方向一步差至多
$C s^{-1} g(\lfloor s/4\rfloor)$，因谱中横动量绝对值至多常数倍能量，$E e^{-sE}\lesssim s^{-1}e^{-sE/2}$。当 $j+1\le s/8$ 时移到镜像的各步都保持至少固定倍数的 $s$ 的间距。其余位置直接用普通二点，面上及反侧的点与其余点不连通。

## 统一上确界

令 $Z$ 为一与 (1) 左边除以 $a_R(R/r)^{128}UV$ 在上述全部位置、半径和两份场选择中的上确界两者之大。$R$ 固定时由普通二点上界可知 $Z<\infty$。若 $r\le 128R/A$，因
$$
         \sup_{|x|\ge r/4}G(x)\lesssim A r^{-3/2}
                         \asymp a_R(R/r)^{3/2}=:B_r ,
$$
且 $UV\ge A^{-112}$，这些尺度对 $Z$ 的贡献至多为常数。下文设 $r>128R/A$，故 $\lfloor r/64\rfloor$ 仍可用于 $Z$。将 $B_r$ 作为本尺度的二点单位。

在图 $J_{PQ}$ 上从 $a$ 到 $b$ 读普通链，用 $a+Q_r$ 六面各两份独立折叠试验。它们与 $P,Q$ 独立。每次到达都按固定顺序试验，至迟到面必停。设首停在 $z$，写
$$
 e=r-|z-a|,\qquad t=|z-a|.
$$
$e$ 是最小面深度。按十二份中致停的一份分项，余下十一份之积记为 $S$，故每一面至少还留一份。致停份必须在 $z$ 触面，余下的在首次到 $z$ 以前生存。于是
$$
     \mathbb E G^{[PQ]}_{ab}
     \le C\sum_{S}\sum_{z\in a+Q_r}
          g(2e)\ \mathbb E N_S^{[PQ]}(a,b;z) .                       \tag{3}
$$
这里 $g(0)=1$，已用[触面上界](../../sector/residue/fold-moment.md)及轴向不增。下文所有估计取盒上极限，固定 $R$ 时只有有限个面和点。量纲关系为
$$
               A r^{3/2} B_r \asymp A^2 \asymp D_R .
                                                                    \tag{4}
$$

## 可直接去掉的薄区域

先记一个粗界。在 $t\ge r/2$、$e$ 很小时，按[首次入边切开](../../large-charge/stopcluster.md)，前段仅留 $S$ 中最近面的参数，后段仅留 $Q$。两者独立，由 (2)，
$$
       \limsup_{\rm box}\mathbb E N_S^{[PQ]}(a,b;z)
                    \lesssim B_r^2\,(e+1)V/r .                     \tag{5}
$$
因此 $e< r A^{-80}$ 连同面上对 (3) 至多付
$$
       C A r^2 B_r^2 V r^{-1}
              \sum_{e< r A^{-80}}(1+e)^{-1/2}
               \lesssim B_r V A^{2-40}\lesssim B_r U V.
$$
这里在很浅处仍保留了后端 $V$。

$t<r A^{-128}$ 时用未经削弱的普通一访上界 $G(z-a)G(z-b)$，对 (3) 贡献至多
$$
 C B_r^2 X_{\lceil r A^{-128}\rceil}
                     \lesssim B_r A^{2-192}\lesssim B_r U V .
$$
若有 $P$，其格面上及反侧的 $z$ 不会被访问。对距该面不超过 $r A^{-512}$ 的其余点，在前两个范围以外用 $G(z-a)\lesssim B_r A^{192}$、$g(2e)\lesssim B_r A^{120}$、$G(z-b)\lesssim B_r$。至多 $C r^3 A^{-512}$ 个点，代价仍至多 $C B_r U V$。这些门槛均随 $R$ 趋无穷，因为 $A=R^{o(1)}$。

## 其余区域的一访

按 $e\le r/2$ 或 $t\le r/2$ 分为外、内两部，分别以 $e/r$ 或 $t/r$ 在 $[\delta,2\delta)$ 分二进组。每组分别有 $O(r^3\delta)$ 或 $O(r^3\delta^3)$ 个位置。在每组里只留下未被上节丢掉的点，以[两端环境 (3)](factor.md)的内盒 $E$ 覆盖，取 $L=1000,N=1000$。例如用等边长格网，只保留交到所求集合的格盒，再用同阶的 $E$ 包住各格。总格点数至多上述计数界的常数倍，因辅助半径远小于每个组的宽度。

核对三场 $P,Q,S$ 的要求。$P$ 的有效点距面至少 $r A^{-512}$，$Q$ 的面距该盒至少 $2r$，$S$ 各面深度至少 $r A^{-80}$，到 $a,b$ 的距离至少 $r A^{-128}$。选大 $C_1$ 后直至各 $c+Q_{2m}$ 仍保留这些距离的固定比例。故各场失效率的期望由 $g$ 的上界满足所需 (2)。两端估计中的 $A^{-1000}a_R^2$ 误差在 (3) 求和后至多 $C B_r U V$，用 $g(2e)\lesssim B_r A^{120}$ 和 $r^3 a_R^2\le D_R$ 即可。取 $C_*$ 足够大，使这一调用和后文各次调用使用同一 $\ell$。

对全部位置及小盒 $E$，由 (2) 有
$$
               \max_{y\in E}\limsup_{\rm box}\mathbb E G^{[Q]}_{by}
                             \lesssim B_r V .
$$
记另一个因子为 $F(y)=\limsup_{\rm box}\mathbb E G^{[PS]}_{ay}$。因 $S$ 在 $a+Q_r$ 外恒零，$P$ 在此处可换回原来的完整半空间参数，之后可以舍弃 $S$。故在内部各组
$$
              F(y)\lesssim B_r\delta^{-3/2}\min(1,U/\delta).
$$
结合 (3)、(4) 和[两端环境 (3)](factor.md)，在内部各组的总和至多
$$
 C B_r W_R V
           \sum_{\delta}\delta^{3/2}\min(1,U/\delta)
                          \lesssim B_r W_R V U .                    \tag{6}
$$

外部各组首先有 $F(y)\lesssim B_r U$。再只留 $S$ 中一个最近面的完整折叠，把 $P$ 截到更小的 $a+Q_{2r'}$，$r'=\lfloor r/64\rfloor$。新对 $(a,y)$ 满足 $|a-y|\ge r/3$，$a$ 距所留的面为 $r$，$y$ 的深度至多 $C r\delta$。归一化的两个小因子至多 $C U,C\delta$，第二个因 $\delta\gtrsim A^{-80}$，截断不影响此界。用 $Z$ 的定义得
$$
 F(y)\lesssim B_r U
          \min\{1,Z(R/r)^{128-3/2}\delta\}.
$$
此处可以把固定的 $64^{128}$ 吸进常数。于是外部各组的代价至多
$$
 \begin{aligned}
 C B_r W_R U V
       \sum_{\delta} \delta^{-1/2}
                    \min\{1,Z(R/r)^{128-3/2}\delta\}
     &\lesssim B_r W_R U V \sqrt{Z(R/r)^{128-3/2}} .
 \end{aligned}                                                       \tag{7}
$$
这用两段几何和。将 (6)、(7) 和薄区域贡献加起来，除以 $a_R(R/r)^{128}UV$ 并取上确界，
$$
                       Z\lesssim 1+W_R+W_R\sqrt Z .
$$
故 $Z\lesssim W_R^2$，得 (1)。该估计允许只在一个固定比例的盒中使用折叠，其余区域完全不作试验，见[首次穿越](crossing.md)。
