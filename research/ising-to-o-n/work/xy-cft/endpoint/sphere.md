# 任意有限分量的单端同号下界

**研究推导，待复核。** 三维零场最近邻铁磁单位球面 $O(N)$，固定整数 $2\le N<\infty$。在[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的上述平移不变态上工作。$N=2$ 也可直接用 $\beta_\chi$ 全格自由态。用 $z=s^1+\mathrm i s^2$，$G(x-y)=\langle z_x\bar z_y\rangle$，$K(x-y)=\langle z_x^2\bar z_y^2\rangle$，$g_l=G(le_1)$。点名表示带正负号的标签，$C$ 是标签矩。即使异号同址也不消去。用最大范数，设
$$
 a_l=l^{-3}\sum_{Q_l}G,\qquad b_l=\sqrt{K(le_1)},\qquad d_l=b_l/a_l,
 \qquad B(l)=\max_{1\le i\le l}(i/l)^\rho b_i .
$$
固定 $3/2<\rho<3$，取二进 $r,R$ 满足
$$
                     B(n)\le C_*b_n\qquad(n=r,R).
$$
写 $a=a_r,b=b_r,A=a_R,B=b_R$。全部计数先在有限图做，固定几何取热力学极限。以下不给一般球面模型假设 Ginibre 增边。

## 结论

取 $r$ 充分大，$r/R$ 小于固定常数。令 $f$ 为 $Q_{3r}$ 中的概率窗，在 $Q_{5r/2}$ 上至少为 $c_0 r^{-3}$。取在固定宏观环带 $\epsilon R\le |x|\le C R$ 上至少为 $c_0R^{-3}$ 的概率窗 $g$，支在离开原点的固定扩大环带内，环带的选择见下文。令 $Z(f)=\sum f_x z_x$。对每个 $p>1$，
$$
       \boxed{\qquad
        M:=\langle Z(g)^2\overline{Z(f)}^{\,2}\rangle
               \ \gtrsim_p\ A^2(d_R/d_r)^{p/(p-1)} .
                  \qquad}                                           \tag{1}
$$
特别，若沿同一列母半径 $R$，任意小的固定二进倍率 $r/R$ 都能用一致常数满足上述两处纪录及 $d_r\lesssim d_R$，则不能在其磁极限中有单端同号四点消失。该下界本身没有断言一般分量的点裂消失或临界指数存在。

## 选取三条远近边

按[二荷纪录的普通增长及壳平均 (1)–(3)](../../non-gaussianity/twoplane/regular.md)，$g_n\asymp a_n$ 于 $n=r,R$ 及其固定倍率，且 $d_R\lesssim d_r$。可选固定有限个轴点 $c_j R e_1$，$c_j\ne0$，以及其固定小比例邻域之并 $S$，使对 $x\in S$、$i\in Q_{3r}$ 有 $G(x-i)\asymp A$，且对 $y\in Q_r$，
$$
              |S|^{-2}\sum_{x,x'\in S} K_y\gtrsim AB,\qquad
                    K_y=C(x+x'-2y)=H_{xx'}(y).
                                                                    \tag{2}
$$
说明选取。所引壳平均证明实际在 $0,e_1,\alpha e_1,(1+\alpha)e_1$ 的 $R$ 倍附近取四盒，$\alpha$ 为充分小的固定二进数。其 (4) 的误差只用各三盒选取的三点平均，之后的一访也只用这些平均。因此可把该文的 $S_R$ 直接缩成各个**不同**盒的差集之并。每个非零中心位移是固定的轴向倍率；由[轴点邻域反射差](../../large-charge/endpointspread.md)可预先取盒半径足够小，使这些邻域中的普通二点均与 $A$ 可比。按固定比例稍微加厚到 $S$，覆盖 $y+S_R$，即得 (2)。取本文的环带包含 $S$。以下 $x,x'$ 独立均匀取于 $S$。

另取 $u,v$ 在 $2re_1+Q_{r/16}$ 和 $Q_{r/16}$ 独立均匀。令 $y$ 在
$$
             D_v=v+\lfloor\eta r\rfloor e_1+Q_{\lfloor\delta r\rfloor}
$$
均匀，$\eta$ 是充分小的固定二进数，$\delta$ 在选好 $\eta$ 后再取充分小。于是 $G(v-y)\gtrsim a/\eta$，由[轴值逐点比较](../../continuity/prediction.md#逐点的尺度比较)及轴点邻域反射差。其余近端普通两点 $G(u-y),G(u-v)$ 至多为 $C a$，常数与 $\eta$ 无关。记
$$
   F=C(x-y+v-u),\quad J=C(x+x'-2y+v-u),\quad U(i,j)=C(x+x'-i-j).
$$
撇号 $F',J'$ 表交换 $u,v$。由[四标签三角 (1)](../../large-charge/labelexchange.md)，
$$
  \sqrt F\ge\sqrt{G(x-u)G(v-y)}-\sqrt{G(x-y)G(v-u)},\qquad
  \sqrt{F'}\le\sqrt{G(x-y)G(u-v)}+\sqrt{G(x-v)G(u-y)} .
$$
故 $\sqrt F-\sqrt{F'}\ge c\sqrt{Aa}$。

在共同背景 $x-y$ 上用四枚可选标签 $x',v,-y,-u$。由同一三角式及其交换版，
$$
 \sqrt{G(x-y)}\,(\sqrt J-\sqrt {J'})
     \ge c\sqrt{Aa K_y}
        -\sqrt{U(u,y) H_{xv}(y)}
        -\sqrt{U(v,y) H_{xu}(y)} .
$$
$H_{xv}(y),H_{xu}(y)\lesssim A b$ 由近腿比较。把正差项移到右侧，平方后用 $(\sqrt J-\sqrt{J'})_+^2\le(J-J')_+$ 得
$$
            a K_y\lesssim (J-J')_+ + b\big(U(u,y)+U(v,y)\big).
                                                                    \tag{3}
$$

## 一条路上的一次标记

在球面[实际配对](../../large-charge/orderhit.md#单链的次序恒等式)中，取 $x+x'-u-v$ 的非负测度 $\mu$，以真空归一。给定每点总配对数 $n_z$，令 $P_y$ 为通往 $v$ 的那条路在 $y$ 的接合数除以 $N+2n_y$。在 $J,J'$ 里，$u,v$ 直接互配的全部图按标签换号而权重不变，故相消。$J$ 余项中，$v$ 接一枚 $y$，另一枚 $y$ 接一枚远标，把两段在 $y$ 接回并改 $v$ 的符号，就得到 $\mu$ 中通往 $v$ 的一次标记。反向切开时两枚 $y$ 标签有两种分派，多出一条异号路的颜色内积是二。因此
$$
             (J-J')_+\le4\limsup_{\rm vol}\int P_y\,d\mu.          \tag{4}
$$
这里没有先删路再放大剩余耦合。若两枚远腿重合，仍据标签身份区分。

## 两枚同号远腿的分离费用

置 $T=\sum_{y\in D_v}P_y$。证明对任意固定 $p>1$，
$$
          \limsup_{\rm vol}\int T^p\,d\mu\lesssim_p A^2(r^3 b)^p .   \tag{5}
$$
取奇数 $m\ge p$ 使 $m(3-\rho)>3$。对 $y_1,\ldots,y_m\in D_v$ 互距至少 $l$，$1\le l\le 2\delta r$，在通往 $v$ 的路上按实际次序切开指定接合。从远正端开始，依次放负、正双荷，最后把 $v$ 改为正。每段两端异号。将接合按标签接回可恢复指定路，另一条路始终未动。故乘积 $\prod_i P_{y_i}$ 的积分上极限由固定倍的下列磁矩之和控制，
$$
    C\left(x+x'-u+v+2\sum_{i=1}^m\sigma_i y_i\right)
          \lesssim_m A^2 B(l)^m,\qquad
               \sigma_i=\pm1,\quad\sum_i\sigma_i=-1 .              \tag{6}
$$
下面证其右侧。与[一枚完整远端 (5)](../../non-gaussianity/twoplane/average.md#一枚远端只在一个末项出现)相比，现在要把两枚完整远端都留住。按[辅助偶极递推](../../large-charge/tensorhardy.md#从标签交换到逐腿权)及[首个倍增距离 (2)–(5)](../../non-gaussianity/twoplane/envelope.md#分离多点)，所有局部中心用相同的最小间距 $l$。置
$$
        D=\sqrt{g_{\lfloor l/4\rfloor}},\qquad
        V=g_h,\quad h\le l/64,\qquad
        B(h)D/\sqrt V\lesssim B(l),\qquad V\gtrsim D^2 .
$$
这里 $h$ 为该选择中的二进辅助距。局部普通端付 $D$，添入的辅助腿可付 $\sqrt V$，有辅助腿的双荷付 $C B(h)$，无辅助腿的双荷付 $C B(h)D/\sqrt V$。仅将 $x,x'$ 两枚远腿各改付 $A/D$。核对新权的使用。

* 另添的偶极都在局部，一切分母和两枚带辅助腿双荷的特殊反射式不变。递推可以在终端前继续处理无辅助腿双荷，单枚双荷无辅助腿时也作一次辅助交换。最后的三点估计于是只需对带辅助腿的双荷作。
* 两枚远腿在各输出中始终同号，不能直接互配；整体共轭一份表也不改变这一点。普通远近配对至多付 $C A$。若一枚进入单二荷的三点，另一名伙伴是局部腿，则由[近腿估计 (3)](../../non-gaussianity/twoplane/regular.md)至多为 $C A B(h)$，因为该局部腿到双荷至少 $h$。
* 若两枚远腿在同一个三点中使用，则三点至多为 $C A B$，由[相近两腿的逐点比较](../../non-gaussianity/twoplane/average.md#从近端换到一座可平均的盒)。而 $B/A\lesssim B(h)/g_h$ 由外纪录的[单向荷比 (1)](../../non-gaussianity/twoplane/regular.md)，故
$$
                       A B\lesssim (A/D)^2 B(h).
$$

每枚远腿只转移、从不复制，其余计数与所引递推相同。原表中两枚局部普通端与两枚远端的费用相乘正好是 $A^2$。有界小 $l$ 时用普通配对，两枚远腿仍须分别接局部伙伴，$B(l)\gtrsim1$，故亦得 (6)。

最后 $B(l)\le C_*(r/l)^\rho b$，总质量 $U(u,v)\lesssim A^2$。将[普通桥分格](../../non-gaussianity/twoplane/average.md#普通桥分格)用于 $\mu/A^2$，以 (6) 控制分离项，$P_y\le1/2$ 控制底层，即得 (5) 的 $m$ 次版本。再用 Hölder 得全部较小阶。

## 结论的传递

在 (3)–(4) 先按上述位置平均。所有磁矩项在体积极限收敛，可直接在平均之后对路径项取上极限。用 (2)、(5) 与 Hölder，记 $\xi=M/A^2$，得
$$
                   d_R/d_r\lesssim_p \xi^{1-1/p}+\xi.
$$
这里 $(u,v)$、$(u,y)$、$(v,y)$ 各自的联合律均受 $C f\otimes f$ 支配，而 $x,x'$ 的联合律受 $C g\otimes g$ 支配。由普通配对 $\xi\lesssim1$，证得 (1)。末端的连续结论先在每个固定倍率取极限，再使倍率趋零；两团有正距保证四点由跨团二点乘积支配。
