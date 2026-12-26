# 不预设全格距极限的贯穿簇判据

**研究推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。取[母步](mother.md)的正下密度集合 $\mathcal A$，$j\in\mathcal A$，$R=2^j$。用盒单位 $a_R=\sqrt{u_R}$，$u_R=R^{-3}\sum_{Q_R}G$，$G(x)=\langle z_0\bar z_x\rangle_0$。以下不要求任一磁场子列伸缩协变、共形，亦不要求任何柱曲率先验上界。

## 单个母步

对标准柱半径 $N$，用[中面簇读数](criterion.md#中面真实横向簇的柱曲率判据)的 $S_N$，$T_N$ 为固定端角曲率，$F_A$ 是在 $S_N$ 上对按 $U_A V_A/T_N$ 取样的实际横向 FK 簇之 $|Y|$ 作平均。记 $w_N=W_N$ 为同半径立方体外全钉时的中心磁化。取
$$
      P_N=\big[\mathbb E_{uv}\min(1,F_A/a_N)\big]^{-1},\qquad
      Q_N^*=\big[\mathbb E_{uv}\min(1,F_A/w_N)\big]^{-1}.
$$
也可将 $Q_N^*$ 的分母单位换成同柱的中面磁化平均。$P_N$ 与 $Q_N^*$ 分别对应撤场和在场两种磁单位。

对任意固定 $0<c_0<C_0<\infty$ 和 $c_0 R\le N\le C_0 R$，有固定 $\delta,M>0$ 使
$$
 \boxed{\qquad
    (1+T_N)^\delta\lesssim P_N\lesssim Q_N^*
       \lesssim (1+T_N)(1+W_{\lfloor N/4\rfloor}/a_R)^M,
       \qquad
    (1+T_N)^{1/2}\lesssim Q_N^* .
 \qquad}                                                            \tag{1}
$$
取 $N=R$ 和 $8R$，分别得
$$
   Q_R^*\lesssim (1+T_R)(1+T_{R/8})^{M'},\qquad
   Q_{8R}^*\lesssim (1+T_R)^{1+M'} .                                \tag{2}
$$
因此一枚孤立的母步曲率上界已给八倍柱两种簇读数的正下界。留在原半径的反向界目前仍含一个较早半径。关于[同半径的全格距版本](clip.md)，其强处是取消较早半径。

先说明已有的方向。由普通历史、固定倍率比较及轴值的对数凸性，$a_N\asymp a_R$，且 $G(x)\asymp u_R$ 于 $|x|_\infty\asymp R$。用[母步的薄支撑估计](mother.md#结论)时保持母单位 $R$，中面 $S_N$ 的均匀概率满足它的二维球质量条件。于是[同柱上界 (5)](mother.md#对同一根柱的两个上界)适用，给
$$
           c a_R\le w_N\le C a_R(1+T_N)^\theta,\quad
           P_N\gtrsim(1+T_N)^{1/2-\theta},\quad \theta<1/2 .
$$
第一式也给 $P_N\lesssim Q_N^*$。$Q_N^*\gtrsim (1+T_N)^{1/2}$ 只用[单臂磁化 (2)](palm.md#不带加项的比较)。得到 (1) 后，对 $N=R$ 用 $W_{R/4}\le W_{R/8}$ 及上述上界，对 $N=8R$ 用 $W_{2R}\le W_R$ 及[曲率比较 (3)](../../../ising-to-o-n/work/continuity/charge-frequency.md#曲率的下跌) $T_{8R}\lesssim T_R$，即给 (2)。

## 在两个较小的普通纪录上分开两枚同号腿

记 $D=1+W_{\lfloor N/4\rfloor}/a_R$。除去 $R\le C D^{C'}$ 的情形，下面选择的半径都可取充分大。$C,C'$ 只依赖固定参数，暂留到选择完毕再定。使用[母步的双向计数与荷比幂降 (3)、(5)](../../../ising-to-o-n/work/xy-cft/recurrent/power.md#在含许多非高斯纪录的区间内支付)。写 $b_l$ 为零场二荷轴向二点的平方根，$d_l=b_l/u_l$。对于每个 $i\in\mathcal E$、$t=2^i\le R$ 都有
$$
   g_t\asymp u_t,\quad
   \max_{1\le r\le t}(r/t)^\rho b_r\lesssim b_t,\qquad
   d_R/d_t\lesssim(t/R)^\alpha                                      \tag{3}
$$
其中 $\rho\in(3-\eta,3)$，$\eta$ 为[母步 (1)](mother.md#在非高斯母尺度上从体窗传到薄支撑)的统一普通历史增益，$\alpha>0$。普通历史和二荷合格性都在 $\mathcal E$ 上成立，第三式只要求末端 $j\in\mathcal A$。此外任给 $B_0>0$ 和小常数 $c>0$，可取 $t=2^i$，$i\in\mathcal E$，满足
$$
                  c'D^{-B_1}\le t/R\le cD^{-B_0}.                   \tag{4}
$$
因为以 $j$ 结尾长 $k$ 的区间中至少有 $\beta k$ 个 $\mathcal E$ 指标。若需向前跳过 $m$ 步，检查前 $\lceil 2(m+1)/\beta\rceil$ 步即可。取 $m=\lceil\log_2(D^{B_0}/c)\rceil$，所得 $B_1,c'$ 只用预先固定的数。

先取 $s$ 满足 (4)，令 $B_0=2$，$c$ 充分小，使
$$
       s\le N/1000,\qquad W_{\lfloor N/4\rfloor}\le\epsilon\sqrt{g_s}.
$$
这里 $g_s/g_R\gtrsim R/s$，$\epsilon$ 用[三维内区二荷 (1)](reserve.md#范围)的小常数。在时间轴两端以外全钉，横向无限，得到平板。用全格在 $\{|x_1|>N\}$ 加 $t$ 倍正场、先取自由穷竭再送 $t\to\infty$ 来实现。平板磁矩支配标准柱者，因可先取同横宽的有限图加硬场，再放大横宽。平板中面磁化 $m$ 平移不变，$w_N/3\le m\le w_N$。在该面的任一点用[内区二荷 (2)](reserve.md#范围)，它只要求场在以该点为中心的 $Q_N$ 外，故
$$
           U=\langle z_x^2\rangle_{\rm slab}
                 \lesssim W_{\lfloor N/4\rfloor} b_s/\sqrt{g_s}
                 \le C D^{C_2} a_R^2 d_R .                          \tag{5}
$$
最后用了 $b_s/b_R\lesssim(R/s)^\rho$、$\sqrt{g_s}\gtrsim a_R$ 和 (4)。

再取更小的 $l$ 满足 (4)，可使 $l\le s/100$。对面内 $|x-y|_\infty\le l$，有
$$
                M_{xy}:=\langle z_x z_y\rangle_{\rm slab}
                                 \lesssim U/d_l .                    \tag{6}
$$
注意此处 $l$ 是统一的好半径，可以大于点对的真实间距。证明按[同一张平面上的点裂](same.md#在同一张平面上点裂)，核实这一步所需输入。在 $x$ 和 $y$ 距离都为 $2l$ 到 $8l$ 的一座面内方块 $E_0$ 上，对 $u=x,y$ 及 $z\in E_0$，取 $V_z^{(u)}=\langle z_u^2\bar z_z\rangle_{\rm slab}$。相隔至少 $\lambda l$ 的 $z,z'\in E_0$ 满足
$$
          c_\lambda m g_l b_l
             \le V_z^{(u)} G^h(u,z')+V_{z'}^{(u)}G^h(u,z),
$$
因为 (3) 足以直接使用[合格壳三点下界](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#结论)和同号三角，$G^h$ 为平板点积二点。右侧普通二点都至多 $C g_l+m^2\lesssim g_l$。所以固定充分小的 $\lambda$，能留下共同的 $E\subset E_0$，$|E|\gtrsim l^2$，其上两份 $V_z^{(u)}\gtrsim m b_l$。再有
$$
                  \sum_{t\in E}G(z-t)\lesssim |E| g_l ,
$$
只用当前 $l$ 的超一次普通历史，因 $2-\eta<2$。故上述点裂证明的背景一访、二访 Cauchy 给 $\sum_{z\in E} M_{uz}\lesssim U |E|/d_l$，并由 $M_{xy}\le M_{xz}+M_{yz}$ 得 (6)。平板用有限场再取硬极限即可。

由 (3)、(5)、(6) 得 $M_{xy}\lesssim a_R^2 D^{C_2}(l/R)^\alpha$。在第二次 (4) 中先取 $B_0$ 充分大，再缩小 $c$，便可使
$$
            \langle z_xz_y\rangle_{\rm cyl}
                 \le M_{xy}\le w_N^2/100
                 \qquad(x,y\in S_N,\ |x-y|_\infty\le l).             \tag{7}
$$
所有比例只含 $D$ 的固定幂，故起初排除的 $R\le C D^{C'}$ 确实只需固定常数。

## 把截断放在正关联以前

将 $S_N$ 分成直径不超过 $l$、面积可比于 $l^2$ 的方块，$f$ 为任一块的均匀概率。以 $G_0$ 表柱撤场单分量二点。由 (4) 及普通历史，
$$
          G_0(f,f)\le C g_l\le C a_R^2 D^{C_3}
                             \le C w_N^2 D^{C_3} .
$$
中面反射给 $K_h(u,f)=K_h(v,f)=m_f/2\ge w_N/6$，$u,v$ 是两端场。取 $z=C w_N D^{C_3/2}\ge w_N$，用[截断 (2)、(3)](clip.md#任意递增的簇读数)及 (7)，保留两端均值各至少 $3/4$，得
$$
    T_N\mathbb E_{uv}\min(1,F_{A,f}/z)^2
            \ge c w_N^2/z^2\ge c'D^{-C_3}.
$$
$F_{A,f}$ 指该方块的簇质量。去掉平方、将分母减到 $w_N$，按各块面积平均，再用截断的凹性即得 (1) 所缺的上界。

最后若 $R\le C D^{C'}$，不需选两个好半径。对任一中面点 $x$，取 $F_{A,x}=|Y_x|\mathbf1_{\{x\in A\}}$。有精确的单点式
$$
       T_N\mathbb E_{uv} F_{A,x}^2
        =\mathbb E\left[\Big(\sum_C U_C F_{C,x}\Big)
                         \Big(\sum_C V_C F_{C,x}\Big)\right]
        \ge m_x^2/4\gtrsim a_R^2 .
$$
因为同时含 $x$ 的两簇必定相同，不需要 (7)。两因子递增，故可用横向正关联。$a_R^2\gtrsim R^{-(2-\eta)}$，且 $0\le F_{A,x}\le1$、$w_N\le1$，所以按全中面平均即可增大 $M$ 补上这个分支。

## 任一母步子集上的尾密度

取任意 $\mathcal B\subset\mathcal A$ 和任意趋于无穷的前缀长度列 $n_k$，置
$$
 d_{\mathcal B}(V)=\inf_{L<\infty}\liminf_{k\to\infty}
    \frac1{n_k}\#\{j\le n_k:j\in\mathcal B,\ V_{2^j}>L\}.
$$
有
$$
       \boxed{\qquad
          d_{\mathcal B}(P)=d_{\mathcal B}(Q^*)=d_{\mathcal B}(T).
       \qquad}                                                      \tag{8}
$$
把各个下极限都改成上极限亦成立。由 (1) 的下界只需证明 $Q^*$ 的尾密度不超过曲率。按[曲率下跌的计数](../../../ising-to-o-n/work/continuity/charge-frequency.md#曲率的下跌)，
$$
        \sum_{j=4}^n
             \left(\log\frac{1+T_{2^{j-3}}}{1+T_{2^j}}\right)_+
                              \le C n .
$$
去掉比值大于 $B$ 的至多 $C n/\log B$ 步后，$T_R\le K$ 通过 (2) 给 $Q_R^*\le C_{K,B}$。先取前缀的上下极限，再让 $B,K$ 增大即得。不需要 $\mathcal B$ 对固定平移保持不变。若用 $N=2^h R$ 的固定倍柱，在同一个母指标 $j$ 上作 (8) 亦可，用 (1) 及 $W_{\lfloor N/4\rfloor}\le W_{N/8}$ 即可。

这里没有证明 (8) 的共同值为零，也未将 $\mathcal A$ 的正下密度升级为接近一的密度。与[全部前缀的流判据](../current/density.md#以坏步数代替压强之和)相接还须控制未选中的步，或有单步压缩到任意倍率的额外输入。
