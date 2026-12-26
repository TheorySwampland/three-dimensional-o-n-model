# 任意弱窗的三次比较与入口势的局部上界

**研究推导，待复核。** 将[单点双臂比较](../spur/barrier.md#单点时的下界)换成两份任意非负窗上的直和。得到一条每个当前余图上都成立的比较，窗可以在看到图和前缀以后选择。在[额外首根与可见入口](../onset/atom.md)的极限上，它还限制了入口势在所有小球上的平均。

## 有限图

任意有限铁磁球面图、零场、固定整数 $N\ge2$。取 $X=\sqrt2s$，$z=(X^1+\mathrm i X^2)/\sqrt2$，已含各点实际半径。写 $V(v,f)=\langle X^1_v X^1_f\rangle=\langle z_v\bar z_f\rangle$。任取非负 $v,f,i$，其中 $V(i,f)>0$，读一条 $i\to f$ 的普通桥，以质量归一，末图二点为 $V_*$。有
$$
       \boxed{\qquad
           V(v,f)^3\le 8 V(v,v)V(f,f)
                                 \mathbb E_{if} V_*(v,f).
                   \qquad}                                         \tag{1}
$$
允许 $i,v$ 是窗，$v$ 不必由 $f$ 控制。不要求首根上冲。

记 $W_v=V(v,f)$，
$B(v,w)=\langle z_v z_w\bar z_f^2\rangle/2$，
$M(v)=\mathbb E_{if} V_*(v,f)$。$B(i,v)=W_i M(v)$，因为两条桥的终窗相同。由[同号二腿的半正定型](../traceaxis/active.md#一访的矩阵)，$WW^\top-B$ 半正定，且 $B(i,i)\ge0$。
所以
$$
   (W_v-M(v))^2\le W_v^2-B(v,v),\qquad
                   B(v,v)\le 2 W_v M(v).
$$

给定前两根实轴的平方振幅，令 $C_a$ 表条件角图的物理平衡荷表。取四枚格点标签 $x,u,y,w$，[双角 Gram 式](../../infrared/sharpness/flow.md#平方恒等式)给出
$$
       C_a(x-y)C_a(u-w)
          \le \sqrt{C_a(x+u-y-w)C_a(x-u-y+w)} .
$$
同点反号腿的实际半径因子仍保留。对 $v_xv_u f_y f_w$ 求和并平均振幅，左边至少为 $W_v^2$。右边用 Cauchy，得到
$$
       W_v^4\le 2 B(v,v)\,\langle |z_v|^2|z_f|^2\rangle
                 \le 4 B(v,v)V(v,v)V(f,f).
$$
末步再用一次 Cauchy 及 $B(v,v)\le W_v^2$ 取两窗相同的特例。合并得 (1)。

用 $\mathcal C_f(v)=V(v,f)/\sqrt{V(v,v)V(f,f)}$ 记两窗的相关系数，分母为正时还有
$$
      \frac{\mathbb E_{if} V_*(v,f)}{V(v,f)}
                       \ge 1-\sqrt{1-\mathcal C_f(v)^2/4} .
$$
这里左侧要求 $V(v,f)>0$。在前缀上可同时使用以上各式，不需要通过格点计数作并集。

## 微观终端集合

用[总变差对齐](align.md)的假设及记号。对任意 $0\le v\le f$，$V_{q_t}(v,v)\le P_t(v)$，由 (1)
$$
            P_t(v)^2\le 8 P_t(f)\,M_t(v).
$$
因此在 $a_t\ge\delta>0$ 时，依概率有
$$
        L_t(v)\le C_{N,\delta}\sqrt{M_t(v)}+o_{\mathbb P}(1)         \tag{2}
$$
同时对全部前缀及全部终端子集成立。$L_t$ 是真实终端预报，$M_t$ 是整桥末图上另两枚 $f$ 磁腿中一枚的位置预报，未除以该表质量。(2) 在原格点层面保留任意事件。

## 真实入口

在[入口能量 (1)](../onset/atom.md#记录与条件能量)的三维临界球面模型、偶周期热力学极限、W 和同一共同子列上，记 $g$ 为开正侧终窗，$d$ 为它在真首达处的未归一方差上冲，$\nu=\nu_\omega$ 为该文记录的入口测度。令 $p_v=G*v$。在 $\{d>0\}$ 几乎每份报告上，任意非负光滑紧支于开正侧的 $v$ 都有
$$
 \boxed{\quad
    \left(G(v,g)+d\int p_v\,d\nu\right)^3
       \le 8(1+2/N)^2\,G(g,g)G(v,v)G(v,g).
           \quad}                                                   \tag{3}
$$

确实，取支配 $v,g$ 的 $l=v+g$，在 $l$ 试验下对[秩一方向 (1)、(3)](../spur/direction.md#结论)使用入口文的换窗，恢复未归一单位。在 $g$ 下，可把报告增广到有
$$
 \begin{aligned}
    V_q(v,g)&\longrightarrow G(v,g)+d\int p_v\,d\nu ,\\
    \limsup V_q(v,v)&\le (1+2/N)G(v,v),\\
    \limsup V_q(g,g)&\le (1+2/N)G(g,g)
 \end{aligned}
$$
的联合极限，所写上极限为对一切聚点的限制。另一方面，在 $g$ 试验上按[弱腿末图恢复 (1)](../unmarked/extra/weak.md#结论)，
$V_*(v,g)\to G(v,g)$ 于一次范数。这次也可先用 $l$ 作包络，因 $g$ 桥权由 $l$ 桥权支配，两窗总响应均有正下界。对真首达的当前记录取条件平均，仍有同一收敛。取限于 (1) 即得 (3)，若撤去增广记录用 Jensen。可数稠密窗及紧支一致逼近给出同时结论。

## 球量与分布函数

记 $\overline G(r)=r^{-3}\int_{|x|\le r}G(x)\,dx$。在以上报告上任取闭正侧的 $c$，有
$$
     d\,\nu(B_r(c))\lesssim_g \overline G(r)^{-2/3}.                \tag{4}
$$
确实，取 $v=r^{-3}\mathbf1_{B_{2r}(c)\cap H}$，$H$ 为开正侧。可由非负光滑窗递增逼近。则 $G(v,g)\lesssim_g1$，$G(v,v)\lesssim\overline G(r)$，且 $p_v(z)\ge \overline G(r)/2$ 于闭正侧内的 $B_r(c)$。最后一步用 $z$ 处半径 $r$ 的正向半球。代入 (3) 即得，不需要核的倍增性。

另对任一正侧有界可测集 $E$，$|E|=r^3>0$，取 $v=\mathbf1_E/|E|$，有
$$
     \frac d{|E|}\int_E (G*\nu)(x)\,dx
                          \lesssim_g\overline G(r)^{1/3}.            \tag{5}
$$
确实平移到任一点，$E$ 上的核积分均不大于等体积球上的积分，故 $G(v,v)\lesssim\overline G(r)$。逼近一般集合时可先取开集从内作光滑逼近，再用开外逼近。若 $G(x)\lesssim |x|^{-\rho}$ 于小球，$0<\rho<3$，则 $d(G*\nu)$ 在正侧局部属弱 $L^{9/\rho}$，直接取上水平集得出。
