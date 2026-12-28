# 两份相近的报告律给同一三次 Gram 到一个固定正幂

**原格研究推导，待复核。** C190 用 [C151](magnetic.md#结论) 的低速窗口，$t$ 是报告时刻，$p_z$ 是该窗口的正驻定参照，$x=x^\sharp(t)$。$d$ 是本地距离，$L=\log(\mathrm e/d)$，$a=d^{\gamma+o(1)}$。以 $J_t=P_{\rm m}\lambda_{3,t}\mathcal U_t$ 表实际磁三次行，$D_{\rm m}$ 表 [C153](jacobian.md#两种导数精度) 的实际对称三次磁压缩。取 [C187–189](metric.md#结论) 中的 $F,H_s,K_z,\mathcal G$，$c=B^p=b^q$ 仍表示共同倍率。

## 结论

按 [C152](tangent.md#结论) 取截幅柱 $Z_t$ 及 $L_t=J_t Z_t$。截幅幂 $\eta$ 可先在以下所述的固定小量范围内选定。存在 $\delta>0$，使
$$
 \boxed{\begin{aligned}
    J_t F&\text{ 与其逆共同有界},\\
    H_0(z)&=(J_t F)^\mathsf T g_0(D_{\rm m})\, J_t F
                                                 +O(d^\delta),\\
    D_F(z)&=(J_t F)^{-1}D_{\rm m} J_t F +O(d^\delta),\\
    L_t&=J_t F K_z(0)+O(d^\delta),\qquad
          \mathcal G(x)=L_t^\mathsf T L_t+O(d^\delta).
 \end{aligned}}                                                     \tag{1}
$$
另有 $\delta>0$ 可同时保留，使对于 $h<3$ 的完整固定低带，
$$
           \lambda_{h,t}\mathcal U_t Z_t=O(d^\delta).              \tag{2a}
$$
$\eta$ 若依后文的更高精度要求进一步缩小，所得 $\delta$ 亦允许依该固定选择。将 $Z_t$ 的 $D w_z(y)$ 换为 $D w_z(0)$ 仍有 (1)。这里的 $D_F$ 为 C188 的解析读数。

## 各自压缩的两个局部柱

设 $A$ 是 $F$ 的任一列，或 $Z_t$ 的任一列。另一端用 $F$。选 $N\asymp \alpha L/\log c$，取 $k,l=N+O(1)$ 且 $k\ge l$，其中 $\alpha>0$ 足够小。记
$$
    Q_{kl}(A,F)= q_t[A(K^*)^{q(k-l)}(\tau_{c^l e}F)] .
$$
$q_t$ 换成 $p_z$ 得 $P_{kl}(A,F)$。由[距离的整盒上盖](../extended/degree.md#换律时只去掉固定比例以外)，或 [E211 的实际展开](../extended/model.md#结论)，
$$
              |Q_{kl}-P_{kl}|\le C d^{1-o(1)-\eta-C_1\alpha}.
                                                                    \tag{2}
$$
确实柱的半宽至多 $C c^k$，扩大的字母树只增大这个支撑，不增加模，且 $\|A\|_\infty\le C d^{-\eta}$。$C_1$ 在 $\alpha$ 以前可固定，以下只须右侧优于 $d^{1/2}$。

解释 $p_z$ 一侧的两个谱展开。取任一足够高的共同实磁能截止。令 $\mathcal L_h$ 为 $p_z$ 真实单位置预测在基点能量 $h$ 的延续簇上的限制，$P_h^{\rm loc}$ 为相应投影。对任意固定 $T>7$，截止可取到
$$
   P_{kl}(A,F)=\sum_{h,h'} \mathcal H^z_{hh'}
              (\mathcal L_h^{q k}P_h^{\rm loc} A,
                    \mathcal L_{h'}^{q l}P_{h'}^{\rm loc} F)
                                      +O(c^{-T N}) .                \tag{3}
$$
由 Bayes 先将第一槽换为 $\mathcal L^{q(k-l)}A$，后用 [Ca3 (3)–(4)](../calibration/kernel.md#一步从分离位置递推) 在共同步数 $q l$ 作两槽展开，如 [C188 (3)](twopoint.md#结论) 的证明。$\mathcal H^z_{hh'}$ 有共同上盖。这里 $A=Z_t$ 亦可，其所需的固定强范数至多为 $L$ 的固定幂，因为在 $p_z$ 内未截幅投影已有共同高矩，截幅后在 $B_{\lceil L^2\rceil}$ 上读取。多取一个初始精度幂即可支付。对 $A=F$，(3) 的 $h=h'=3$ 项延回 $(s,0)$ 就是 $H_s(z)$。这可直接由 C188 (3) 固定第二步数先取第一槽，随后只在第二槽作同一展开，第一槽的逆幂由预留精度支付。

## 真实时刻的展开

记 $g_{h,t}(A)=\lambda_{h,t}\mathcal U_t A$，取到一份固定的完整高度 $H>9$，假定它位于共同谱隙内。以 $M_h=\mathfrak B_h(Z_t^0)$ 表实际固定单位的带矩阵，以 $\mathcal E_{hh'}$ 表 $t$ 时刻两枚物理点在 $0,e$ 的配对。则
$$
 \begin{aligned}
 Q_{kl}(A,F)&=\sum_{h,h'\le H} \mathcal E_{hh'}
       (T_h^k g_{h,t}(A),T_{h'}^l g_{h',t}(F))
                      +O(d^{\delta_0-\eta})+
                               O(d^{-\eta-o(1)} c^{-8N}),\\
                 T_h&=\exp(-(\log c)(h+M_h)).
 \end{aligned}                                                       \tag{4}
$$
这里 $\delta_0>0$ 可在 $\alpha,\eta$ 以前给定。$\alpha$ 可再取小，$\eta\ll\alpha$。

第一槽在 $t$ 制备，第二槽在 $t+(k-l)\log c$ 制备。联合读数是同一真场上的两份平均的积，因为生成字母的树不交。用[整带余项 (2)](../extended/small.md#一组真一阶很小的初端制备)送到 $t+k\log c$ 的两只固定比例壁，初始半宽只带 $L$ 的固定幂。可在开始将 $H$ 取到足以留下八次的余量，得到最后的误差。各真实换算在整段有 $d^{-o(1)}$ 上盖。由[实际移动图](../extended/moving.md#结论)及[表的时间位移](../extended/flow.md#结论)，将各层有限步换算冻结成所写指数、两点配对换到 $t$ 的误差，均有 $O(d^{\rho-o(1)})$ 乘标签模。非磁标签在有限高度的模由 [Ac15](../activation/row.md#结论) 付 $O(d^{\gamma-\epsilon-\eta})$，在半宽 $L^2$ 处先用相应大壁再换回即可。

最后将第二槽的 $\lambda_{h,t+(k-l)\log c}\mathcal U_{t+(k-l)\log c}F$ 换为 $g_{h,t}(F)$，对每一磁层均只损一个统一的正幂。说明 [C151](magnetic.md#同一字母的远处配对) 适用于 $h\ne3$ 的地方。该证明中的 (4) 同时读出高截止以下的所有磁层。用该式之前，外测的固定尺度幂另取为 $\alpha_0\ll1/(H+1)$，与本页 $\alpha$ 无关。外测检验的更高截止选到 $\alpha_0(D-H-1)>2\rho+2$，保留当前低层的归一。取 $h$ 分量时只多 $d^{-\alpha_0 h-o(1)}$；支撑半宽和 $q_t$ 的相邻差按 C151 (2) 的同一 $C_1$，$F$ 固定。选 $\alpha_0$ 足够小，所有误差仍优于 $d^{\rho/2}$。只用每层的对称部分，因 $F$ 对称。非磁层只需刚才的 Ac15。由此可取 $\delta_0<\min(1/2,\gamma/2)$，证得 (4)。

## 只按基点能隙取逆

对 $k,l$ 各自采用有界次数的多项式差分，使 (3)、(4) 中所有 $h\ne3$ 的第一槽或所有 $h'\ne3$ 的第二槽准确消失，近三簇在 $(k,l)=(s,0)$ 处读取。具体地，设一端起点为 $n=N+O(1)$，要读到 $s$。对所有非目标簇的特征多项式之积取余零，对全部近三簇的积取余 $u^{s-n}$，取共同乘积次数以内的代表。可用一组围住各簇的固定小圆作合流插值，矩阵谱在趋于相应实根时没有分母损失。系数模至多 $c^{(3+\epsilon)N}$，$\epsilon>0$ 可预指定。复根成对，所得系数实。两端起点错开一个大于多项式总次数的常数，使所有样本满足 $k\ge l$。因此样本数与 (2) 的盒费用幂不随 $N$ 变化。选 $\alpha$ 使 $(7+C_1)\alpha<\delta_0/4$，再取 $\eta$ 小于 $\alpha/4$，$\epsilon<1/4$。全部误差乘 $c^{(6+2\epsilon)N}$ 后仍有固定正幂。

以 $A=F$，真实的延回式给
$$
 \begin{aligned}
 H_s(z)&=\mathcal E_{33}\big(
          c^{-3s} e^{-s(\log c) M_3}g_{3,t}(F),g_{3,t}(F)\big)
                                       +O(d^\delta)\\
       &=(J_t F)^\mathsf T c^{-3s}e^{-s(\log c)D_{\rm m}}
                               g_0(D_{\rm m}) J_t F +O(d^\delta).
 \end{aligned}
$$
第二行用[实际单位距二点 (3)](../extended/shape.md#对称三次层的单位)、[矩阵的实际对称化](../extended/codazzi.md#结论)、[近半阶的两向交叉块](../activation/block.md#对真实列和换算的结论)及 Ac15。$H_0(0)$ 正定，得 $J_t F$ 逆有界。用 $H_1$，矩阵对数在单位附近稳定，即得 (1) 的前三行。

以 $A=Z_t$，在 $p_z$ 的近三投影内有
$$
                P_3^{\rm loc} Z_t
                    =(P_3^{\rm loc} F) K_z(0)+O(d^{\delta_1}).
$$
确实 $D w_z(y)-D w_z(0)=O(d^{1-o(1)})$，在 $p_z$ 下 $\lceil L^2\rceil$ 后的层尾指数小，截幅费用用更高一固定矩，可取任意预定幂。零次实部整胞和单位置都读相同的径向 $J_{c,z}$，由 [C187 (1)](basis.md#结论) 即得。因而 (3) 在延回 $(0,0)$ 的数值是 $K_z(0)^\mathsf T H_0(z)$ 加正幂。与 (4) 比较并用 $J_t F$ 的共同逆，得 $L_t=J_t F K_z(0)+O(d^\delta)$。代回 [C189 (1)](metric.md#结论)，用 $|x-z|\le d^{1-o(1)}$ 及 $\mathcal G$ 的 Lipschitz 上盖，即得 (1) 末式。

## 较低各层

同样可把两个目标簇同时取为任一 $h<3$。第二槽改用一份固定对称柱组 $F^{(h)}$，使它在基点的第 $h$ 层磁对称部分的投影满秩。$P_h^{\rm loc} Z_t=O(d^{\delta_1})$，因为 $D w_z(0)$ 在实部的投影恰在三次簇。于是 (3) 在延回 $(0,0)$ 后只有正幂余量。不需要较低能层的解析横向延拓。(4) 只读到 $\mathcal E_{hh}(g_{h,t}(Z_t),g_{h,t}(F^{(h)}))$。后一个实磁读数在基点满秩，见[固定柱的全部低行](leg.md#一份固定有限柱)。两点配对在反射不变的实层上有共同左逆，由[固定时间轴处的热板单射](../extended/shape.md#对称三次层的单位)及基点磁、非磁正交，真空直接用常数。非磁分量按 Ac15 消去。由有限个 $h$ 共用一个幂，得 (2a)。若在同一申请中将截幅幂进一步缩小，截幅尾可在该选择之后另取高矩使其优于一开始的目标幂，因而 (2a) 的幂不必随 $\eta$ 缩小。
