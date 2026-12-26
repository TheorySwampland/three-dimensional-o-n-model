# 触及远壁的根闭迹在原点附近的时间下尾

**研究推导，待复核。** 三维最近邻自由 XY，取 $\beta_\chi$。记 $Y_l$ 为二荷盒和，$X_l$ 为普通盒和，$a_l=X_l/l^3$，$L_l=\max_{2^j\le l}2^{3j/2}a_{2^j}$。沿给定列取
$$
                E=2+\log R+Y_{\lceil R^D\rceil}=R^{o(1)}
$$
其中 $D$ 固定充分大，以下距离至多 $R^8$。只用[多标记上界的局部假设](../virial/variable.md#局部小盒和的列)。普通根闭迹 $\mu_{xx}$ 总质量一，$T$ 为[实际时间](../../non-gaussianity/interior/damping.md)，$T_A=\sum_{v\in A}T_v$。

有固定 $C_0,C$，对
$$
    1\le d\le h/4,\qquad h\le t E^{-C_0},\qquad
    h^{3/2}a_h=L_h,\qquad h\text{ 为二的幂}
$$
有
$$
   \boxed{\quad
       \mu_{xx}\{\text{离开 }x+Q_t,\
                     T_{x+Q_{C_0h}}\le d^{3/2}E^{-C_0}\}
              \le E^C\, t^{-3/2}\sqrt{L_d/L_h}.
    \quad}                                                          \tag{1}
$$
可固定充分大 $C_0$ 后再增大，右侧不随之放大。特别，若 $L_h/L_d$ 超过 $E$ 的足够大幂，右侧可比通常的 $t^{-3/2}$ 量级再省任意指定的 $E$ 的负幂。这个试验不预设两次相遇之间的步数。

## 非对称削弱图的触面

先取关于格点面 $P$ 对称的有限图。反射为 $\vartheta$，$x$ 在左半图内部。以 $q_i\in[0,1]$ 表平方半径，边强为 $J_{ij}\sqrt{q_iq_j}$，所有外腿含本点余半径 $\sqrt{q_i}$。写 $Z_q$ 为角配分，$K^q$ 为二荷二点，$\Pi^q_{xx}$ 为此图根闭迹的测度，总质量 $q_x$。若 $q$ 的改变全在左半图内部，则
$$
 \boxed{\quad
    \Pi^q_{xx}\{\text{触 }P\}
             \le\frac{\sqrt{Z_{q\vartheta q}Z_{\mathbf1}}}{Z_q}
                      \sqrt{K^{q\vartheta q}(x,\vartheta x)} .
        \quad}                                                      \tag{2}
$$
确实，用[实协方差 (5)](../../continuity/real-wick.md#反射图和二阶球谐)于给定面角 $\theta_P$ 的左半图。未触面的普通路不使用面产生的场腿，故所求量至多是
$$
        \mathbb E_q \left|\mathbb E_q[q_x z_x^2\mid\theta_P]\right|,
                  \qquad z_x=e^{\mathrm i\theta_x}.
$$
设左半配分为 $U_q$，保留面上的原权 $dm$。上式是
$Z_q^{-1}\int U_q U_{\mathbf1}|\mathbb E_q[q_xz_x^2\mid\theta_P]|\,dm$。
按 $U_{\mathbf1}$ 和其余因子 Cauchy，第一项平方积分给 $Z_{\mathbf1}$，另一项用两侧条件独立得到
$Z_{q\vartheta q}K^{q\vartheta q}(x,\vartheta x)$。

若改变仅在 $x+Q_{C_1h}$，$\operatorname{dist}(x,P)=t\gg C_1h$，则
$$
      0\le\log\frac{Z_{q\vartheta q} Z_{\mathbf1}}{Z_q^2}
                   \lesssim E t^{-3}\Big(\sum_v(1-q_v)\Big)^2.      \tag{3}
$$
在左右分别对所有改变的边强作线性插值。两参数的对数配分混合导是能量协方差的非负加权和。由[精确比较 (1)](../../embedding/energy.md#精确比较)，每一对远边的协方差至多为同侧各取两根同号端腿的四点的一半。先用 Ginibre 放大至全格，再在全格将同侧相邻端并至一点，由[一步换位 (3)](../../embedding/energy.md#有界电荷的局部换位)及二荷盒和得 $O(E t^{-3})$。每侧总边强改变至多 $C\sum(1-q_v)$，即证 (3)。两式允许取对称自由穷竭，所有比值仅改动有限多条边，路径上界可先用 Fatou。

## 一枚远二荷和一条近偶极

设 $p\in x+Q_d$，$h<|b-x|\le 2h$，$z=\vartheta x$。则
$$
         C(2x+p-2z-b)
            \le E^C\, t^{-3} a_h\,L_d/L_h .                        \tag{4}
$$
这里 $C(\cdot)$ 表示全格整数荷矩。说明如何从[对数多标记估计](../virial/size.md)直接取得两个不同尺度的系数。只在 $z$ 用一枚负二荷标记，分离尺度取固定小倍 $t$，正中心为 $x,p$，可能重合，只有一枚普通负端 $b$。沿用[标记的辅助偶极](../virial/forest.md#一枚标记的辅助偶极)和[标记的提取](../virial/size.md#提取全部标记)，以下均准许 $E^C$ 费用。

以 $L_t$ 作同号源的共同单位。在 $z$ 置入背景偶极 $v-z$，$v=z+s e_1$，$W=G(v-z)$，其中 $s$ 按[短偶极 (3)](../virial/size.md#同时置入短偶极)选取，$L_s\ge E^{-C} L_t$。在 $z,v$ 的负标签权分别用 $L_s t^{3/2}/L_t,\ W t^{3/2}/L_t$。若 $L_t$ 本身不超过该文门槛，则不置背景，直接在 $z$ 用两枚权 $t^{3/2}/L_t$ 的普通标签。另加各正中心的辅助外点，仍取 $L_t$ 的实现半径。

只改普通负端 $b$ 的权为 $h^{3/2}/L_t$，以 $h$ 作其距离下界的单位。于是到 $x,p$ 的每份一腿乘权时，该端贡献至多 $C L_h/L_t$。在任意两负标签中，取较短距离的历史比即可与[两腿式 (3)](../virial/forest.md#一枚标记的辅助偶极)的正侧比值相乘，得到对任意正中心 $a,a'$ 的上界 $E^C L_{1+|a-a'|}/L_t$。单腿下界仍由额外外点保证。先安放 $x$ 再安放 $x,p$，同号比给 $E^C L_d/L_t^2$。只取所需的三枚负标签，乘回背景并除源权重，所得为
$$
       E^C\frac{L_d}{L_t^2}\,
             \frac{L_t^3}{t^3 h^{3/2}L_t}
             = E^C t^{-3}a_h L_d/L_h .
$$
无背景时最后一枚分母 $L_t$ 可由 $E^C$ 补上。这证明 (4)。

## 测试桥的交换

取 $w$ 为 $x+Q_d$ 内均匀概率，$g$ 为 $h<|b-x|\le 2h$ 的均匀概率。由 $h$ 的纪录性，$G(w,g)\asymp a_h$，见[普通纪录的固定倍率比较](../winding/record.md#两方向的纪录传递)。对另加的 $w\to g$ 普通桥 $\Gamma$，只取
$$
       V(\Gamma)\subset x+Q_{C_1 h},\qquad
                     T_{\mathbb Z^3}(\Gamma)\le E^{C_2} h^{3/2},
                                                                    \tag{5}
$$
其中 $C_1,C_2$ 充分大固定。记此测试质量在平方半径 $q$ 下为 $B(q)$。

若 $\sum_{v\in x+Q_{C_1 h}}(1-q_v)\le d^{3/2}E^{-C_0}$，则 $B(q)\gtrsim a_h$。先在全图用[六面上界](../drift/image.md#不损失的方向)，离开 (5) 该盒的质量至多为 $C a_h/C_1$。对 $v$ 在此盒内，记 $H_v=\langle z_v^2\bar Z_w\bar Z_g\rangle$，则
$$
      H_v\le E^C a_h d^{-3/2},\qquad
      \sum_{v\in x+Q_{C_1 h}}H_v\le E^C a_h h^{3/2}.
$$
由[普通无限臂一访 (2)](../virial/charge.md#所有尺度)，
$H_v\le P(v,w)G(v,g)+G(v,w)P(v,g)$，在所需距离内 $P(v,i)\le C\sqrt E(1+|v-i|)^{-3/2}$。故首式只须再用 $a_d\lesssim(h/d)^{3/2}a_h$，次式用 $\sum_v P(v,w)\lesssim\sqrt E h^{3/2}$ 及 $\sum_v G(v,w)\lesssim X_h$，和均在该盒。到达数积分由[单访计重 (6)](../../large-charge/twotrail.md#单点次数与访问概率)受 $C H_v$ 控制，故 (5) 次项上截损失可忽略。最后对每条留下的步列，换图的下界是乘 $\prod q_v^{N_v}$，$N_v$ 为到达数；相对时间固定时实际时间只减小。用 $H_v$ 的逐点界支付损失，取 $C_0$ 足够大即得。

现在以距 $x$ 为 $t$ 的一个坐标面 $P$ 作目标，六面并界即可。将该面触及且低停留的质量乘 $c a_h$，先读根闭迹 $\sigma$，在余图上按 $B(1-T(\sigma))$ 加入测试桥；再交换读取次序，舍去低停留筛选。由[同图时间切口](../drift/triangle.md#两处时间切口)的相同绝对密度，得到上界
$$
 \int_{(5)} \Pi^{q}_{xx}(\text{触 }P)\,d\mu_{wg}(\Gamma),
                         \qquad q=1-T(\Gamma).
$$
由 (2)–(3)，当 $C_0$ 充分大使 $E^{1+2C_2}(h/t)^3\le1$ 时，被积函数至多为 $C\sqrt{K^q(x,\vartheta x)}$，此处用 Ginibre 消去镜像一侧的额外削弱。Cauchy 后把 (5) 的限制放开，平方上界为
$$
      C a_h \int K^{1-T(\Gamma)}(x,\vartheta x)\,d\mu_{wg}(\Gamma)
         \le C a_h \sum_{p,b}w_p g_b C(2x+p-2\vartheta x-b).
$$
末步仅将同图指定配对放开。代入 (4)，开方并除回 $c a_h$ 即得 (1)。所有交换可先在关于当前面反射对称的有限自由盒中进行，再对固定位置穷竭。对测试桥所需的全图下界在充分大的盒已成立，其它上界只用全格关联，或放开留盒步列后用 Ginibre。

(1) 仅就一枚带根闭迹而言。若 $L_h$ 在一段长区间内几乎不变，该段本身尚不能给出 (1) 的相对小量。
