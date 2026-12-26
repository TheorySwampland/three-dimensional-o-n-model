# 两种磁窗的折点没有缺项

**原格推导，待复核。** 取[两窗混合](../twoleg/mixture.md)的 W、H 和共同镜距 $h$。给出原格上同阶混合项的对数凹界，以及在每个极限折点上两种主项间反射内积的下界。只改一枚腿时，付费的幂次不随背景荷数变大。此处不要求固定剂量检验。

## 固定阶数下逐个换腿

$A,B$ 为任意两只非负概率窗的复自旋读数，位于同一格点反射面的一侧。$\vartheta$ 反射位置，记
$$
           N_{a,b}^2=E[A^aB^b\vartheta(\bar A^a\bar B^b)] .
$$
对固定 $j$，有
$$
 \boxed{\qquad N_{j-b+1,b-1} N_{j-b-1,b+1}
                           \le C_j N_{j-b,b}^2
                     \qquad(1\le b<j).\quad}                       \tag{1}
$$
同样有 $N_{a-1,b}N_{a+1,b}\le C_a N_{a,b}^2$ 及对 $b$ 的版本。

在有限自由图上用四枚新的普通角 $o_A,o_B,o_{A'},o_{B'}$，各按对应窗的概率权乘 $\epsilon$ 接到原图，撇号表示相应镜像。以 $C(P)$ 表此增广零场图的复荷矩。置
$$
        P_b=(j-b)(o_A-o_{A'})+b(o_B-o_{B'}).
$$
在 $C(P_{b-1})C(P_{b+1})$ 的[双定向表](../../switch/identity.md#定向数)中，和向不变，差向标签为
$$
                       2(o_A+o_{B'}-o_B-o_{A'}).
$$
按差向的局部配对给出四条有标号轨道。四个端点及轨道终点关系是两侧各两点、各点度二的二部多重图，因而可选两条互不共端的轨道。反转这两条轨道，将相应两端标签逐个翻号，差荷变为零。在输出中仍保留各处一枚正标签和一枚负标签，配对因子和同点阶乘不变。固定被选的标号后可逆，放开输出限制并按标号求和，得到
$$
                   C(P_{b-1}) C(P_{b+1})\le C C(P_b)^2 .
$$
按[虚点提取](../twoleg/angle.md#两项无条件的形状约束)，$C(P_b)$ 的 $\epsilon^{2j}$ 首项为 $2^{-2j}N_{j-b,b}^2/((j-b)!b!)^2$。除回共同幂次即得 (1)。只变一处次数时差向是两条同起同止的轨道，翻其中一条即可。各变量也可直接先附加公共正倍数。若用全格角律，最后取自由穷竭。

## 折点的背景

沿[坏纪录轮廓](../twoleg/profile.md)取 $M\to\infty$，令 $A=U_d,B=U_D$ 为两个同心立方体上的均匀概率磁窗，
$$
      d=h M^{-\alpha+o(1)},\qquad D=h M^{-\beta+o(1)},
                   \qquad 0<\beta<\alpha ,
$$
且 $d\to\infty$。用 $a_h=\sqrt{G(h e_1)}$。写
$$
  V=A+M^{-v}B,\qquad n_j=\|V^j\|_{\vartheta_h},\qquad
  e_j(v)=-\lim\log_M(n_j/a_h^j),\qquad z_j=e_j-e_{j-1}
$$
如[混合式 (1)–(2)](../twoleg/mixture.md#一族磁窗)，对全部固定项取共同子列。称 $b$ 活跃，若 $M^{-bv}N_{j-b,b}=n_j M^{o(1)}$。在任一折点 $v>0$，由 (1) 若 $b,b+m$ 活跃，则两者之间每个整数也活跃。此外
$$
      H=M^{-bv} A^{j-b-m} B^b
              \quad\text{满足}\quad
                    \|H\|_{\vartheta_h}=n_{j-m}M^{o(1)} .          \tag{2}
$$
确实 $e_j$ 左右导数分别是最大、最小的活跃下标。由 $z_l$ 的斜率只能为零或一，降一阶后左导数至多减一，右导数不增。因此 $e_{j-m}$ 的左导数不小于 $b$，右导数不大于 $b$。再由 (1)，本阶 $b$ 活跃，得 (2)。

## 有共同背景的内积

写 $P=H A^m,\ Q=H B^m$，两向量间内积及范数都按上述镜面计算。则
$$
 \boxed{\qquad
 \frac{E[P\vartheta_h\bar Q]}{\|P\|_{\vartheta_h}\|Q\|_{\vartheta_h}}
                  \ \ge\ M^{-mv-2p_m(\alpha+\beta)+o(1)} .
         \qquad}                                                    \tag{3}
$$
$p_m$ 是[同号团磁极限主幂](../multiplication/exponent.md)。若 $m=1$，只损失 $v+2\Delta(\alpha+\beta)$，不含 $j$。以下省去 $\vartheta_h$ 的下标，窗标签仍按每次出现独立取位。

先对背景和新增腿逐个取定位置。在[双份 Ginibre 乘积下界](../../infrared/charged.md#证明)中，背景为 $H-\vartheta H$ 的标签表，增量为 $mA-m\vartheta B$ 的标签表。把位置全取平均，用 Cauchy 将两个增减后的矩的乘积移至外面，得到
$$
 E[P\vartheta\bar Q]\ E[H\bar A^m\vartheta(\bar H B^m)]
              \ge \|H\|^4\big(E[A^m\vartheta\bar B^m]\big)^2 .       \tag{4}
$$
这里 $H$ 中的常数在两侧次数相同。背景标签的两边也独立取位。

反向那项的两个反射范数满足
$$
 \begin{aligned}
    \|H\bar A^m\|
        &\le C_j\sum_{l=0}^{m\wedge(j-m)}
                       a_h^{m-l} a_d^{2l} n_{j-m-l},\\
    \|H\bar B^m\|
        &\le C_j\sum_{l=0}^{m\wedge(j-m)}
                       a_h^{m-l} a_D^{2l} n_{j-m-l}.               \tag{5}
 \end{aligned}
$$
在平方中按[真实配偶分组](../stress/ring.md#保留真实配对)。新增反号腿有 $m-l$ 枚直达镜像新增腿，每对付 $C a_h^2$。其余在各自一侧接 $H$ 的 $l$ 枚腿。第一行每对至多付 $C a_d^2$，第二行每对至多付 $C a_D^2$，由新增腿的盒二点行和，另一端位置任意。剩余 $H$ 腿仍按原窗独立求和，所余常数至多为这些腿在 $V$ 展开所带的常数，因为 $M^{-v}\le1$。故剩余配对最多付 $n_{j-m-l}^2$ 的固定倍，开方即得 (5)。

用 $0\le z_l\le z_{l+1}$ 有
$$
         n_{j-m-l} n_j\le a_h^{m-l} n_{j-m}^2 M^{o(1)}
                              \qquad(0\le l\le m\wedge(j-m)).
$$
将 (5) 两行相乘，对 (4) 的第二因子作反射 Cauchy，并用 $\|P\|\|Q\|=M^{mv+o(1)} n_j^2$，得
$$
     \frac{E[P\vartheta\bar Q]}{\|P\|\|Q\|}
       \ge M^{-mv+o(1)}
           \frac{(E[A^m\vartheta\bar B^m])^2}{(a_d a_D)^{2m}} .     \tag{6}
$$
这里已用 (2) 消去背景。因为 $a_d,a_D\gtrsim a_h$，(5) 的各项都可用最大 $l$ 的费用或放宽至 $l=m$ 的费用计算。

最后在两窗之间放一座半径 $\eta h$ 的中介窗 $T$，中心在镜面，$\eta$ 是充分小的固定数。按[原格一侧的乘积下界 (2)](../multiplication/lower.md#原格一侧的乘积下界)所用的 Gram 证明，
$$
     E[A^m\vartheta\bar B^m]
          \gtrsim a_h^{-2m}
                      E[A^m\bar T^m]\,E[T^m\vartheta\bar B^m].
$$
两端都可以比中介窄。确实给定两端各自的 $m$ 枚位置，对中介中每个分离点表，两个磁矩各自至少为本身中介平均的固定倍，所有点表又有相应上界。两者均用[同号团远模板 (2)](../winding/template.md#不用正场检验的任意同号内团与远磁模板比较)。两份独立中介表重分组后仍有上界，故定向数的 Gram 及真实配偶分组照用，分母代价为 $C a_h^{2m}$。再独立平均两个窄窗位置即得上式。各单端的[原格下界 (1)](../multiplication/lower.md#一枚中介窗给全部同号团的统一下界)分别给 $(d/h)^{p_m+\epsilon}$ 与 $(D/h)^{p_m+\epsilon}$，已除各自的 $(a_d a_h)^m,(a_D a_h)^m$，对每个固定 $\epsilon>0$ 成立。送 $\epsilon\downarrow0$，(6) 给出 (3)。

(3) 没有保证角度趋零。多个折点间也不能把归一化内积直接相乘。若一块切换同时改变很多枚腿，$p_m$ 随 $m$ 超线性增长，尚不足以排除[局部计时](../twoleg/local.md)所要求的宽度损失。
