# 一枚普通端和一枚硬场端在中间位置的真实首达

**条件推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的[非零全格距磁极限](../../../ising-to-o-n/work/xy-cft/normalization.md)。本页用[合并定向与物理直连](guest.md)分别处理一条到普通点、一条到场端的真实首段。允许外场有任意多组且不局限于平面。不用柱曲率或两壁平移不变性。给出中间点比普通端更靠近自身磁化尺度时的代价，最后保留尚未解决的同量级情形。

## 结论

普通图取全格自由穷竭，非负纵场 $h$ 支于 $Q_N$ 外，先取有限支撑。记
$$
  g_l=a_l^2=G_\infty(le_1),\qquad
  b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle_0,\quad
  d_l=b_l/g_l,\quad\Gamma_l=l^3 b_l .
$$
$G_\infty$ 是撤场全格复二点。取 $W=W_{\lfloor N/8\rfloor}$，并取 $S\le N/1000$，满足
$$
                      c_0 a_S\le W\le\epsilon_0 a_S .              \tag{1}
$$
$\epsilon_0$ 为[内区同号比较](../../../ising-to-o-n/work/xy-cft/pressure/marked.md#在真实场路标一点后附近的余图响应有额外融合幂)的小常数，$c_0>0$ 固定。充分大 $N$ 可在 $S\le N/1000$ 中取满足上侧的最大半径，按正边界下界、固定倍率比较和 $W\to0$ 得下侧及 $S\to\infty$。

取 $x\in Q_{\lfloor N/100\rfloor}$，$1\le D=|a-x|_\infty\le S/10$。按实色横向路 $\mu_{ah,h}$ 从 $a$ 至全部纵场，保留实际时间。在位于 $x$ 的每枚时间切口 $v$，向前后分别读到距 $x$ 为 $D$ 的首次到达，计入切开的当次时间的对应部分，不计出口停留。取这两份时间之小者 $L(v)$。存在 $c,C>0$ 满足
$$
 \boxed{\quad
 \int\!\!\int_{\{x_v=x\}}\mathbf1_{\{L(v)\le t\Gamma_D\}}\,
                         dv\,d\mu_{ah,h}
       \le C W b_D
            \left[\frac{d_S}{d_D}
                      + \left(\frac SD\right)^C t^c\right],
                   \qquad 1/\Gamma_D\le t\le1 .
 \quad}                                                             \tag{2}
$$
可先在有限自由盒取积，再读穷竭上极限。对所有有限场强和有限支撑统一，亦可顺次取场的覆盖及强场上极限。这里没有将普通端推到场端。例如 $S/D\to\infty$，只要 $t$ 低于 $D/S$ 的一个充分大固定幂，右侧相对 $W b_D$ 为同一小比值的严格正幂。$D/S$ 有正下界时 (2) 首项仍会占据整个单位。

## 增加一枚有限剂量体窗

设 $r\le c_1 D$，$r$ 充分大，取 $b=x+r e_2$。取一枚边长 $\lfloor S/10\rfloor$、中心为 $x+S e_1$ 的均匀体窗 $f$。写
$$
           H=h+v,\qquad v=(W/g_S) f.
$$
下面 $C_H$ 表示有场复荷矩。对 $|y-x|_\infty\le2S$，磁化 $m_H(y)\le C W$，由磁化次可加和撤场的行和界得到。沿 $v$ 积分也给
$$
                         \langle e^{X_v}\rangle_h\le C .             \tag{3}
$$
对于任意仅在 $x+Q_l$ 中作的平方振幅削弱 $p$，$l=\lfloor c_2 r\rfloor$，$c_2$ 充分小，仍有
$$
                          m_H^p(b)\ge c W .                        \tag{4}
$$
事实上在撤场削弱图中，从 $b$ 到 $\operatorname{supp} f$ 的普通二点仍至少 $c g_S$。由[任意端距的小盒命中 (1)](../../../ising-to-o-n/work/xy-cft/pressure/touch.md#任意端距比的小盒命中幂次与中间标记下尾)，原图二点中访问 $x+Q_l$ 的部分至多 $C g_S(l/r)^\gamma$，未访问的每条步列在削弱后不减。此下界可对所有 $p$ 一致使用，亦可直接用全删小盒的固定图给下界。在 $H$ 中只保留 $v$，分子一次项至少 $cW$，分母由撤场 Wick 至多常数，故 (4) 成立。

## 新窗没有破坏两荷与三荷的尺度

要用的是
$$
 \begin{aligned}
    C_H(2x)&\le C W^2 d_S,\\
    C_H(2x+b-a)&\le C W^2 b_D\,d_D/d_r .
 \end{aligned}                                                     \tag{5}
$$
这里 $b$ 指格点，带下标的 $b_D$ 才是二荷单位。不能直接将 $W$ 换成小盒 $Q_S$ 的全正磁化。

在原 $h$ 的增广图上把它的共同场点记作 $\star$，取一个负源
$$
           Z_\omega=z_\star/W+z_a/g_D+z_f/g_S,\qquad
           c(I)=\frac1{|I|!}\left\langle
                      \prod_{u\in I}z_u\,\bar Z_\omega^{\,|I|}
                                   \right\rangle_{\rm aug}.
$$
有 $c(x)\gtrsim1$，因为 $G_\infty(x-a)\gtrsim g_D$。同时
$$
         c(x,x)\lesssim d_D,\qquad c(x,b)\lesssim d_D/d_r .
$$
具体讲，对负源中两个场端、一个场端、零个场端，第一式分别用[场端的两种成本](../../../ising-to-o-n/work/xy-cft/amplitude/face.md#任意外场的六个半空间与二荷上界)及[一近一远三点 (3)](../../../ising-to-o-n/work/xy-cft/pressure/ghost.md#增广图内的输入)。负源为 $a,z$ 且 $z\in\operatorname{supp} f$ 时，分子至多 $C b_D g_S$。两个负端皆取自 $f$ 时分子至多 $C b_S g_S$，不要求它们之间分离。第二式分别用[同号二点](../../../ising-to-o-n/work/xy-cft/amplitude/split.md#结论)、[一枚场端的裂腿 (5)](../../../ising-to-o-n/work/xy-cft/pressure/holder.md#保留一根外腿的裂腿界)及[局部四腿 (4)](../../../ising-to-o-n/work/xy-cft/pressure/ghost.md#增广图内的输入)。这些式子允许普通负端取同一点。只保留 $z_\star/W+z_f/g_S$ 时，对应的 $c(x,x)$ 还至多为 $C d_S$。

由[同号稳定性的三腿式](../../../ising-to-o-n/work/xy-cft/pressure/marked.md#三枚正腿的同号比)，
$$
                       c(x,x,b)\lesssim d_D^2/d_r .
$$
说明怎样从该式回到 $H$。在 $C_H(2x+b-a)$ 的实际配对中，若 $a$ 接到一枚正腿，先标记三枚正腿的全部实际伙伴。接到 $v$ 的一腿改为在原位置的普通负标签，付 $v_z/2$，因显式异号配对的内积为二。接到 $h$ 的保留。抽取这些指定路时，余下所有未指定的 $v$ 场腿可以撤去，逐步列配分比只会增大。放开配偶限制后，所得各项由 $C W^2g_D c(x,x,b)$ 控制。如果 $a$ 自己接场，则最后读这条路，仅付当前磁化至多 $C W$。三正腿全接场的项按同一方法至多 $C W^3 c(x,x,b)$。因 $W^2\lesssim g_D$ 得 (5) 第二式。只取两枚正腿，同样在两项负源上用 $c(x,x)\lesssim d_S$ 得 (5) 第一式。全程只在未加 $v$ 的图上引用远场估计。

## 首达前缀上的换位

在 $x$ 读两枚正腿，各读至首次抵达 $x+\partial Q_l$，不计出口停留。两臂在同一张图中读出，当次出口分别为 $i,j$，传递权为 $d\nu_h$，余图为 $p$。取 $F$ 为两首段中较小时间至多 $t\Gamma_D$ 的指示。由[实际时间的切开与反转](../../../ising-to-o-n/work/xy-cft/amplitude/anchor.md#从移动两端得到固定标记)，(2) 左边至多为固定倍数的
$$
             \int F C_h^p(i+j-a)\,d\nu_h.
$$
这里保留了 $a$ 也去接场的项作为上界。由 Ginibre 及 (3)，此积分至多是
$\int F C_H^p(i+j-a)d\nu_H$ 的固定倍数。确实前缀权改变量是余图与原图各自加入 $v$ 的配分增益之比，分子至少一。再由 (4)，只须上估
$$
                       J=\int F C_H^p(i+j-a)m_H^p(b)d\nu_H
$$
然后除以 $W$。对[有限图式 (1)](guest.md#一枚接场普通腿的定向比较)用 $F\,d\nu_H$ 积分，仍以 $R_0,Q_0,Z_0$ 表相应的三项。由 (5) 和 $G_H^p(a,b)\lesssim g_D$，
$$
    R_0\le C g_D C_H(2x)\le C W^2 b_D\,d_S/d_D,\qquad
    Q_0\le C_H(2x+b-a)\le C W^2 b_D\,d_D/d_r .                        \tag{6}
$$
第一项直接接回两条去场的路。第二项放开首段后的配偶指派，$\pm a,\pm b$ 均在前缀区域外，故可以接回原荷表。

$Z_0$ 只含两条分别接至 $a,b$ 的真实直连。一起撤去 $H$，逐步列只会增重。故用[普通桥的两侧首达 (1)](../../../ising-to-o-n/work/xy-cft/amplitude/anchor.md#给定一枚中间点以后的单侧真实首达)得某个 $c_3>0$，
$$
                  Z_0\lesssim g_D b_r (t\Gamma_D/\Gamma_r)^{c_3}.
                                                                        \tag{7}
$$
该文以较近端距 $r$ 为首达半径，改用其固定比例 $c_2r$ 时同一证明成立。确实当 $t\Gamma_D/\Gamma_r$ 充分小时，证明实际使用的首达半径是 $r(t\Gamma_D/\Gamma_r)^\lambda$ 的取整，已小于 $c_2 r$。其余情形用一访上界。两个点的距离比可无界。上式的穷竭按该文的实际时间读法。

由 (1)、正规变化和 $r\le D$，有
$$
       Z_0/(W^2 b_D)\lesssim (S/D)^C (D/r)^C t^{c_3}.
$$
令 $r=\lfloor c_1 D t^\lambda\rfloor$，先取 $\lambda>0$ 足够小，使右侧至多 $C(S/D)^C t^{c_3/2}$。因 $\Gamma_D\le D^3$，可同时保证大 $D$ 时 $r$ 一致趋于无穷。又 $d_D/d_r\lesssim t^{c_4}$，$c_4>0$。用
$$
       J\le R_0+C[Q_0+\sqrt{Q_0(Z_0+R_0)}]
$$
即得 (2)。有界 $D$ 可由 $W b_D$ 的一访上界补齐，常数仅取决于已固定的参数。

## 保留下来的项

(6) 中 $R_0$ 含同一前缀在余图接回**两条场臂**的质量乘以 $G_H^p(a,b)$。即使只保留 $F=1$，该项也只付 $g_D W^2 d_S$。它在 $D/S$ 小时提供一个额外幂，和[远游的一侧估计](../../../ising-to-o-n/work/xy-cft/amplitude/guest.md#先读短臂)用到的对数及两平面假设不同。尚不能从 (2) 推出 $D\asymp S$ 时的相对下尾，亦未得到无标记贯穿在中段的占据下界。
