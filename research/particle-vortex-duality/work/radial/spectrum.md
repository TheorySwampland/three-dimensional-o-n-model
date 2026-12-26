# 磁场投影给整条流质量轴的下界

**条件推导，待复核。** 沿同一条临界 XY 列，取[真点模板](template.md)的磁场 M，$1/2<\Delta<1$，$B_J>0$。设单键与两磁腿已有[单位三点公式 (4)](normal.md#识别单键的三点)及该页的共同平面反射正性。再设单键二点有[净流的质量表示 (2)](../bound/heating.md#结论)
$$
 \begin{aligned}
 F(u)&=a_\infty u^2+\int_{[0,\infty)}\frac{u^2}{u^2+M^2}\,d\rho(M),\\
 D_{ij}(x)&=\int_{[0,\infty)}(\partial_i\partial_j-\delta_{ij}\Delta_x)
                  \frac{e^{-M|x|}}{4\pi|x|}\,d\rho(M)\qquad (x\ne0),
 \end{aligned}
$$
其中 $a_\infty\ge0$，$\int(1+M^2)^{-1}\,d\rho<\infty$，实角流分离二点为 $-D$。净流全分布乘子为 $F(|p|)\Pi(p)$，$\Pi(p)=I-pp^{\mathsf T}/|p|^2$。取
$$
             C=C_J=\frac1{16\pi^2 B_J}.
$$
若有[对全部磁词的共同反射与初级实现](normal.md#如果检验容许全部磁词)，还可改取
$$
             C=C_{\rm mag}=\|V_i\|^2\ge C_J
$$
（任一固定 $i$）。后一组输入例如由[弱三阶定理](weak.md)或[带权复返定理](return.md)得到，两组例子都有 $a_\infty=0$。复返情形用[同列表的两端幂次](../bound/selection.md)。一致正弦模情形用[自由窗方差界](../insertion/torus.md#一个二阶输入)及[一窗换算](../match/pair.md#一个窗读出尺度)，在每个尺度 $R$ 有 $Y_R\le C_0$，故 $F(u)\le C_0 u$，也排除两端原子。

**结论。** 以质量 $M$ 本身而非其平方为自变量，有测度序
$$
 \boxed{\quad d\rho(M)\ \ge\ \pi C\,dM,\qquad
            F(u)-a_\infty u^2\ \ge\ \frac{\pi^2 C}2 u
                                \ \ge\ \frac{u}{32B_J}
                                \qquad(u>0).\quad}                 \tag{1}
$$
即每一个正长度质量区间都有定量下界。差乘子仍有同一正质量表示，不只在每个频率取非负值。这一结论来自同一理论中的正交投影，不能将[降温比较](../bound/heating.md)中的逐频率序直接改作测度序。

## 用一枚横向动量读出正性

以第零轴作时间。把 $[\mathrm i j_0(t,\mathbf x)]$ 复正交投到反对称两磁腿空间。由三点公式及[强模板极限](template.md#两磁腿在能量二以下的消去)，所得向量恰为 $[\mathrm i\mathcal J_0(t,\mathbf x)]$。若取全部磁词的投影，则换成 $[\mathrm i V_0(t,\mathbf x)]$。后者的 Gram 矩阵由两个磁径向态的分离配对得到，可各在一侧用小球内磁词逼近，再用[小球到半空间的收缩](../../../ising-to-o-n/work/xy-cft/stress/radial.md#两个任意径向态的分离配对)。两投影嵌套，故 $C_{\rm mag}\ge C_J$，等号等价于 $V_i=\mathcal J_i$。

投影部分在反射后是
$$
 D^C_{00}(t,\mathbf x)
      =-C\frac{1-2t^2/(t^2+|\mathbf x|^2)}{(t^2+|\mathbf x|^2)^2}.
$$
它恰为 $\pi C\,dM$ 所给的 $D_{00}$，由 $\int_0^\infty e^{-M|x|}\,dM=|x|^{-1}$ 后直接微分。令 $d\sigma=d\rho-\pi C\,dM$。正交余项给出正核
$$
              (D-D^C)_{00}(t+s,\mathbf x-\mathbf y),
               \qquad t,s>0.
$$
把横向两坐标 Fourier 变换，令 $q\ne0$，$E=\sqrt{M^2+|q|^2}$。由 Yukawa 核的时间反演可知，对任意有限组 $t_j>0,z_j\in\mathbb C$，
$$
             \int \frac{|q|^2}{2E}
                        \left|\sum_j z_j e^{-t_j E}\right|^2
                               d\sigma(M)\ge0 .                    \tag{2}
$$
确实，先在每个正时间用相同的横向 Schwartz 测试再作线性组合，所得积分对任意测试 Fourier 模方非负。被积乘子在 $q\ne0$ 连续，由各正时间的指数尾即得，遂有逐点的 (2)。

固定任意一枚 $q\ne0$ 及 $b>0$，令 $t_j=b+j$，$j=0,1,\ldots$。把有限有号测度 $|q|^2 e^{-2bE}d\sigma/(2E)$ 按 $v=e^{-E}$ 推前至 $[0,e^{-|q|}]$，其对每个多项式模方非负。连续非负函数的平方根可一致用多项式逼近，故测度非负。换元单射且权正，得 $\sigma\ge0$。再积分 $u^2/(u^2+M^2)$ 即得 (1)。本证明在两腿版本不需要联合实时间重构。

## 一个有旋窗判断取等

令 $I(h)$ 为[背景线积分](../bound/heating.md#结论)的净流测试，$h$ 是实光滑紧支向量窗。式 (1) 给
$$
        \mathbb E I(h)^2\ge
             a_\infty\|\operatorname{curl}h\|_2^2+
             \frac{\pi^2 C}2\int |p|\,|\Pi(p)\widehat h(p)|^2
                                     \frac{dp}{(2\pi)^3}.          \tag{3}
$$
下列条件等价。

* (3) 在某一枚 $\operatorname{curl}h\ne0$ 的窗上取等。
* $F(u)-a_\infty u^2=\pi^2 C u/2$ 在某一个 $u>0$ 成立。
* $d\rho=\pi C\,dM$。
* $D_{00}(te_0)=C/t^4$ 在某一个 $t>0$ 成立。

若 $\sigma\ne0$，其对每个 $u>0$ 的质量核积分为正，且有旋窗的横向变换非零于某开集。法向轴值的余项是 $\int(1+tM)e^{-tM}\,d\sigma/(2\pi t^3)>0$。其余方向直接积分。若事先未知 $a_\infty$，在 (3) 中删去第一项后取等还会迫使 $a_\infty=0$。

在全磁词初级实现及[共同重构](../insertion/projection.md#一个数判断所有多流)下，取 $C=C_{\rm mag}$，以上任一条件恰好等价于共同空间等于纯磁空间。取 $C=C_J$ 时还要求投影中没有与两磁腿解耦的方向。后一情形下[每枚原格流逐次由两磁腿替换](equality.md)，得到所有互离核。这些判断涉及空间及互离插入，未识别任意阶的碰撞处方。

## 分离匹配迫使规范侧每个质量区间留下谱重

取[有全动量谱的规范侧聚点](../diagonal/spectrum.md#谱测度)，按[匹配长度](../match/scale.md#比较的两个极限)换算，原单位谱为 $\nu_l$，则长度 $L_l$ 下的谱为
$$
             \widetilde\nu_l=L_l(M\mapsto L_l M)_*\nu_l .
$$
这是 $\widehat{h^{(L)}}(p)=L^2\widehat h(Lp)$ 代入二点所得。只要求与 XY 净流的**每对互离光滑紧支窗**的二点极限相同。则在 $[0,\infty)$ 上有模糊收敛
$$
                 \widetilde\nu_l\longrightarrow\rho .
 \tag{4}
$$
此步不要求 $\sup_l e_l^2 L_l<\infty$，也不要求另加的局部反项收敛。

固定任意 $a>0$。选非零非负光滑时间窗支在 $(a/8,a/4)$ 内，乘一枚非零实紧支光滑横窗，只测法向分量，再与时间镜像配对。该二点有界。横 Fourier 表示如 (2) 的连续时间版，法向磁通在镜下为偶。保留横向变换模方有严格正下界的一小片 $0<c<|q|<C_1$，并用 $E\le M+C_1$，即得
$$
                    \sup_l\int e^{-aM}\,d\widetilde\nu_l(M)<\infty .
$$
因为在该片上积分所得权至少为 $c_a e^{-aM/2}/(1+M)$。因此有模糊聚点，且在任意正时间隙的法向镜像配对中可传递极限，质量尾另用更小的 $a$ 控制。取两端时间窗分别趋向严格正的点，空间窗由紧支测试延到 Schwartz 测试，读出每个 $q\ne0$ 的法向乘子。此时质量尾由正隙控制，横向动量的多项式损失亦被余下的正隙吸收。与 XY 的同一乘子相等，故聚点与 $\rho$ 的差在 (2) 中恒为零。上述多项式论证给唯一性，证明 (4)。特别地，(4) 与 (1) 给
$$
 \liminf_l \widetilde\nu_l((A,B))\ge \pi C(B-A)
                       \qquad(0\le A<B<\infty).
$$
令 $M_{*,l}=\inf\operatorname{supp}\nu_l$，$\chi_l=\int M^{-2}\,d\nu_l$ 为原单位的低动量二次系数。于是
$$
             L_l M_{*,l}\to0,\qquad
             \frac{\chi_l}{L_l}\to\infty,\qquad
             e_l^2 L_l\to\infty .
$$
第一项用靠近零的任意正区间，第二项用 $\int M^{-2}\,d\widetilde\nu_l=\chi_l/L_l$ 并在 $(0,1)$ 内自下逼近，第三项用 $\|\widetilde\nu_l\|\le e_l^2 L_l/(4\pi^2)$ 及任意长区间。可见仅匹配分离二点也要在缩放后获得逼近零的**实际单流谱**。这是临界磁场输入的必要条件，没有将它移用到固定正热质量的 XY 极限。
