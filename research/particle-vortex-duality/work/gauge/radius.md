# 大荷在有限横截面内的磁通费用

**研究推导，待复核。** 采用[实磁源板](plate.md#结论)及其 $F_{W,b}(H)$。固定起点 $t$ 和目标 $s>t$。记 $h_t=h_*(t)$，$h_s=h_*(s)$，$u_W=(s-t)\mathbf1_{D_W}$。$W$ 在 $d$ 的整数倍上送无穷。$b_W\in\mathbb Z$，$b_W/W^2\to B$。以 $B$ 表全平面磁荷除以所选面积，以 $C$ 表截面内真实磁通的单位面积读数。$\ell$ 长的读数取传播时间平均。

## 指定截面内的平均磁通

定义凸共轭
$$
            I_{W,b}(C)=\sup_{H\in\mathbb R}
                                  \{ HC-F_{W,b}(H)\}.
$$
由于板上源只在 $D_W$ 内，不能事先将 $C$ 置为 $b/W^2$。按[斜率与真实磁通](plate.md#斜率的物理意义)，这个共轭给实源变分下的费用。以下不需要固定长柱有完整的大偏差下界。

对于 $C_W\to C$，
$$
 \boxed{\quad
      a_s(C)\ \le\ \liminf_W I_{W,b_W}(C_W)
               \ \le\ \limsup_W I_{W,b_W}(C_W)
               \ \le\ a_s(C)+h_t|B-C| .
 \quad}                                                            \tag{1}
$$
两种情形给等号，即 $C=B$，或 $h_t=0$。特别当起点的恒源平台已消失时，任何固定扇区甚至任意 $O(W^2)$ 的变动扇区，在给定截面内都恢复整条目标磁密度费用。这并不能由 $B=0$ 的面积阶结论得到单位荷的绝对质量。

**证明。** 在固定 $W,H$，将任一总荷 $j$ 的纯点词与一个总荷 $b-j$ 的远处纯点词相乘。后者沿空间移到无穷远。在自配对中只于原来的 $D_W$ 中插入局部热磁板，两端按既定的真空乘子读取。有
$$
                   E_{b,W}(H)\le E_{j,W}(H)+m_{b-j}(t).            \tag{2}
$$
具体地，先固定一份传播长度 $\ell$。两组各自中性且整体相隔趋于无穷，据[中性点词混合](../mass/addition.md#中性表聚类)，无板的范数及与板的配对各趋于两因子的乘积。实指数可先取虚相位，再由任意较大复紧集的矩界取回。热窗吸收入逐站质量并上推至齐次上界，任意位置的实磁通源用[分离点实源界](../insertion/offset-array.md#随机平移一张棋盘)，每个 $\ell$ 的端点数和窗都固定。于是合词的配对除以其范数平方，以 $e^{-\ell E_{b,W}(H)}$ 为上界，极限为两个归一配对的积。再送 $\ell$，在第一份纯点词上取谱底下确界，第二份用[点词率](../current/visible.md#点词与谱底)，得 (2)。

对任意 $D\in\mathbb R$ 取 $j_W/W^2\to D$，由 (2)、[带荷板下界](plate.md#在指定的扇区内达到支撑值)及[大荷单位质量](../current/width.md#结论)，
$$
 \begin{aligned}
  \liminf_W F_{W,b_W}(H)
      &\ge HD-a_s(D)-h_t|B-D|,\\
  \limsup_W F_{W,b_W}(H)&\le g_s(H).                               \tag{3}
 \end{aligned}
$$
$B=D$ 时用 $m_{b-j}\le |b-j|m_1$。第二行立即给 (1) 首项。为取共轭上界，不能只用第一行的逐点结论。固定 $D_+>C>D_-$，在足够大的正、负 $H$ 处分别代入 (3) 首行，这两点上 $H C_W-F_{W,b_W}(H)$ 均可低于原点处的值，因 $F_{W,b_W}(0)\le0$。这是凹函数，故上确界限制在固定紧集。$F_{W,b_W}$ 在任一紧集有共同 Lipschitz 界，由 (3) 两端和凸性即可。将近极大点取子列到 $H_0$，按第一行取 $D=C$，得 (1) 末项。

## 未限制截面内的磁通

由 (3) 取 $H=0$，
$$
 \boxed{\begin{aligned}
    h_s |B|
       &\le\liminf_W M_{b_W,t}(u_W)/W^2\\
       &\le\limsup_W M_{b_W,t}(u_W)/W^2
                 \le \inf_D \big(a_s(D)+h_t |B-D|\big)
                   =\sup_{|H|\le h_t}\{HB-g_s(H)\}.
 \end{aligned}}                                                     \tag{4}
$$
最后的共轭式可直接在最小点取两个凸函数的共同支撑斜率。第一项是[齐次下界](static.md#谱底的正读法)，还可并用[热压强的面积条件](reservoir.md#有限面积上的压力代价)。

若 $C_W^*\in\partial F_{W,b_W}(0)$，则它是 $I_{W,b_W}$ 的最小点，且 $I_{W,b_W}(C_W^*)=M_{b_W,t}(u_W)/W^2$。任一子列极限 $C_*$ 都满足
$$
                a_s(C_*)\le\liminf_{\mathrm{subseq}}
                               M_{b_W,t}(u_W)/W^2.
$$
这是 (1)，也说明何时可在 (4) 中达到 $a_s(B)$。如果有近底读数使 $C_W^*\to B$，则 $M_{b_W,t}(u_W)/W^2\to a_s(B)$。若费用上极限严格低于 $a_s(B)$，则每个这种极限都满足 $|C_*|<|B|$，因 $a_s$ 为偶凸且离零为正。这时不能用全平面荷数代替截面内的测量值。

## 总荷和截面同时趋于无穷

这里有不要求任何误差速率的完整一阶极限。若 $b\to\infty$ 为正整数，$W=W(b)$，则
$$
 \boxed{\qquad
       \frac{M_{b,t}(u_W)}b\ \longrightarrow\
           \begin{cases}
                 h_t,& W/\sqrt b\longrightarrow0,\\
                 h_s,& W/\sqrt b\longrightarrow\infty .
           \end{cases}
 \qquad}                                                            \tag{5}
$$
首行由[小面积改权](reservoir.md#大荷和横截面的次序)。第二行先用下界 $m_b(s-)/b$。对每个固定 $B_0>0$，取 $W_b'\in d\mathbb N$ 最接近 $\sqrt{b/B_0}$，终有 $W_b'\le W$。按逐站序与 (4)，
$$
          \limsup_b\frac{M_{b,t}(u_W)}b
                \le \limsup_b\frac{M_{b,t}(u_{W_b'})}b
                \le \frac{a_s(B_0)}{B_0}.
$$
送 $B_0\downarrow0$，由[小密度一次项](../current/dilution.md#距离费用)即得。这个步骤使用所有充分大荷的试探，不只在一条可调的子列上得到极限。

若 $h_t>h_s$，取任意 $\gamma\in(h_s,h_t)$，令 $W_b(\gamma)$ 是第一个 $M_{b,t}(u_W)/b\le\gamma$ 的网格边长。则对充分大 $b$，
$$
                   c_\gamma\sqrt b\ \le\ W_b(\gamma)
                                          \le C_\gamma\sqrt b .
$$
上界用任一满足 $a_s(B_0)/B_0<\gamma$ 的 $B_0$，下界用 (5) 或上引面积条件。特别 $h_s=0$ 时，随单位能量目标 $\gamma$ 趋零，仍可取这样的有限 $C_\gamma$。若 $w_{s+}>0$，由[恒源零点二次项](../guard/equality.md#结论)，
$$
  \limsup_{\gamma\downarrow0}\ \limsup_{b\to\infty}
          \frac{\gamma\,W_b(\gamma)^2}{b}
                  \le \frac1{2c_e^2w_{s+}} .
$$
确实 $a_s(B_0)\le B_0^2/(2c_e^2w_{s+})$，可取 $B_0$ 从下方逼近 $2c_e^2 w_{s+}\gamma$。以上各式中先固定 $\gamma$，并未给出 $\gamma=1/b$ 或更小目标下的一致性。
