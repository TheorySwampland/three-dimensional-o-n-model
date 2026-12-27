# 投影平面在零点附近的对数奇性只付对数幂

**研究推导，待复核。** 用[双号压强](symmetric.md)、原单元[正场 Ising 的两腿及矩阵比较](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md)与[单符号投影平方式](../../../ising-to-o-n/work/uniform-phase-diagram/center/sign.md#三平方恒等式及方差)。任意有限铁磁零场单位球面图，$N\ge3$，每点总边强和度数有上界。取目标平面 $P$，在 $P^\perp$ 中取一根隐轴 $T$，记去掉它的可见投影为 $z_i$，
$$
           t_i=|\Pi_P z_i|,\qquad r_i=\sqrt{1-|z_i|^2}=|T_i| .
$$
指定非空点集 $S$，写 $X=\sum_{i\in S}T_i$，$\Psi(h)=\log\mu e^{h X}$。

## 结论

设 $0<\epsilon<1/4$，$L=\log(e/\epsilon)$，$0<\delta\le1$。实光滑函数 $F$ 只读 $S$ 的可见表，并满足
$$
 \begin{aligned}
   |F|&\le L|S|,\\
   |\nabla_i F|&\le 1/(t_i+\epsilon),\\
   |\nabla^2 F[v,v]|&\le
           \delta^{-1}\sum_{i\in S}|v_i|^2/(t_i+\epsilon)^2 .
 \end{aligned}
$$
有只读局部上界和 $N$ 的常数 $C,c>0$，使
$$
 \boxed{\qquad
    \log\mu e^{s(F-\mu F)}
             \le C\,\Psi(C L^2 |s|/\delta),
                \qquad |s|\le c\delta/L^2 .
         \qquad}                                                    \tag{1}
$$
各假设右端的固定倍数可吸入常数。没有给隐轴加入随表变化的场，所用实场在 $S$ 上齐次。关键是在隐符号的配对图上先保留一条直达场腿，使同点二阶项能吸收奇异的投影 Hessian。

## 一张表上的两个同点系数

暂给隐轴逐点加场 $h_i\in(0,1]$。给出可见表后，$T_i=r_i\sigma_i$，按铁磁正场 Ising 取符号。按[正场标记路](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#定理)，记
$$
  m_i=E_z T_i,\qquad M_{ij}=E_z(T_iT_j)-K^\circ_{ij}.
$$
有 $0\le M_{ij}\le m_i m_j$，且 $mm^{\mathsf T}-M$ 半正定。固定其余各点的可见表，令 $r_i=r$，在第 $i$ 个符号处积分之前，将不含此点的符号配分归一为一，所余配分写 $Z(r)$。对 $0\le r\le2$，
$$
 \begin{gathered}
  1\le Z(r)\le C,\qquad
  m_i(2r)\le C m_i(r)\quad(0\le r\le1),\\
  m_i(r)\le C r^2,\qquad
  M_{ii}(r)\ge c h_i r^2 m_i(r)\ge c' h_i m_i(r)^2\quad(0\le r\le1).
                                                               \tag{2}
 \end{gathered}
$$
$r>1$ 只在辅助的符号图上使用。配分上界用入射场和边强有界。记 $H=h_i+\sum_{j\sim i}J_{ij}r_j\sigma_j$，以删去 $i$ 的符号图作平均，$Z(r)=E\cosh(rH)$，$Z(r)m_i(r)=r E\sinh(rH)$。展开成入射各项的双曲函数乘积，提出公共 $\cosh$ 后，分子剩下关于 $\tanh(r h_i),\tanh(rJ_{ij}r_j)$ 的非负系数多重仿射式，系数是非负符号矩。故倍增 $r$ 仅付固定倍数。也可见 $m_i(r)$ 随 $r$ 非降，由 Ising 比较即可。

$m_i(r)\le C r^2$ 由单点符号条件均值 $r\tanh(rH)$ 得到。$M_{ii}$ 在乘回配分后恰是两标签各连到场腿的权，见[正场标记路](../../../ising-to-o-n/work/uniform-phase-diagram/center/ghost.md#定理)。从 $m_i$ 的一条有标号外腿的配对图出发，在 $i$ 加入另一条外腿和一枚场腿，并指定二者直接配对。原来外腿的路仍然通到一枚场腿。若 $i$ 的旧腿数为 $k$，含旧外腿，则旧的单点分母为 $(k-1)!!$，新的为 $(k+1)!!$。选出新增场腿的编号抵消场阶乘之比，所以保留的这部分给
$$
          M_{ii}(r)\ \ge\ h_i r^2 m_i(r)\,E_{i,r}[(k+1)^{-1}].
$$
这里 $E_{i,r}$ 按 $m_i(r)$ 的外腿配对图归一。由于 $k$ 正好是本点 $r$ 的次数，$E_{i,r}2^k=Z(2r)m_i(2r)/(Z(r)m_i(r))\le C$，故最后的期望有固定正下界，零分母情形直接按极限。这给 (2)。

## 对数费用的局部吸收

设 $\lambda$ 相对原图乘 $\exp(\sum_i h_i T_i+s' F)$ 后归一，$|s'| L\le c_0$。给出可见表后的符号模型不受 $F$ 影响。对每个 $i\in S$ 及可见表上的光滑向量 $w_i$，
$$
 \boxed{\begin{aligned}
  \lambda \frac{m_i}{(t_i+\epsilon)^2}
                   &\le C L\,\lambda m_i,\\
  \lambda \frac{m_i^2 |w_i|^2}{(t_i+\epsilon)^2}
       &\le C L^2\, \lambda\left[h_i^{-1} M_{ii}\|\partial_i w_i\|_{\rm HS}^2
                                                    +m_i |w_i|^2\right].
 \end{aligned}}                                                    \tag{3}
$$
这里 $\partial_i$ 是全部 $z_i$ 坐标的欧氏导数。证明只需处理 $0<t_i<1/2$。把 $z_i$ 依其在 $P$ 内的方向 $e$ 和其余可见部分写成
$$
          z_i=(t e,\sqrt{1-t^2}\,v),\qquad
          r_i=R\sqrt{1-t^2},\quad R=\sqrt{1-|v|^2}.
$$
$v$ 取剩下 $N-2$ 根轴的单位方向在去掉 $T$ 后的投影，$N=3$ 时 $v$ 为空、$R=1$。固定其余可见表及 $e,v$，在这段内的未归一积分元为
$$
        t\,dt\; Z(r_i)\times\text{一份上下比一致有界的权}.
$$
确实球面先验另有 $(1-t^2)^{(N-4)/2}$，入射可见作用有界。沿曲线 $|dz_i/dt|\le2$，故 $s' F$ 的振荡至多 $C|s'| L$。常数乘子可依赖固定资料，但对各积分共同。由 (2) 及单调性，$m_i(R\sqrt{1-t^2})\asymp m_i(R)$，得首式。

为证第二式，对光滑实函数 $w$ 有
$$
 \int_0^{1/2}\frac{|w|^2}{(t+\epsilon)^2}\,t\,dt
       \le C L^2\int_0^{1/2} (|w'|^2+|w|^2)\,t\,dt .               \tag{4}
$$
取 $b=1/4$。对 $t\le b$，把 $w(t)$ 与 $[b,2b]$ 中任一点 $w(u)$ 比，得
$$
 |w(t)|^2\le 2|w(u)|^2+
           2\log(2b/t)\int_0^{2b}|w'|^2 x\,dx .
$$
在 $u$ 按 $u\,du$ 平均。在 $t$ 上积分时有
$\int_0^b[1+\log(2b/t)]t(t+\epsilon)^{-2}\,dt\le C L^2$，分 $t<\epsilon$ 和另一段即得。故 (4) 成立。乘 $m_i(R)^2$，把曲线导数换成 $2\|\partial_i w_i\|_{\rm HS}$，再用 (2) 及 $m_i^2\le m_i$，得 (3)。

## 在带势模型上使用平方式

设 $h_i=h\le1$ 于 $S$，其余先取任意至多一的正数。令
$$
              |s'|\le s,\qquad C_1 L^2 s/\delta\le h ,
$$
$C_1$ 充分大。按[非局部扰动的平方公式 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/center/transport.md#一非局部势)，新增项是
$-s'\sum_{ij} M_{ij} w_i^{\mathsf T}(\partial_i\partial_j F) w_j$。
在每份可见表上，将两份 Gram 阵 $mm^{\mathsf T}$ 和 $mm^{\mathsf T}-M$ 分开估，按 Hessian 假设，新增项绝对值不超过
$$
                 \frac{2s}{\delta}
                    \sum_{i\in S}m_i^2 |w_i|^2/(t_i+\epsilon)^2 .
$$
取期望后由 (3) 第二式，此项至多消耗平方公式中质量项 $\sum h_i m_i |w_i|^2$ 和同点项 $\sum M_{ii}\|\partial_i w_i\|_{\rm HS}^2$ 的一半。注意 (2) 的场下界正好把对角的 $m_i^2$ 换成同点系数。没有要求 Hessian 的块行绝对和。由同一像稠密性和一次分部，得到
$$
             \operatorname{Var}_\lambda F
                  \le 2\lambda\sum_{i\in S}\frac{m_i}{h}|\nabla_i F|^2
                  \le C L h^{-1}\lambda X .
$$
令 $S$ 外的场趋零，此式仍成立。

## 双号加倍

定义 $P(h,u)=\log\mu e^{hX+u(F-\mu F)}$，$Q(h,u)=P(h,u)+P(h,-u)$。由刚证的式子及凸性，
$$
         P_{uu}(h,u)\le (C L/h^2)P(2h,u)
               \qquad(|u|\le s,\ C_1L^2s/\delta\le h\le1).
$$
按[两种符号一起加倍](symmetric.md#同时保留两个符号)，
$$
           Q(h,s)\le 2\Psi(h)+C L (s/h)^2 Q(2h,s).
$$
取 $h_0=C_1 L^2 s/\delta$，可设 $h_0\le1/2$。到 $h\in[1/2,1]$ 为止，按 $\Psi(2h)\le4\Psi(h)$，归一后的递推系数至多 $1/2$。末端 $Q(h,s)\le C |S|$，而 $\Psi(h)\ge c|S|$。后者将指数展开，仅取每处偶次，奇次混合项在给出绝对值的 Ising 图上非负。所留的 $\prod_{i\in S}\cosh(h T_i)$ 按给出其余所有自旋后的单点密度下界，逐个积分至少得 $(1+c)^{|S|}$。故 $Q(0,s)\le Q(h_0,s)\le C\Psi(h_0)$，即 (1)。
