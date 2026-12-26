# 热标度极限的长波四阶系数严格为正

**条件定理，研究推导待复核。** 取三维最近邻 XY 的无序自由态，格距 $a=1/m\downarrow0$，实际逆温 $\beta_a<\beta_\chi$ 可变。使用[尖峰条件和全部重叠](union.md)，也可用能激活它的[带权列](activate.md#与带权条件的关系)。固定磁单位 $z_a=z(a)$，磁测试系数 $q_a=a^3 z_a$，满足 $m^3 X_m q_a^2\le C$，$X_m$ 是实际温度的磁盒和。假设有实际物理质量下界 $\liminf m\,m(\beta_a)>0$，磁场极限有一对非零的分离磁二点。此处括号内的 $m(\beta)$ 为[原格磁质量](../mass/threshold.md)。

对每个固定 $D<\infty$，磁盒和条件及固定倍盒比较给
$$
      a^3\!\!\sum_{\substack{x\in a\mathbb Z^3\\ |x|\le D}}
                        \widetilde G_a(x)\le C_D,\qquad
      \widetilde G_a(x)= z_a^2\langle z_x\bar z_0\rangle,\quad
                          z_x=e^{\mathrm i\theta_x}.                   \tag{1}
$$
临界磁单位升温（降低逆温）时亦由 Ginibre 保留上界。不需要局部平方积分一致有界。

令 $X$ 是完整欧氏净流极限。对每个实光滑紧支向量窗 $h$，有同一个有限数 $a_4>0$ 满足
$$
  \boxed{\qquad
        \operatorname{cum}_4 X(h(\cdot/L))
            =L^{-1}\!\left(a_4\int_{\mathbb R^3}
                       |\operatorname{curl}h|^4\,dx+O_h(L^{-2})\right).
                    \qquad}                                          \tag{2}
$$
格距先送零，再取 $L\to\infty$。对比[原格的隔离回路](../gauge/quartic.md#隔离回路)，固定格长的小回路下界在这里会随 $a$ 消失。下面用**真正宏观的带电磁腿**检测四阶系数，证明严格性，不计算该系数的数值。

## 反设与线性势

由[有隙四阶的指数聚簇](static.md#热侧-xy)，四阶核在总动量零的相对动量上实解析，所有实轴上的导数至多多项式增长。在[长波定阶的两次不等式](../gauge/quartic.md#定阶的两次不等式)中，这对平面波极限及伸缩展开已足够，因测试 Fourier 变换快速下降。该证明只用守恒、二对二正性、旋转、平移及解析性。四阶首项若非零，总次数必为 $4s$，$s\ge1$ 整数，次数四的项为[局部旋度形式](../gauge/quartic.md#总次数四时的局部形式)。旋转给单个 $a_4\ge0$。

若 (2) 中的严格性失败，首项至少八次或四阶核恒零。固定非零向量 $b$，取实光滑紧支 $A$ 在原点附近等于 $b\times x/2$。置
$$
      A_L(x)=L A(x/L),\qquad Y=X(A_L),\quad
      Y_a=X_a(A_L),\qquad V_a=\mathbb E Y_a^2 .
$$
$X_a$ 用精确线积分，以下格点公式也把 $L$ 固定在 $Y_a$ 内。反设给出
$$
                 \lim_{a\to0}\operatorname{cum}_4 Y_a
                       =\operatorname{cum}_4 Y=O(L^{-1}).              \tag{3}
$$
$V_a$ 本身无需对 $L$ 一致有界。此时[只用磁输入的长波四阶下界 (2)](lower.md#结论)已给 $\liminf_a\operatorname{cum}_4Y_a\ge c L^3$，与 (3) 矛盾。该短证只调用下节的 (4) 和正负配对。下面另保留有隙时用扣除真空后的多次带荷插入直接证明的办法。

## 含荷的和差 Gram

有限中性荷表 $u$ 的测度写 $d\mu_u$，总量 $C_u=\langle z^u\rangle$，按[外荷定义](fold.md#记号)除以真空配分。记 $Y_a$ 在两份流上的值为 $Y_1,Y_2$，$S=Y_1+Y_2$，$D=Y_1-Y_2$。对荷表 $u,v$ 及多项式 $F,G$，下列核半正定，
$$
 K((u,F),(v,G))=
    \int \overline{F(S)}G(D)\,
                        d\mu_{(u+v)/2}d\mu_{(u-v)/2}.                 \tag{4}
$$
非整荷的项为零。证明如[共同无向图的和差定向](../../../ising-to-o-n/work/continuity/cumulant.md#共同无向图)。两份余弦模型的有向箭头合并成有标号无向重图。每支箭头的原方向和加上副本反号后的方向正好给两份独立方向选择，边的共同权只看无向重数。前一份合格定向要有散度 $u$，后一份要有散度 $v$，两边分别给 $S,D$。取和得到同一无向图上两个数的 Gram。各图的顶点度自动要求 $u,v$ 奇偶相同。送无限自由极限只用有限边表矩。这也是[软标量侧的含荷核](../gauge/duplicate.md#和差核)在硬自旋上的对应式。

写 $H_n(y;v)$ 为 $\exp(ty-vt^2/2)$ 的第 $n$ 阶零点导数。定义
$$
              W_n(u)=\int H_n(Y_a;V_a)\,d\mu_u,\qquad W_0(u)=C_u .
$$
$\mu_{-u}$ 对应 $\mu_u$ 的流反号。因此对 $j=0,1,2$ 直接展开有
$$
\begin{aligned}
 K((0,H_2(\cdot;2V_a)),(2u,H_j(\cdot;2V_a)))
   &=2 E_j(u),\\
 E_0(u)&= C_u W_2(u)-W_1(u)^2,\\
 E_1(u)&= C_u W_3(u)-W_1(u)W_2(u),\\
 E_2(u)&= C_u W_4(u)-W_2(u)^2.
\end{aligned}                                                         \tag{5}
$$
例如 $j=2$ 用 $(Y_1+Y_2)^2(Y_1-Y_2)^2=(Y_1^2-Y_2^2)^2$。左端第一向量的范数平方是 $2\operatorname{cum}_4 Y_a$。

## 扣除真空后的标号估计

取固定个带 $\pm1$ 标签的磁词 $u$，所有位置在固定紧盒内，容许合点。记 $d$ 为保留重复标签时的点数，令
$$
       B_a(u)=\sum_{\pi}\prod_{(i,j)\in\pi}\widetilde G_a(x_i-x_j)
$$
遍及正负相配的部分配对。则对 $0\le n\le4$，
$$
                         z_a^d |W_n(u)|\le C B_a(u),                   \tag{6}
$$
常数与 $L\ge1$ 及充分小的 $a$ 无关，格距门槛可依赖 $L$。

先将 $W_n$ 换成
$$
    R_n(u)=\left.\partial_t^n\right|_0
           \frac{[\zeta_u;e^{tY_a}]}{\mathbb E e^{tY_a}},
                 \qquad \zeta_u=z^u .
$$
此为包含一枚整块标签 $\zeta_u$ 和 $n$ 枚流的联合累积量。可从
$\log(\mathbb E e^{tY_a}+s[\zeta_u;e^{tY_a}])$
先取一次 $s$ 导数得到。用光滑单位分解把每个流槽切成单位盒，在中心 $l\in\mathbb Z^3$ 的片上，$A_L$ 所需有限阶范数至多 $C(1+|l|)$，因 $A(0)=0$。固定一组中心，其与原标签盒的总直径记为 $D_0$。有
$$
 \left| z_a^d \operatorname{cum}
                 (\zeta_u,X_{l_1},\ldots,X_{l_n})\right|
        \le C B_a(u)e^{-cD_0}\prod_j(1+|l_j|).                        \tag{7}
$$

确实当 $D_0$ 大时，在某根轴上留一段长度至少 $c_n D_0$ 的空带，整块磁标签不分开。任一子矩跨此带减去两侧乘积后，用[反射隙](../mass/threshold.md#谱的下限)付指数因子。含磁标签一侧的反射范数乘 $z_a^d$ 至多 $C B_a(u)$ 再乘相应片的范数。按[任意磁点上界 (1)–(2)](point.md#两种磁输入)，在反射平方中，原标签间和镜像间分别保留部分配对，镜像距离至少一时的跨面因子 $\widetilde G_a$ 一致有界，用[坐标压缩和磁盒和](../../../ising-to-o-n/work/infrared/scale.md)即可。未配对标签付 $z_a(X_m/m^3)^{1/2}\le C$。得到反射平方上界 $C B_a(u)^2$。同一估计直接控制不跨隙的子矩，纯流端取普通固定阶矩界。每个被切的子矩按两侧独立展开，完全独立时联合累积量为零，其余每一项至少有一次跨隙误差。$D_0$ 有界时直接用矩估计。这就给 (7)，即使有流槽碰到真实磁点也成立。

指数求和给 $R_n$ 的 (6)。同一分片及聚簇对纯流四阶给 $\operatorname{cum}_4 Y_a$ 在每个固定 $L$ 的收敛。对随 $L$ 的一致性这里只需要
$\limsup_{a\to0}|\operatorname{cum}_4Y_a|\le C$
对全部 $L\ge1$，由 (3) 及有限区间的平滑测试上界可见。$W_n=R_n$ 于 $n\le3$，$W_4=R_4+C_u\operatorname{cum}_4Y_a$。因此 (6) 在每个固定 $L$ 后对充分小 $a$ 一致成立，**格距门槛可依赖 $L$**。以下先送格距，未要求先在全部 $L$ 上作格点通常收敛。

## 对双荷标签先积分

把 $d$ 枚磁标签分别限制在固定的闭包互离小球 $B_i$。设 $\mathbf x\in\prod B_i$，以 $d\mathbf x_a$ 记每槽权 $a^3$ 的格点求和。任取 $|\varphi|\le1$，在 (4) 的第二侧取向量
$$
             Z_j=\int z_a^{2d}\varphi(\mathbf x)
                           (2u(\mathbf x),H_j(\cdot;2V_a))\,d\mathbf x_a ,
                          \qquad j=0,1,2 .
$$
有 $\|Z_j\|_K\le C$。展开平方，两个独立的位置表为 $\mathbf x,\mathbf y$。所需的测度荷表分别是
$u(\mathbf x)+u(\mathbf y)$ 和 $u(\mathbf x)-u(\mathbf y)$，**每一份都只有 $2d$ 个一荷标签**。由生成函数，
$$
       H_j(Y_1\pm Y_2;2V_a)=
                    \sum_{l=0}^j\binom jl(\pm1)^{j-l}
                              H_l(Y_1;V_a)H_{j-l}(Y_2;V_a).
$$
两因子相乘时，若在同一份流上先作普通 Hermite 乘法，会出现 $V_a$。此处应一起展开。其双变量生成函数为
$$
   e^{sS+tD-V_a(s^2+t^2)}
     = e^{(s+t)Y_1-V_a(s+t)^2/2}\,
       e^{(s-t)Y_2-V_a(s-t)^2/2}.
$$
故积分只需 $W_l(u(\mathbf x)+u(\mathbf y))W_{2j-l}(u(\mathbf x)-u(\mathbf y))$，$0\le l\le2j$，没有额外方差。由 (6)，乘过 $z_a^{4d}$ 后绝对值至多
$$
             C\prod_{i=1}^d(1+\widetilde G_a(x_i-y_i)) .
$$
不同球之间的因子有界，同一球仅有 $x_i,y_i$ 两个点。在荷表的和中这两个点同号，按[正负部分配对 (1)](point.md#两种磁输入)不能配对，只有荷表之差会出现这一项。由 (1) 对两个位置表可积，证毕。

因此在 (5) 用 Cauchy，再取 $\varphi$ 为误差符号，有
$$
         \int z_a^{2d}|E_j(u(\mathbf x))|\,d\mathbf x_a
                      \le C\sqrt{\operatorname{cum}_4 Y_a}.           \tag{8}
$$
这一步若对单个双荷标签先取范数，再乘其归一化，会涉及 $C_{2u}$ 的不合适单位。先积分才只付 (1) 的一次可积代价。

## 随荷表的漂移必须可加

下文所有趋零先取 $a\to0$ 的上极限，再令 $L\to\infty$。选取四个点 $x,y,z,w$ 分别在闭包互离的开球内，写
$$
   q=x-y,\qquad r=z-w,\qquad q'=x-w,\qquad r'=z-y,\qquad
   u=q+r=q'+r',\quad v=q-r,\quad v'=q'-r'.
$$
位置差在本节表示单位荷之差。可选这些球使上列全部荷表的 $z_a^d C_u$（依各表取自身的 $d$）均在固定正上下界之间。确实二点有非零分离见证，各种四点按远移两对的聚簇也不恒零。每个相应核非负，按[互离解析图](chart.md)在互异点构形上实解析。有限个非零开稠集相交后缩球，用格点局部一致收敛即可。

写 $w_j(u)=W_j(u)/C_u$，$b_u=w_1(u)$，$\Delta_u=w_2(u)-b_u^2$。由 (6) 在这些球上一致有界。(8) 与 (3) 给
$$
        \Delta_u,\qquad w_3(u)-b_u w_2(u),\qquad
                    w_4(u)-w_2(u)^2\ \longrightarrow 0
                          \quad\text{于 }L^1(d\mathbf x_a).            \tag{9}
$$
各表均适用。特别 $w_j(u)-b_u^j\to0$ 于 $j\le4$。

对**固定点表**在 (4) 中选 $F(Y)=(Y-b_u)^2-2V_a$，有
$$
   K((u,F),(u,F))
       = C_u\big(w_4(u)-4b_u w_3(u)+6b_u^2 w_2(u)-3b_u^4
                                 +\operatorname{cum}_4Y_a\big).
$$
对角时两份流为 $u,0$，等式可直接用上述双变量生成函数。括号非负且由 (9) 在位置平均中趋零。另有
$$
   K((u,F),(v,1))=
       C_q C_r\big(\Delta_q+\Delta_r+(b_q+b_r-b_u)^2\big).
$$
这是因为两份流正是 $q,r$，两个漂移相加。$K((v,1),(v,1))=C_v$。在所选球上 $\sqrt{C_u C_v}/(C_q C_r)$ 一致有界，故 Cauchy 和 (9) 给 $b_q+b_r-b_u\to0$ 于位置 $L^2$。换 $v'$ 再做一次，得到
$$
                       b_q+b_r-b_{q'}-b_{r'}\to0 .                     \tag{10}
$$
至此没有要求四点的漂移有独立的点态极限。

## 两端的面积给出矛盾

现识别 $x-y$ 的单对漂移在任意上述开球上的分布极限。固定 $L$，$z_a^2 W_1(x-y)$ 与磁位置测试配对即为完整一次插入，按约定使用实净流。$z_a^2 C_{x-y}$ 在这些球上一致趋于严格正光滑核，(6) 给分子一致上界，故可先除后取分布极限。由 (7) 送 $L\to\infty$ 后可将 $A_L$ 换成整个空间的 $A_\infty(t)=b\times t/2$。在两端位置紧集上，远处各片按指数可和，故也允许对原点作任意固定平移。

记极限为 $D_b(x,y)$。由单位荷 Ward，常向量 $c$ 的净流插入除以二点后为 $c\cdot(y-x)$。用大盒截断线性势再送截断可见，远端误差仍由 (7) 控制。故
$$
       D_b(x+h,y+h)=D_b(x,y)+\tfrac12(b\times h)\cdot(y-x).
$$
于是 $D_b(x,y)-b\cdot(x\times y)/2$ 只依赖 $y-x$，对 $b$ 线性。其系数关于位移是一个轴向量分布，由完整正交群协变。它在非零位移上必为零。可先沿位移变量用径向紧支光滑近似恒等卷积，在离零紧集上所得向量对稳定该位移的全部正交变换仍协变。绕轴转动使它平行于该位移，过该轴的镜反射使其反号。因此
$$
              \lim_{L\to\infty}\lim_{a\to0} b_{x-y}
                         =\tfrac12 b\cdot(x\times y)
                                  \quad\text{按分布}.                 \tag{11}
$$
把 (11) 代入 (10)，迫使
$$
                  b\cdot((x-z)\times(y-w))=0
$$
在四个开球的直积上恒成立，和 $b\ne0$ 矛盾。故 (3) 不可能，得 (2)。

## 可比较的单位

以 $\Xi=\lim_{u\downarrow0}F_{\rm h}(u)/u^2$ 记同一热极限的二阶旋度系数。有隙及磁见证给 $0<\Xi<\infty$，见[质量表示](../bound/heating.md#结论)。故
$$
       \operatorname{cum}_4 X\big((\Xi L)^{-1/2}h(\cdot/L)\big)
        =\Xi^{-2}L^{-3}
                    \left(a_4\int|\operatorname{curl}h|^4+O_h(L^{-2})\right).
$$
在保持电荷单位的长度换算下，$a_4/\Xi^5$ 是严格正有限的不变量，可与[深 Higgs 同一比值](../gauge/coefficient.md#单位电荷下的比较量)比较。尚未证明二者相等，亦未证明 (1) 或热磁场见证对任意调温列成立。
