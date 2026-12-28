# 两个固定半径之间的差只需完整能带的齐次部分

**原格推导，待复核。** C129 用 [C128](distance.md#分解) 的 $Z_s$ 及权表。记 $z_h(s)=\lambda_{h,s}Z_s$，读到 [C126](leg.md#参数和两种余量) 的主截止 $H$，$f_A(s)=\lambda_{3,s}(s^3A_0)$，$g(s)=f_A(s)^{\otimes2}$，$D_s=T_3(s,\ell)^{\otimes2}$。这一页的 $D_s$ 仅指二重换算，后面恢复为磁模板的图。$z_3(s)$ 正是 [C123 (6)](remnant.md#全三次层的壳差) 的 $\widetilde e(t(s))$。以 $G^\circ_S$ 记将 $G_S$ 所有磁标记换为实际 $W_\Delta(S)$ 后的词，$g^\circ_S=P G^\circ_S$。$\mathfrak R^\circ$ 同样作这一替换。$p$ 为起始格胞的原格边长，$\tau^*$ 表原格平移及多线性插值。

## 结论

有 $h\ne3$ 的固定有界矩阵 $J_h$，可依 $d$，所有采样点保持不变。设
$$
     c_h(s)=
       \begin{cases}
         z_h(s)-J_hg(s),&h\ne3,\\
         z_3(s),& h=3.
       \end{cases}
$$
令
$$
 \begin{aligned}
   B_S(G,y)&=\psi(Sy/R_+)
             \left(1-\sum_i\chi\big(S(y-x_i)/R_-\big)\right),\\
   L_{h,S}c&=\mathfrak R^\circ_S G\left[
             \int B_S(G,y)\,\tau^*_{p S y}W_h(S)c\,d^3y\right].
 \end{aligned}
$$
第二式的参考二点处使用 $B_S(G_2,y)$。则有与固定 $n$ 无关的数 $C'_G$，使
$$
 \boxed{\qquad
       D_{k+n}\equiv \sum_{0<h\le H} L_{h,S} c_h(S)
                               + a^2 C'_G+o(a^2).
          \qquad}                                                  \tag{1}
$$
真空行 $L_{0,S}=0$。积分仅在与磁点互离处使用原始列。

## 共同内球

先处理 C128 表 (1) 的最内球。以该磁点为中心，设
$$
             Y=R_-^{-3}\sum_v \chi(v/R_-)M_{R_-}\,\tau_v Z_{R_-}.
$$
它不依 $n$。在固定倍 $R_-$ 壁上 $m(Y)\le C d^{\gamma-\epsilon}$，由 [C126 (3)](leg.md#第一层的单次相碰) 给一次项，二次项只用 [C123 (1)](remnant.md#指定位置的壁费用) 乘粗模 $C R_-^{\Delta+\delta}$ 和计数 $C R_-^6$。均值相减所涉及的 $M$ 以外的纯权期望对于每个点相同，在 $\mathfrak R_S$ 中准确取消。

将 $Y$ 乘 $M_S/M_{R_-}$ 的归一标量读作原词该端，送至 $S$ 的固定比例壁。按整带至 $H'$，余项至多 $C(R_-/S)^{H'-2}d^{\gamma-\epsilon}=O_\star$。各奇层 $h$ 的标签为
$$
    (R_-/S)^{h-\Delta}\,
       \frac{T_h(R_-,\log(S/R_-))}
            {T_\Delta(R_-,\log(S/R_-))}\,\lambda_{h,R_-}Y .         \tag{2}
$$
$h=\Delta$ 时，换算商为一，标签按每色是同一个标量。与其余腿配对时将 $W_\Delta(S)$ 换回 $M_S$，按 C126 (1) 的误差乘 $d^{\gamma-\epsilon}$ 为 $O_\star$，故在 $\mathfrak R_S$ 下这份首项取消。$h>\Delta$ 时先换到 $R$，到达系数仍为 $O(d^{\gamma-\epsilon})$，再乘 $n$ 步的换算。在配对的磁词和 $g_S,g_{2,S}$ 中将所有标记换为实际首层，用 [C127 (2) 的冻结](border.md#不读内端的固定外测) 将各固定几何及最后 $n$ 步的矩阵指数冻结到 $R$。余下矩阵趋于 $b^{\Delta-h}1$，故均可消去。

## 局部壳的有限带

在每段非内球的单位 $s=s_j$ 作 [C118 (2)–(4)](nested.md#不碰磁点的一对) 的读法。为明确精度，令
$$
 \begin{aligned}
   \mathcal G_s(u\otimes v)&=\frac12\int
         (\theta(y/b)-\theta(y))\,
                  W_3(s)u\,\tau^*_{p s y}W_3(s)v\,d^3 y,\\
   A_h(s)&=b^{3-h}T_h(s,\ell),\qquad
        N_h(s)=-b^3\lambda_{h,bs}\mathcal G_s .
 \end{aligned}
$$
$N_h$ 与各固定步 $T_h$ 在相邻时刻的差至多 $C d^{\gamma+\eta/2}$，由固定分离点词的[实际投影行](../extended/terminal.md#带投影的全纯读数)和[真实有界步换算](../extended/moving.md#结论)。由 C123 和 [C126 (1)](leg.md#一份固定有限柱)，有
$$
 \begin{aligned}
       g(bs)&=D_sg(s),\\
       z_h(bs)&=A_h(s)z_h(s)+N_h(s)g(s)+O(d^{2\gamma+2\kappa}),\\
       Z_s&=\sum_{h\le H} W_h(s)z_h(s)+\mathcal U_s g(s)
                                      +O_m(d^{2\gamma+2\kappa}) .
 \end{aligned}                                                       \tag{3}
$$
这里 $m$ 可在任何足够包住 $\theta$ 的固定比例壁读取。说明最后一行的余量。以 $Q^\lambda$ 表扣至 $H$ 的共同末壁投影补，令 $j_0=\lfloor\alpha L/(12\ell)\rfloor$，取
$$
       \mathcal U_s=-\sum_{i=1}^{j_0} b^{3i}
              Q^\lambda \mathcal G_{s b^{-i}}\,
                                T_3(s,-i\ell)^{\otimes2}.
$$
将两枚 $s^3 A$ 换为 $W_3(s) f_A(s)$ 的误差为 $O_m(d^{2\gamma+3\kappa})$，在固定分离壳中 Riemann 和额外付 $C d^{2\gamma-o(1)}s^{-1}$。在更早的 $s b^{-i}$ 仍可按 [C115 (2)](shell.md#单枚的整份系数) 的单枚证明取这份精度，只须把最小初端 $s b^{-j_0}$ 预留在 $d^{-\alpha/2}$ 以上。这里一次项 $X_s$ 用 $r_0$，壳源用 $A$，故 $g(bs)=D_sg(s)$ 仍准确成立。原始投影 $Q^\lambda$ 与换单位相容，按[整带高余项](../extended/small.md#一组真一阶很小的初端制备) 传播 $i$ 步后有 $C b^{-(H-1)i}$ 的上盖。高截止可选在距最大保留层小于一的谱隙内。初项按 $d^{\gamma-10\alpha}$、中间误差按几何和均足够。这里 $b$ 本身无需满足高带一步收缩，整带估计先取足够大整步，按最后固定倍率补齐。$\mathcal U_s$ 费用有共同界且尾一致几何可和。任一固定数目的前项与其余分离点的配对有基点极限，由点词和固定带的行收敛。

在 $R$ 取
$$
      J_h D_R-A_h(R) J_h=N_h(R)\qquad(h\ne3).
$$
左右两个对角矩阵的极限分别为一和 $b^{3-h}1$，故解存在且有共同界并收敛。$|j|\le K+O(1)$ 时
$$
 \begin{aligned}
    z_h(s_j)
       &= b^{(3-h)j} T_h(S,j\ell)c_h(S)+J_hg(s_j)
                            +O(d^{2\gamma+\kappa}) \qquad(h\ne3),\\
    z_3(s_j)&=T_3(S,j\ell)c_3(S)+e_j,\\
    |e_j|&\le C a^2(1+|j|) b^{\delta |j|/2},\qquad
       \lim e_j/a^2=-2\pi j\ell\,\mathcal C(v_*,v_*)
                                  \quad(j\text{ 固定}).
 \end{aligned}                                                       \tag{4}
$$
第一行逐步代 (3)，$J_h$ 的方程在任一所用时刻有 $O(Ld^{\gamma+\eta/2})$ 的系数误差，再乘 $|g(s_j)|\le C a^2 b^{\delta |j|/5}$。从 $S$ 向两端迭代最多付 $C(1+K)b^{(H+4)(K+|n|)}$，按 $\lambda$ 的选择仍有余量。第二行用三次标签准确换算定义 $e_j$，将 (3) 的源按步相加，$T_3$ 两向均可用 $b^{\delta/10}$ 的步界。固定 $j$ 的极限即 C123 (6)。这里没有冻结三次层中大于二阶的齐次系数。

## 其余二次项在各段可和

在 (3)–(4) 中，除每一层的第一项外，所余局部插入为
$$
        B_j=\mathcal U_{s_j} g(s_j)
          +\sum_{h\ne3}W_h(s_j)J_hg(s_j)+W_3(s_j)e_j .
$$
它在与本段其它点有固定余量的壁有 $m\le C a^2(1+|j|) b^{\delta |j|/2}$。固定 $j$ 时，各点词读 $B_j/a^2$ 有与 $n$ 无关的极限。确实还原 $\mathcal U$ 的固定前项后只剩固定分离点词、整带投影和归一系数，几何尾一致。对于外环，$\mathfrak D_S$ 中居中的词送到该段时先多得 $C b^{-8\delta j}$。对于内环，配一枚 $M_S$ 后按 [C128 的同点消去](distance.md#同一磁点附近的两枚)，纯权均值与奇首层相消至 $O_\star$，其它奇层多得 $C b^{-7\delta |j|}$。这里仅须 $B_j$ 有壁界，并与磁腿有本段固定余量，因先同时切两张壁，再对合并后的簇作谱展开。内环使用 $M_S$ 时换到本环只付 $C b^{(\Delta+\delta)|j|}$，由其余层的 $\Delta+8\delta$ 支付。每段有 $O(s_j^3)$ 个位置，前因子 $s_j^{-3}$ 正好消去。故本节总和为与 $n$ 无关的一份常数乘 $a^2$ 加 $o(a^2)$。各固定段 Riemann 和在 $\mathcal U$ 的有限前项上取极限即可。以上插入都在原格对称部，$\Delta$ 层矩阵按内部翻号及交换为标量。式 (3)–(4) 所略的误差，乘 $C d^{-C_{H,N_0}\lambda}$ 和 $O(L)$ 后仍为 $O_\star$。

## 还原齐次项的格胞体积

按准确换算，第一项在每一段都有
$$
         s_j^{-3} W_h(s_j)b^{(3-h)j}T_h(S,j\ell)c_h(S)
                            =S^{-3} W_h(S)c_h(S).
$$
连同 $g_S/g_{2,S}$ 将各份实际 $M_S$ 改为 $W_\Delta(S)$。在内环最近的一腿先按 $s_j$ 单位作替换，误差至多 $C b^{(\Delta+\delta)|j|}d^{\gamma+4\kappa}$，其余用固定壁。$|c_h(S)|\le C d^{\gamma-\epsilon}$，由 [C123](remnant.md#同方向)、[C115](shell.md#单枚的整份系数) 和 $m(Z_S-X_S)\le d^{2\gamma-10\alpha}$。即使连同标签变换和所有权的体积最多多付 $C d^{-C_{H,N_0}\lambda}$，总误差仍为 $O_\star$。

最后须把一枚齐次项的字母格求和改成积分。只用一阶位置误差会不够。以下给出高次比较。每段用本段尺度 $s=s_j$ 和格点中心为单位。以 $f(k)$ 记已经乘上光滑权及 $c_h(S)$ 的原格标量读数，原格指标 $k\in\mathbb Z^3$，把主因子改作 $s^{-3}$ 时相应补入相对体积。位置在半宽 $Cps$ 的盒内，参考二点分别计算。任给固定 $q>3$，各轴逐格差有
$$
     \|\nabla_i^q f\|_\infty\le
          C_q d^{\gamma-\epsilon-C_{H,N_0}\lambda}(p s)^{-q}.
$$
由[任意固定阶格差](../extended/small.md) 的末段，将 $W_h$ 放在本段固定余量小壁上，权的导数在此单位有固定界。$\lambda$ 可在 $q$ 后固定。对 $s^{-3}\sum_{k\in p\mathbb Z^3}f(k)$ 与 $(ps)^{-3}\sum_k f(k)$ 之差作有限 Fourier 展开。频率 $l/p$ 的 $l$ 在中心剩余系中且非零。在 $|l_i|=|l|_\infty$ 的轴求 $q$ 次差，代价至多 $C(p/|l|_\infty)^q$，于是所有非零频率总和至多
$$
                  C_q d^{\gamma-\epsilon-C_{H,N_0}\lambda}s^{-q}.
$$
取 $q>10(\gamma+2)/\alpha$ 即足够。细原格和与多线性插值积分只损 $O((ps)^{-1})$ 乘相同固定幂上盖，原格格距可小于 $d$ 的任意预定幂。相加时 [C128 (1)](distance.md#分解) 的权表除内球外恰得 $B_S(G,y)$。因此全部齐次项正为 (1) 的各行到 $O_\star$。
