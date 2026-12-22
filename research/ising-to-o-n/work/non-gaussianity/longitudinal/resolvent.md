# 有号纵场的负轴方程与指定终窗

**研究推导，待复核。** 取[有号换端](signed.md)的 W、$N\ge3$、$1<\rho<3/2$ 的可积纪录及共同子列。现在直接在任意**固定**非负光滑紧支势上计算，无须先证明实际时间矩确定分布。纵源 $tX_f$ 允许实光滑紧支 $f$，不要求 $G(f,f)=1$。以下场强 $t>0$，$p_f=G*f$，$X,Y,Z$ 含 $\sqrt2$，$Y,Z$ 两轴与纵场正交。

## 旋转两条横轴

记 $D_{YZ}(v)=\sum_i v_R(i)Y_iZ_i$，$v_R(i)=v(i/R)/m_R$，$m_R=R^3 b_R$。在当前平方半径 $q$ 上，施加[单轴删圈](../twoplane/tilt.md#横向分量逐点不动)，只在 $Y$ 轴加势 $v_R$。记所得随机图和物理自旋的联合期望为 $\mathcal E_v^q$。新图物理指数中有
$$
                 tX_f-\tfrac12\sum_i v_R(i)Y_i^2 .
$$
$X,Z$ 的联合律完全不动。给另一实光滑紧支窗 $\phi$，令
$$
       H_Z=t^{-1}D_{XZ}(\phi)-\alpha Z_{p_f\phi},\qquad
       H_Y=t^{-1}D_{XY}(\phi)-\alpha Y_{p_f\phi}.
$$
在每一张新图中作 $\delta Y=Z,\ \delta Z=-Y$ 的共同旋转，在 $Y_g H_Z$ 上积分分部，恰得
$$
       \boxed{\quad \mathcal E_v^q[Y_g H_Y]
        = \mathcal E_0^q[Z_g H_Z]
                        -\mathcal E_v^q[Y_g D_{YZ}(v) H_Z].\quad}   \tag{1}
$$
只转动删圈之后的物理自旋。该式也可以看作[中间多一枚切口](../steep/split.md#在最后一段借纵色)的公式与整段无势公式相减。

令 $\mu^{q,t}_{gh}$ 为带原纵场、不加二次势的普通桥，不连到纵源。对实端窗按系数线性延拓。写 $s,I_s$ 为定标时间和位置，$T$ 为全时长，$U_s(v)$ 为 $s$ 前的定标占时积分。置
$$
              F_v^{q,t}(g,h)=\int e^{-U_T(v)}\,d\mu^{q,t}_{gh}.
$$
则 (1) 左边是
$$
       \int d\mu^{q,t}_{g f}\int_0^T e^{-U_s(v)}\phi(I_s)\,ds
                               -\alpha F_v^{q,t}(g,p_f\phi).        \tag{2}
$$
确实只有两条 $Y$ 腿，接上以后 $D_{XY}$ 的 $X$ 腿只能接到一枚 $tX_f$，其余纵源完整保留。按[删圈的配分消去](../twoplane/tilt.md#历史的正核)，仅 $g$ 至切口的段受势，拼接得到 (2)。对变号的 $f$，没有将整份实场改用其绝对值。

## 原图上的定量估计

取 $q=1,\ g\ge0$，$g$ 光滑紧支。由[纵横预测 (1)](learn.md#线性预测只读一项)及[有号实场](signed.md#不把原场换成绝对值)，
$$
 \begin{aligned}
        \lim_R\mathcal E_0^1 Z_g H_Z &=0,\\
        \lim_R\mathcal E_v^1 H_Z^2 &=(\phi,\phi)_K/(2t^2),\\
        \limsup_R\mathcal E_v^1[Y_g^2 D_{YZ}(v)^2]
             &\le G(g,g)(v,v)_K/2+2\alpha^2 G(vp_g,vp_g)=:B(g,v).
 \end{aligned}                                                       \tag{3}
$$
末式中所有横向配对均非负，未动的纵场在扣量后的图上给正配分。去掉衰减再用[磁链](../polar/all.md#恢复全部含磁腿的词)，只有磁对乘张量对及穿过两个张量的两种次序。因而 (2) 的绝对值上极限至多 $\sqrt{(\phi,\phi)_K B(g,v)/2}/t$。带号 $g$ 允许在 $B$ 中用非负光滑上包络。

特别取 $\phi=v$，前一积分就是 $F_0^{1,t}(g,f)-F_v^{1,t}(g,f)$。第一项的格距极限是 $G(g,f)$。得到
$$
 \boxed{\quad
    \limsup_R\left|F_v^{1,t}(g,f+\alpha v p_f)-G(g,f)\right|
                \le \frac{\sqrt{(v,v)_K B(g,v)/2}}t .
       \quad}                                                        \tag{4}
$$
常数不依赖实窗 $f$，但格距起点允许依赖全部窗及 $t$。

## 给定额外整桥

给定有限表 $\Gamma$，各条桥的两个端窗为任意固定非负光滑紧支窗。按[额外桥的联合测度](../driven/append.md) $\Pi_{\Gamma,t}$ 先读这些桥，均不连到纵源，$q$ 为末图的平方半径。取限包含先热力学再格距。存在 $C_{\Gamma,g,v}$ 与 $t,f$ 无关，使
$$
  \boxed{\quad
     \limsup_R \int \left|F_v^{q,t}(g,f+\alpha v p_f)-G(g,f)\right|
                         d\Pi_{\Gamma,t}\le C_{\Gamma,g,v}/t .
       \quad}                                                        \tag{5}
$$
势 $v$ 固定时，若将其换为 $\lambda v,\ \lambda\ge0$，右边的常数可取 $C_{\Gamma,g,v}(1+\lambda)^2$。

证明时将 (1) 对每一份 $q$ 使用，绝对值在给定桥的平均以内。若已有 $k$ 条桥，端窗上包络为 $w$，则
$$
        \int \mathcal E_v^q H_Z^2\,d\Pi_{\Gamma,t}
          \le \mathcal E_0^1[Y_w^{2k} H_Z^2].
$$
确实先撤掉 $Y$ 轴删圈，再把已有桥都染成 $Y$，非负的末图平方允许放大端窗并放开配对。其格距上极限至多 $C_{\Gamma,\phi}/t^2$，因为 $Y_w$ 磁腿在磁链中只能相互配对。单有 $Z_g^2$ 时同理得到常数界。对 $Y_g^2 D_{YZ}(v)^2$ 先放开衰减、放大所有磁窗并放开指定配对，用原图 $\mathcal E_0^1[Y_{w'}^{2k+2} D_{YZ}(v)^2]$ 上控，$w'$ 再覆盖 $|g|$。由横向磁链，其格距极限不随场变。于是 (2) 的积分绝对误差在 $\phi=v$ 时具有所需上界及二次的势强度费用。

最后 $F_0^{q,t}(g,f)=\mathcal E_0^q X_g/t$ 由转角成立。将 $t^{-2}(X_g-tG(g,f))^2$ 在给定桥后取期望，再把已有桥染成 $Y$ 并放开配对，右端的格距极限为 $O_{\Gamma,g}(t^{-2})$。由 Cauchy 与 $\Pi_{\Gamma,t}$ 总质量有界即得 (5)。因而可保留已有桥上的任意有界筛选，不需让各桥的窗受 $f$ 控制。

## 先指定被衰减的终窗

给任意实光滑紧支 $h$。用[势核](../polar/field.md#结论)
$$
        p=G_v h,\qquad f=h-\alpha v p,\qquad
        G_v=G-\alpha G\sqrt v(I+\alpha\sqrt v G\sqrt v)^{-1}\sqrt v G .
$$
则 $G*f=p$，$h=f+\alpha v p$。这里 $f$ 仍为实光滑紧支窗。说明光滑性。固定包含势支撑的大盒，由正 Yukawa 混合及局部可积性，$G$ 切到任意固定球都是 $L^1$，卷积在紧集的 $L^2$ 间有界。以上公式先给出紧集 $L^2$ 的 $p$。把 $p=G*h-\alpha G*(vp)$ 作差商。差商的未知项可写成 $-\alpha G*(v\,\partial_\delta p)$，其余项只涉及 $h,v$ 的差商和 $p$ 的平移，在稍大盒上 $L^2$ 一致有界。以同一有界逆 $I-\alpha G\sqrt v(I+\alpha\sqrt v G\sqrt v)^{-1}\sqrt v$ 解出差商，得到一阶局部弱导数。逐阶重复，用 Sobolev 嵌入即得光滑。

因此在**相应的有号纵场** $tX_{h-\alpha vG_v h}$ 下，(5) 识别任意两端和这份势的真实桥质量，参考值为 $\langle g,G_v h\rangle$。若 $h\ge0$，所得衰减桥是真的正测度。对该场和这份势可接任意固定条这种桥，每条起点任取，终点均为 $h$。只需逐条使用 (5)，把已接的各桥列入 $\Gamma$ 并将其衰减保留为有界筛选。即便 $f$ 带号，这项操作也不需要以 $f,f$ 为端的有号多桥充当概率。

(4)–(5) 约束同一 $f$ 时不同势下的不同终窗。变更势而要求终窗不动时，相应纵场通常也会改变；这些式子尚不直接识别零场全程时钟。
