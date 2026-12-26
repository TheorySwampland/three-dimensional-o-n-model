# 少量同号场路删过后仍有正曲率的障碍

**条件推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)及[标准柱曲率界 H](../../os/vector/twist.md)。记号同[带场预删](field.md)。这里用真实的、数量有限但可随倍率增长的同号磁腿接到纵场。若[固定剂量正场检验 U](../winding/replace.md)失效，可在同一份余图上同时留下正角曲率和任意小的体窗磁化。给目标加场时不必假定这些磁腿避开目标。

## 结论

取[小接线指数](../smoothing/pin.md)的 $1/2<\gamma\le\Delta$。指定
$$
          A>3,\qquad 3-2\gamma<d<2,\qquad
             0<\sigma<d-(3-2\gamma).
$$
若 U 失效，则存在固定小数 $\eta>0$ 和 $c>0$，使下列情形可在任意充分大的整数 $N$、随后任意大的 $s$ 实现。

取在 $Q_{4s}$ 内完整、其余任意删弱的有限自由原格子图，$h$ 为 $Q_s$ 上的等强有限非负纵场。取中心 $z\in\partial Q_{2s}$，$l=\lfloor\eta s\rfloor$，
$$
           J=Q_l(z),\qquad D=Q_{8l}(z),\qquad U_D=\operatorname{unif}(D).
$$
以 $\nu_k$ 表 $k$ 枚独立取位的 $U_D$ 标签全部实际接到 $h$ 的未归一测度，用 $p$ 表抽完后的**平方**振幅。$F_k=\nu_k(1)=C_h(kU_D)$。对 $j_\lambda=\lambda\mathbf1_J$，写
$$
         T_p(J,h)=\lim_{\lambda\to\infty}
                            K_{h+j_\lambda}^p(h,j_\lambda).
$$
则有某个 $0\le k\le N^\sigma$，在 $\nu_k/F_k$ 下至少以概率 $c$ 同时成立
$$
 \boxed{\begin{aligned}
    T_p(J,h)&\ge c,\\
    m_h^p(U_D)&\le C a_s N^{-A},\\
    N_r(S)&\le N^d,\qquad
    r=\lfloor s/N\rfloor,\qquad S=\{i\in D:p_i<1\}.
 \end{aligned}}                                                     \tag{1}
$$
$N_r$ 表用半径 $r$ 的格盒覆盖所需的最少数目。最后一式还可同时令 $N$ 换为所有 $N'\in[N,s]$，放宽固定常数。$A,d,\sigma$ 均在几何比例和概率下界以前选定。对每个 $N$ 可以先把 $s$ 取到超过任一给定的有限门槛。

反之，若 U 成立，则即使让 $p$ 是任意确定的删弱表，只要 $Q_{4s}$ 内其余键仍为原强度、$N_r(S)\le C N^d$，便有
$$
     \boxed{\quad
       T_p(J,h)\le C_\eta
       \left[N^{3-\Delta+\epsilon}\frac{m_h^p(U_D)}{a_s}
                 +N^{-1}+N^{d-2\gamma-1}\right].
       \quad}                                                       \tag{2}
$$
取充分小的固定 $\epsilon>0$。故 (1) 描述的图列存在与 U 失效等价，甚至只用一档覆盖数和确定表排除它也足够。下面不假设这种排除已成立。

## 从一荷纪录选一个目标

假设 U 失效。[单根等价 (3)](../screening/single.md#单根条件)给 $M_1(s)=M_{\le s}\to\infty$ 的纪录半径。在这样的半径选图、$x\notin Q_{3s}$ 及充分大的有限等强场 $h$，使
$$
       m=m_h(x)\ge M_1(s)X/(4a_s)>0,\qquad X=G(x,F_s^{\rm out}),
       \quad F_s^{\rm out}=\operatorname{unif}(Q_{3s}).
$$
这里 $G$ 是本图撤场后的实际复二点。以 $\pi=\mu_{xh,h}$ 表从 $x$ 至 $h$ 的真实横向路。先固定 $\eta$ 充分小，取固定多个中心在 $\partial Q_{2s}$ 的 $l$ 盒覆盖该层。必有一座 $J$ 使
$$
       \pi(H_J)\ge c_\eta m,\qquad  m_J(x)\le C_\eta m ,
                                                                    \tag{3}
$$
$H_J$ 表触及 $J$。第一式用每条路过该层，第二式直接在 $J$ 用 $M_1(l)$ 及纪录性，因为三倍盒概率逐点至多 $C_\eta F_s^{\rm out}$。$D$ 及稍大邻域均完整，且 $G(x,U_D)\lesssim_\eta X$。

## 选取可能增长的阶数

给定整数 $B\ge1$，只要 $\eta$ 充分小，在 $D$ 和 $Q_s$ 之间可放 $B$ 段以 $z$ 为心、内外半径比固定为 $1:4$ 的互离环。按[硬接线的阶乘界及串联](../smoothing/ladder.md#选择中间尺度)，每段的 $j$ 次角谐波至多 $C^{j+1}/j!$。由[共同旋转](../wire.md#两张角表的共同转角)，传递 $U_D$ 的 $j$ 次幂到外面得到这 $B$ 个因子相乘，余下只须付 $|\sum_i U_D(i)z_i|^j$ 的矩。该矩在原场亦至多
$$
                       (j!)^{1/2}(C_\eta a_s)^j .
$$
确实，加入一枚共同自由点接 $h$，对绝对值的 $2j$ 次矩用复 Wick。在 $D$ 上平均的增广二点至多 $C_\eta g_s$，由[增广图二点上界 (2)](../pressure/ghost.md#增广图内的输入)或 $2K_h(i,j)+m_h(i)m_h(j)\le G_\infty(i,j)+C a_s^2$ 即得。于是
$$
         f_j=F_j/a_s^j\le C_{\eta,B}^{j+1}(j!)^{1/2-B}.
$$
选 $B$ 使 $\sigma(B-1/2)> A$，固定相应 $\eta$。令 $n=\lfloor N^\sigma\rfloor$，则 $N^{An}f_n<1$ 对所有充分大的 $N$ 一致成立。在 $0\le j\le n$ 选 $N^{Aj}f_j$ 的最大点 $k$。因 $f_0=1$，
$$
  k<n,\qquad F_k>0,\qquad
   F_{k+1}\le a_sN^{-A}F_k,\qquad
   F_{k-1}\le a_s^{-1}N^A F_k\quad(k\ge1).
                                                                    \tag{4}
$$
特别先抽 $\nu_k$ 后再给一条 $U_D$ 至 $h$ 的路，得到
$$
              E_{\nu_k/F_k} m_h^p(U_D)= F_{k+1}/F_k .
                                                                    \tag{5}
$$
该步允许每个 $N$ 及每张图另选 $k$，没有假设任一给定高荷的标度律。

## 把命中留在余图里

从 $x$ 到场的真实路径抽完后，在余图求 $F_k$，记为 $\widehat F_k$。由[同场亏损 (8)](../marked/aperture.md#取阶及其实际配对)及 (4)，
$$
      0\le\int(F_k-\widehat F_k)d\pi
               \le C_\eta kN^A(X/a_s) F_k .
$$
$k=0$ 时亏损为零。由于被积量非负，可以只在 $H_J$ 上使用。按绝对时间换序，改成先读 $\nu_k$，
$$
 \begin{aligned}
      E_{\nu_k/F_k}\mu^p_{xh,h}(H_J)
        &=F_k^{-1}\int_{H_J}\widehat F_k\,d\pi\\
        &\ge c_\eta m-C_\eta kN^A X/a_s\ge c'_\eta m .
 \end{aligned}                                                      \tag{6}
$$
最后一步对每个固定 $N$ 在充分晚的纪录上使用。对辅助路是否实际进入 $J$ 或其邻域不加任何限制。

在每一份 $p$ 上直接用[一枚活动腿的硬目标 (1)](../report/gate.md#保留一枚真标记的估计)，
$$
        \mu^p_{xh,h}(H_J)\le C T_p(J,h) m_J^p(x)
                           \le C_\eta T_p(J,h) m .
$$
这里用两端分离及 H 上盖指数因子，用 Ginibre 恢复一荷硬端后才代入 (3)。由于 $T_p(J,h)$ 自身亦有统一上界，(6) 给出概率有正下界的第一项。按 (5) 及 Markov，可同时要求 (1) 第二项。只须再证第三项的失败概率趋于零。

## 辅助路的覆盖数

对投在 $D$ 的起点 $u$，用半径 $r'$、步长 $r'$ 的格网覆盖 $D$，令 $L_{r'}$ 为一条 $u\to h$ 的实际路径碰到的网格盒数，$M=s/r'$。对每个固定整数 $b\ge1$，
$$
          \int L_{r'}^b d\mu_{uh,h}\le C_{b,\eta}
                                a_s M^{b(3-2\gamma)}.              \tag{7}
$$
说明端点支在取样区内时的用法。离 $u$ 不到 $C r'$ 的盒只有固定多个，按总量 $m_h(u)\lesssim a_s$。余下按距 $u$ 在 $L,2L$ 之间分二进档。由[首次到达场点](../pressure/ghost.md#在共同自由点停下)放大到增广图整桥，再由[单路覆盖数 (8)](../aperture/factorial.md#多尺度目标)在本档操作，起点 $u$ 的普通一臂可付 $a_L$，另一端取一。故本档 $b$ 次矩至多 $C_b a_L (L/r')^{b(3-2\gamma)}$。因为 $a_L/a_s\le C(s/L)^{\Delta+\epsilon}$ 且 $\Delta+\epsilon<3-2\gamma$，以 $L^b$ 三角求和即得 (7)。也可在每档直接对[多盒访问](../report/route.md)的生成树逐叶求和。

在 $\nu_k$ 中先读指定一条，其余各路的质量由 $F_{k-1}$ 上盖。$k>0$ 时若合计超过 $M^d$，必有一条的计数超过 $M^d/k$。用 (4)、(7) 得
$$
 \Pr_{\nu_k/F_k}\{N_{r'}(S)>M^d\}
        \le C_{b,\eta} k^{b+1} N^A M^{-b(d-3+2\gamma)} .
$$
$k=0$ 时 $S$ 空。取 $b$ 充分大，因 $k\le N^\sigma$，可在所有 $N\le M\le s$ 的二进档求和得到 $o(1)$。$r'=\lfloor s/N\rfloor$ 时 $M\asymp N$，把门槛直接改为 $N^d$ 只改常数。用相邻档覆盖即得 (1) 及多档版。

## 固定剂量下排除这些余图

给定任意满足 (2) 所述覆盖条件的 $p$，先在 $J$ 上加有限场 $j=j_\lambda$。在 $Q_{6l}(z)\setminus Q_{2l}(z)$ 加场 $w=H_r\mathbf1_{Q_{6l}(z)\setminus Q_{2l}(z)}$，$H_r=1/(r^3a_r)$。按[相位曲率的两组比较](../../lee/phase/rayleigh.md#标签相位与重定向)，
$$
    K^p_{h+j}(h,j)\le K^p_{h+j+w}(h,j)+K^p_{h+j+w}(h,w)
         \le K^p_{h+j+w}(h,j)+C_\eta N^{3-\Delta+\epsilon}
                                               m_h^p(U_D)/a_s .
                                                                    \tag{8}
$$
第一步将新场与 $j$ 并成一组，第二步逐路撤去 $j,w$，用 $w_i\le C_\eta N^{3-\Delta+\epsilon}U_D(i)/a_s$ 及 Ward。这里不用三标签横核对振幅单调。

假设 U。按[逐窗加场 (5)–(7)](../screening/layer.md#在一层内逐窗加场)在半径 $3l$ 至 $5l$ 之间选 $\gtrsim_\eta N$ 层。只对所需固定倍大盒仍完整的目标加该文剂量，最后所得新增场逐点不超过 $w$。由于 $\sup_r\Lambda_L(r)<\infty$，每座完整目标上的实际命中质量在最后的 $h+j+w$ 路下仍至多为固定倍该步的横核下降。所有下降量合计至多 $C$，因最初 $K^p_{h+j}(h,j)$ 由 H 上盖。

每一座不完整目标都在原来 $S$ 的一个固定倍 $r$ 邻域。所用大盒均在 $D$，由覆盖数及格网重数，这样的目标总数至多 $C N^d$。对每座只用[两枚辅助角的单盒访问 (4)](../report/terminal.md#实际贯穿同时到过的各小盒)，在 $h+j+w$ 下其命中质量至多 $C_\eta N^{-2\gamma}$。于是以每路至少碰到所选各层一座目标求和，
$$
           c_\eta N K^p_{h+j+w}(h,j)\le C+C_\eta N^{d-2\gamma}.
$$
在 (8) 代入再送 $\lambda\to\infty$，得 (2)。

因此若 U 失效，(1) 中的剩余正曲率甚至在加上整个 $w$ 后仍有正常数下界，反例在 $D$ 内的损伤却只来自 $N^\sigma$ 条实际场路。在没有 U 时，上节逐窗加场只能给 $C\Lambda_L(r)$ 的总费用，仍不足以从 (1) 的前三项直接推出矛盾。
