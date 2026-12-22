# 固定抽到的振幅表，另换纵向实场

**研究推导，待复核。** 取[条件角图](conditional.md)的可积纪录、W 和 $2\le d<N$。用 $tX_f$ 从整张图抽取 $P$ 块的振幅表 $a$，$p=G*f$。以下只变更**给定此表后的 $d$ 维角图**，不按新场重新抽表。记其在场 $tX_F$ 下的均值为 $\langle\ \rangle_{a,F}$，横向二点为 $C_a^F(h,k)=\langle Y_hY_k\rangle_{a,F}$，$Y$ 为该块内任一条正交于 $X$ 的轴。写 $P_a(tF)$ 为该图相对其零场的配分。

## 结论

取任意光滑实窗 $g$，
$$
             F=f+g,\qquad c f\le F\le C f,\qquad 0<c<C<\infty .
$$
允许 $g$ 带号。对任意固定受控窗 $h,k$，即光滑且 $|h|,|k|\le C' f$，在原来的有场振幅律下，
$$
 \boxed{\begin{aligned}
           C_a^F(h,k)&\longrightarrow
                         \langle h,(I+G\,g/p)^{-1}G k\rangle ,\\
            t^{-1}\langle X_h\rangle_{a,F}
                         &\longrightarrow \int h\,p ,\\
       t^{-2}\log\frac{P_a(tF)}{P_a(tf)}
                         &\longrightarrow \int g\,p .
 \end{aligned}}                                                       \tag{1}
$$
收敛取任意固定有限次范数，先热力学、格距，再送 $t\to\infty$。第一式的乘法算子 $g/p$ 保留符号，逆只需在包含全部支撑的紧盒上理解。还能在第二式对 $F$ 求任意固定次受控的方向导数，右侧的相应导数均为零，特别
$\operatorname{Cov}_{a,F}(X_h,X_k)\to0$。横向各固定阶矩则收敛于以第一式为协方差的高斯矩。

## 势核与沿线延拓

在紧盒 $K$ 上用 $G$ 表同一核的积分算子，$w=f/p$。$G$ 有界且半正定，因局部可积的正 Yukawa 混合。$\sqrt w G\sqrt w$ 作用在 $\sqrt{fp}$ 上不变，Schur 检验给 $\|\sqrt w G\sqrt w\|\le1$，在 $w=0$ 处相应行列都为零。故 $0\le G^{1/2}wG^{1/2}\le I$。在 $F_z=f+z g$ 的一份包含 $[0,1]$ 的有界复邻域中，$\Re F_z\ge c' f$，$0<c'<1$，于是
$$
             R(z)=G^{1/2}\big(I+zG^{1/2}(g/p)G^{1/2}\big)^{-1}G^{1/2}
$$
全纯且一致有界。它解决 $(I+zG(g/p))R(z)=G$，而且 $R(z)F_z=p$。

在足够小的上述邻域中，$C_a^{F_z}(h,k)$ 同样全纯，在邻域稍微缩小以后
$$
          \sup_z |C_a^{F_z}(h,k)|\le C'' C_a^f(f,f).               \tag{2}
$$
的确可再在 $Y$ 方向给 $h,k$ 各加一份 $t$ 乘小复参数的场。按[条件累积量的次数限制](conditional.md#条件累积量的次数限制)，相对 $tf$ 配分的对数实部上界为 $C'' t^2 C_a^f(f,f)$，对数分支在原点为零。沿有限个重叠内盘用实部上界或 Harnack 再用 Cauchy 得 (2)，因为两次横场导数恰给 $t^2$ 倍的二点。相同论证可加入任意有限个受控的纵向方向。该随机上界在原来 $a$ 律下有各固定阶的一致范数界，见[条件二点](response.md#两个上界)。

先取 $\operatorname{supp}g\subset\{f>0\}$。在 $z=0$ 的各阶导数由[条件角图的式 (2)](conditional.md#结论)正好给 $R(z)$ 的磁端配对。沿任意反证对角列，(2) 给紧开拓扑的概率紧性，可能的极限在原点的所有导数都是确定的，故由恒等定理只能为上述确定函数。于是局部一致依概率收敛，用高矩界即得有限次范数收敛，包括固定次数的导数。这里的反证列可在每个 $t$ 以后把前面有限个格距极限的误差取小，对所需的可数阶数作对角化。

## 去掉纵向变化的内部支撑限制

令 $\eta_\epsilon$ 是 $f$ 的光滑截断，$f\le\epsilon$ 时为零，$f\ge2\epsilon$ 时为一，且 $0\le\eta_\epsilon\le1$。用 $g_\epsilon=\eta_\epsilon g$。势核中的乘子在算子范数趋于原值，因为紧盒上 $p$ 有严格正下界且 $|g|\le C_0 f$。说明条件二点也可作这一步，避免直接对 $g-g_\epsilon$ 使用 $L^\infty(1/f)$ 的小量。

在任意实窗 $z_0$ 满足 $c_0 f\le z_0\le C_1 f$ 时，对非负 $r\le C_2 f$，有
$$
 \left|\partial_{\delta=0} C_a^{z_0+\delta r}(h,k)\right|
       \le C_3\, t^{-1}\langle X_r\rangle_{a,z_0}.                 \tag{3}
$$
事实上对场 $tX_{z_0}+t uY_{h'}$，$h'=h\pm k$，$|u|\le c_4$，$X_r$ 的均值作为 $u$ 的函数有非负实部。用[纵向加腿的正实部](../amplitude/transverse.md#精确的后验与两条解析界)，在场为零的位置可先正则化。由正实部及二次 Fourier 系数界，原点二阶导数绝对值至多 $C\langle X_r\rangle_{a,z_0}$，而该导数正是 $t\,\partial_{\delta=0} C_a^{z_0+\delta r}(h',h')$。极化即得 (3)。沿实线段将 $r$ 换成有号项时，右边可用绝对值。作为 $z_0$ 的函数，$\langle X_r\rangle_{a,z_0}$ 仍可在同一个纵向复邻域用正实部和 Harnack 上控到常数乘 $\langle X_r\rangle_{a,f}$，常数只需 $c_0,C_1$。具体沿 $f+z(z_0-f)$ 的一个固定细邻域用 Harnack 链即可。

故两条件二点差的原振幅律一阶范数上极限至多
$$
    C\lim_R t^{-1}\langle X_{|g-g_\epsilon|}\rangle_t
                   =C\int |g-g_\epsilon|\,p .
$$
左边若在 $g$ 的正负部分处不光滑，可用 $C_0 f(1-\eta_\epsilon)$ 作光滑上界，右边也相应改用此窗。故差趋零；高次范数用 (2) 插值。这样得到 (1) 首式对所有受控的 $g$ 成立。对有限多参数作同一邻域的正规族论证，用已经证明的实参数点收敛确定全纯极限，可保留全部导数。

## 磁化与配分

角图转角给 $t^{-1}\langle X_h\rangle_{a,F}=C_a^F(h,F)$。代入第一式及 $R(1)F=p$，即得第二式，沿 $F_z$ 的实段积分再给第三式。纵向协方差是第二式对 $F$ 的一阶导数。横向三阶以上的累积量由 (2) 的相同多圆盘估计为 $O_{L^j}(t^{2-k})$，其中 $k$ 是累积量阶数，$j$ 任意固定；这证明横向高斯矩。

例如取 $F=\delta f$，$\delta>0$ 任意固定，条件磁化除以 $t$ 始终趋于 $p$，横向二点 $C_a^{\delta f}(h,f)$ 却趋于 $\delta^{-1}\int h p$。又有
$$
                 t^{-2}\log P_a(tf)\longrightarrow G(f,f).
$$
事实上用 $0\le\log P_a(\delta tf)\le\delta\log P_a(tf)$，将 (1) 末式从 $\delta$ 积到一给上下界，再令 $\delta\downarrow0$。这些结论只改变给定振幅后的纵源。没有将给定表的原有场分布改作零场分布，也没有把场强为零放进横向逆算子的公式。
