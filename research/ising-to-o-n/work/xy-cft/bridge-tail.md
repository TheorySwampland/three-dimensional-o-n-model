# 普通桥两端的二荷余图必须同时有长尾

**研究推导，待复核。** 三维零场最近邻自由 XY，固定 $\beta_\chi$。设非零全格距磁极限。取 $x=0,\ y=R e_1$，
$$
    G(x,y)=\langle z_x\bar z_y\rangle,\qquad g_R=G(x,y),\qquad
       b_R^2=\langle z_x^2\bar z_y^2\rangle,\qquad
       c_R^2=\langle z_x^3\bar z_y^3\rangle .
$$
沿[三荷多端分解](pole/factor.md)的共同聚点，要求该页的三荷不可见。下文只用它的一对三荷与至多四枚普通点，以及仅一枚三荷时的零值。写 $h=\Delta,\ d=D_2$，$g_R,b_R$ 的正规变化指数分别为 $-2h,-d$。

按[零场分组 (5)](sine.md#零场的分组版本)在 $x,y$ 之间抽一条概率归一的普通桥，保留振幅 $p$，用 $C_p$ 表示余图中外腿也乘上振幅的复荷矩。取正数 $s$，$u_i=x+\lfloor sR\rfloor e_{i+1},\ v_i=y+\lfloor sR\rfloor e_{i+1}$，$i=1,2$，置
$$
         L_x=\frac{s^{d+2h}}{c_R\sqrt{g_R}} C_p(2x-u_1-u_2),
    \qquad L_y=\frac{s^{d+2h}}{c_R\sqrt{g_R}} C_p(2y-v_1-v_2).
$$

则有固定的 $s_0,c>0$，对任意固定 $0<s<s_0$，
$$
      E_{xy}L_x+E_{xy}L_y\longrightarrow0,\qquad
      \liminf_R E_{xy}\big[L_xL_y\mathbf1_{\{\min(L_x,L_y)>M\}}\big]
                          \ge c \quad(0<M<\infty).                 \tag{1}
$$
所以在[可见径向能量界](visitor.md)的前提下，要排除 $D_2=3/2$，只须排除**一条普通桥**上 (1) 的同时发生。例如证 $\min(L_x,L_y)$ 对乘积积分的尾一致消失即够。各端余图没有外场，两端用同一条桥，尚无将乘积控制在两份平均之内的界。

## 只有一条直通路

写 $U=u_1+u_2,\ V=v_1+v_2$。真空荷矩记为 $C$。先由 (5) 得
$$
             E_{xy}L_x=\frac{s^{d+2h}}{3 c_R g_R^{3/2}}
                                       C(3x-y-U)=o(1).
$$
右端同样。另看
$$
                         C(3x-3y-U+V).
$$
将此式按[实际配对](../dimer-hit/chain.md#xy-的单层界)分组。由荷数恰好有一条 $x,y$ 直通路当且仅当没有 $u_i,v_j$ 直通路。若有某一对 $u_i,v_j$ 直通，先抽此路，余图用 Ginibre 放大，则该部分至多为
$$
              G(u_i,v_j)\,C(3x-3y-u_{3-i}+v_{3-j}).
$$

将总权及上述各项都除以 $c_R^2 g_R^2$。固定 $s$ 先送 $R\to\infty$。由[不可见三荷的两端分解 (2)](pole/factor.md#任意多端的分解)，归一化后的极限等于把两处三荷换成真二荷、分母的 $c_R^2$ 换成 $b_R^2$ 后所得的极限，因为独立因子的单位距离二点为一。对总权的二荷版本，用过 $x,y$ 中点的垂直格面反射，得
$$
       C(2x-2y-U+V)\ge C(2x-U)^2
                         \gtrsim b_{\lfloor sR\rfloor}^2
                                        g_{\lfloor sR\rfloor}^2 .
$$
最后一步用[原格三点](pole/lattice.md)或[二荷与磁对的识别](pole/harmonic.md)。因此总权的归一化极限至少为 $c_1 s^{-2d-4h}$，$c_1>0$ 与 $s$ 无关。

对只有两枚普通腿的余项，归一化二荷读数是
$Y(0)\bar Z(s e_i)$ 与反射同型另一份的内积，轴标号可不同。由[反号降阶 (3)](pole/lower.md#两种独立的内尺度)和[真二荷识别](pole/harmonic.md)，每端反射范数 $O(s^{-d})$。而 $G(u_i,v_j)/g_R$ 有界。所以四项合计的归一化上极限至多为 $C_1 s^{-2d}$。一次选小 $s_0$，恰有一条直通路的归一化质量下极限至少为 $c_1 s^{-2d-4h}/2$。

先原样抽出唯一的直通路，两个三荷端选腿共九种。所得余图只要求两处各自把余下的两条腿接到本端的两个辅助点。按[分组后再放大余图](stress/ring.md#保留真实配对)，该部分至多为
$$
            9 g_R\,E_{xy}\big[C_p(2x-U) C_p(2y-V)\big].
$$
以上不等式均可先在有限自由盒作，随后按[单桥取限](sine.md#零场的分组版本)送至全格。比较上下界得
$\liminf_R E_{xy} L_x L_y\ge c_1/18$。去掉 $\min(L_x,L_y)\le M$ 至多损失 $M E_{xy}(L_x+L_y)=o(1)$，即 (1)。

注意单独的平方矩有界不足以排除 (1)。例如若有某个 $\eta>0$ 使固定充分小 $s$ 时 $E_{xy}L_x^{2+\eta}$ 有界，则反射给另一端相同上界，再由插值已有 $L^2$ 趋零，才会与 (1) 矛盾。
