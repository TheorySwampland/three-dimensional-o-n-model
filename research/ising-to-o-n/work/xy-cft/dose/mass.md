# 实际轴向质量与同一剂量的磁谱底

**原格研究推导，待复核。** 用[齐次升温](whole.md#共同极限)的 $Q,b_R(t_R),\Phi_t,G_t$。本页把[实际温度 T45](../../../../particle-vortex-duality/work/crossover/wider.md)的共形全列前提换成已得的单聚点输入。只有同一 $Q$ 的尺度律进入质量幂律。

## 结论

存在 $M_Q\in[0,\infty)$，令 $\mu_Q(t)=M_Q t^{1/y}$，则 $t_R\ge0$、$t_R\to t$ 时
$$
 \boxed{\begin{aligned}
   Rm_{\rm ax}(b_R(t_R))&\longrightarrow\mu_Q(t)=M_{\Phi_t},\\
   M_{j_t,\parallel}&=M_{j_t,\perp}=2\mu_Q(t),\\
   c_L(1+x)^{-2} e^{-\mu_Q(t)x}
                  &\le G_t(xe_1)
                      \le G_t(e_1)e^{-\mu_Q(t)(x-1)}
                         \qquad(x\ge1,\ 0\le t\le L).
 \end{aligned}}                                                     \tag{1}
$$
$M_{\Phi_t}$ 是可见单磁谱的下端，两个流量读法为法向与切向的互离二点谱底。这里未断言谱底有原子。特别 $\chi_t=\int_{\mathbb R^3}G_t(x)\,d^3x$ 在 $t>0$ 有限当且仅当 $M_Q>0$。

## 一次整格检验

令 $A=Q_r,\ B=\partial Q_{8r}$，均在格上。$F_{b,r}(w)$ 是齐次逆温 $b$ 加非负第一色场 $w$ 后，$A,B$ 同时全钉零角的 Haar 密度除以两密度之积所得比值的对数。
给任意 $\epsilon>0$，固定某个有限 $H$，对充分大的 $r$ 都有
$$
    \operatorname{supp}w\subset Q_{6r}\setminus Q_{2r},
        \qquad 0\le w_i\le H/(r^3 v_r),\qquad
                        F_{\beta_c,r}(w)\le\epsilon .              \tag{2}
$$
确实在[固定剂量环压强 (1)](../twoleg/annulus.md#结论)取自然长度 $\lfloor r/D\rfloor$，$D$ 固定充分大。其场强按[两端尺度](../aperture/kernel.md#两阶接线)满足所列上界。再按[内外接回 (4)](../winding/replace.md#环内换一次)从带孔自由环换成整格。这里取小量不需要单盒恢复，也不用原流的投影判别。

对 $b=b_R(t_R)$、$0\le t_R\le L$，取 $r=\lfloor\rho R\rfloor$。有
$$
      F_{b,r}(w)-F_{\beta_c,r}(w)
          \le C D_1^{-\gamma}
                     +C_{D_1,H,L}\rho^{3-a}
                          \qquad(D_1\gg1).                          \tag{3}
$$
沿用[硬端比较 (3)–(4)](../../../../particle-vortex-duality/work/crossover/wider.md#不微分整张热背景的硬端比较)，给出完整的换元。先以有限非负纵场代两硬端。用[有远场的局部增量 (1)](../../../../particle-vortex-duality/work/thermal/increment.md#先加正项)将升温截到半径 $D_1 r$，对加 $A$ 时带或不带 $B$ 分别使用，代价是第一项。在 $r$ 单位中写成紧支表 $f=-t_R T_r/T_R$，其模至多 $C L\rho^{3-a}$。

按直径 $r/4$ 小片把 $-f$ 分成非负 $h$，每片取离它至少 $r$ 的一端 $E=A$ 或 $B$。$D_E$ 表加入该端场的增量。对 $0\le u\le1$，在加 $w$ 的实际图 $J=\beta_c+uf/T_r$ 上，
$$
        -D_A D_B\langle S_r(h)\rangle
          \le D_E\langle S_r(h)\rangle
          \le C_{D_1,H,L}\|h\|_\infty .
$$
左式由 Ginibre。未加 $E$ 的期望为 $B_r'(uf;h)+O(\|h\|_\infty)$，用[实分母和局部复域](table.md#直接用体元余量取得实分母)。加 $E$ 后，先将 $uf$ 只留在 $h$ 的 $r/4$ 邻域，记 $f'$，所读均值只增。现在 $f',h,w$ 都与 $E$ 保持固定倍率余量，故可在这份远纵场下用同一估计，得上盖 $B_r'(f';h)+O(\|h\|_\infty)$。两份真空减项差按同处的 (5) 有界于 $C_{D_1,L}\|h\|_\infty$。对各片求和即控制混合压强对 $u$ 的导数，积分并送有限场至硬端，给出 (3)。

故先按[质量上界 (2)](whole.md#进入硬端估计前的质量上界)取 $C_0\ge Rm$，$m=m_{\rm ax}(b)$。由 $C_0$ 决定门槛，依次取 (2) 的 $\epsilon,H$、(3) 的 $D_1$ 和 $\rho$，可令 $F_{b,r}(w)$ 小于门槛。此时 $r\asymp R$，$\sum_i w_i\le C H/v_r$。

## 保留原格指数

按[实际温度的一次检验](../../../../particle-vortex-duality/work/separation/full.md#只测实际温度的一次整格压强)，任意充分小的门槛同时给出 $m>0$ 时的整层原子下界 $a(b)\ge c_H r^2 v_r^2$ 以及所有 $m$ 下的单腿替换。为明确距离的幂，写 $g_n=G_b(ne_1)$ 是**格上**点积，时间相距 $n$ 时，令 $U_n$ 为 $Q_r$ 钉正到一枚普通点的最大纵磁化除以 $v_r$，$V_n$ 是两只 $Q_r$ 接成两根的最大点积。两者均对横向位移取上确界。对 $n\ge16r$ 有共同上界，前者用全正一臂，后者用一。对 $n\ge300r$，[两步替换 (7)](../../../../particle-vortex-duality/work/separation/wall.md#任意距离的下界)给
$$
 \begin{aligned}
      U_n&\le C H\,\mathcal S(g/v_r^2)(n)+\eta\,\mathcal S U(n),\\
      V_n&\le C H\,\mathcal S U(n)+\eta\,\mathcal S V(n),
      &\mathcal S f(n)&=\max_{|j-n|\le200r}f(j).
 \end{aligned}
$$
$\eta$ 随上述门槛可任意小。第二次用单腿替换时外端可接一枚共同自由角，因在 $B$ 钉正后内部不变，未钉正时加远星边只增加 $A$ 全正的密度。

取 $B_0=C_0+2$，$C_1$ 充分大。对数凸的非增序列
$$
            P_n=\max\{g_n/(C_1v_r^2),\,e^{-B_0(n/r-16)}\}
                          \quad(n\ge16r)
$$
满足 $P_{16r}=1$，$\mathcal S P\le e^{200B_0}P$。选 $\eta e^{200B_0}<1/2$，按所引文 (8) 对超过常数倍上盖的正部取上确界，先后得 $U_n\le C H P_n,\ V_n\le C H^2 P_n$。另一方面，[两只小盒的接线下界 (1)](../../../../particle-vortex-duality/work/separation/wire-pole.md)直接给 $V_n\ge c(r/n)^2e^{-mn}$。当 $n/r$ 大时辅助指数比后者小任意固定倍，有界段再用 $g_n$ 单调性。故
$$
             G_b(ne_1)\ge c_L v_R^2 (1+n/R)^{-2}e^{-mn}
                                                  \quad(n\ge R).   \tag{4}
$$

沿任意 $Rm\to\mu$ 的进一步子列，(4) 给 (1) 末行下界，原格轴向正转移从 $R$ 起给上界。故 $\mu$ 等于该二点的 Laplace 谱底，唯一且只依赖 $Q,t$。再按[伸缩 (1)](whole.md#缩放和临界处的区分)对同一 $b$ 用 $S=\lfloor\lambda R\rfloor$ 重算，使 $\mu_Q(t\lambda^y)=\lambda\mu_Q(t)$。临界为零。两种流谱底由[真实角流阈值 (1)](../../../../particle-vortex-duality/work/thermal/edge.md#下界与辅助场)给出，此定理只需临界柱界、原格缩放质量的收敛及互离两点极限。最后用 (1) 的两界及临界二点的局部可积性得磁化率的二分。
