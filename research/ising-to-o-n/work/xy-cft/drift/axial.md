# 真易轴的二阶响应与正交亏损的一阶响应

**研究推导，待复核。** 三维临界自由 XY，$\beta_\chi$。对易轴耦合在零处求导。普通二点的前两阶和两色亏损的一阶都可由实际时间估计，不先给 $\sum K$ 相对于末壳的上界。记号中零场 $G$ 用点积，$X,Y$ 分别是实第一、第二分量。

## 两个有限图公式

先在任意有限零场铁磁 XY 图，$z_i=e^{\mathrm i\theta_i}$。把概率权乘
$\exp(\sum_i h_i\cos 2\theta_i)$ 后归一，记期望为 $E_h$，记
$$
 A_h(a,b;c,d)=E_h[X_a X_b]\,E_h[Y_c Y_d]
                         -E_h[X_a X_b Y_c Y_d].
$$
四枚外端都允许非负线性组合。以下导数 $\partial_i$ 在 $h=0$ 取，$A=A_0$。记 $G_{ab}=E_0[z_a\bar z_b]$，$\mu_{ab}$ 为同总质量的普通桥，$T$ 为[绝对时间](triangle.md#两处时间切口)，$G^q$ 为删去该路的二点，$q=1-T$，外腿也乘半径。定义
$$
        L_i(ab;cd)=\int T_i\,(G_{cd}-G^q_{cd})\,d\mu_{ab}.
$$
有
$$
 \boxed{\begin{aligned}
    4A(a,b;c,d)&=\int (G_{cd}-G^q_{cd})\,d\mu_{ab},\\
    4\,\partial_i A_h(a,b;c,d)
             &=L_i(ab;cd)-L_i(cd;ab).
 \end{aligned}}                                                       \tag{1}
$$

另外对 $i\ne j$，有
$$
 \boxed{\begin{aligned}
       \partial_i E_h[X_a X_b]
             &=\tfrac12\int T_i\,d\mu_{ab},\\
       0\le \partial_i\partial_j E_h[X_a X_b]
             &\le \tfrac12\int T_i T_j\,d\mu_{ab}.
 \end{aligned}}                                                       \tag{2}
$$
同点的二阶导恒零。第一式换成 $Y$ 要添负号，第二式保持不变。

(1) 首式在实色表示中先抽第一色路，余下第二色，再用[指定一色的普通桥](../../large-charge/eulermoment.md#从任意多点到算子范数)乘回二点单位得到。也可在复腿展开中逐个配对，两条异色路的交叉项相消。由总荷筛选与[一处时间切口](../pressure/mass.md#在原测度保留一条配对)，
$$
    4\partial_i E_h[X_a X_b]= C(a+b-2i)=:H_i(ab)=2\int T_i\,d\mu_{ab},
$$
其中 $C$ 为零场复荷矩。写
$$
       Q_i(ab;cd)=\tfrac12\{C(a+b+c-d-2i)+C(a+b+d-c-2i)\}.
$$
同样展开 $X_a X_bY_cY_d$ 并筛选总荷，得
$$
  8\partial_i A_h
      =H_i(ab)G_{cd}-G_{ab}H_i(cd)-Q_i(ab;cd)+Q_i(cd;ab).
$$
在 $Q_i(ab;cd)$ 中读两枚 $i$ 标签接到的两条路。都接向 $a,b$ 的部分恰为
$2\int T_i G^q_{cd}\,d\mu_{ab}$。若分别接一枚第一组、一枚第二组的标签，交换两组源后仍取相同的两条路，余下两条外腿的读数不因对调符号而变。四种混合选择均有同一个系数 $1/2$，故在差中消失。这就证明 (1)。

对 $i\ne j$，再置
$$
 \begin{aligned}
   K_{ij}&=C(2i-2j),\\
   R_{ij}(ab)&=\tfrac12\{ C(2i-2j+a-b)+C(2i-2j+b-a)\}.
 \end{aligned}
$$
有 $4\partial_i\partial_j E_h[X_a X_b]=R_{ij}(ab)-K_{ij}G_{ab}$，由 Ginibre 余弦不等式非负。记 $\pi_{ii;jj}$ 为两枚 $i$ 正腿接上两枚 $j$ 负腿的全部实际配对，质量为 $K_{ij}$。读完两条路后还以 $q$ 表示平方振幅。则
$$
    R_{ij}(ab)-K_{ij}G_{ab}
       =2\int T_i T_j\,d\mu_{ab}
           -\int (G_{ab}-G^q_{ab})\,d\pi_{ii;jj}.                   \tag{3}
$$
确实在 $C(2i-2j+a-b)$ 中，$a$ 若不与 $b$ 配对，则 $a$ 必接到 $j$，一枚 $i$ 接到 $b$，另有一条从 $i$ 到 $j$ 的路。两处双标签有四种选择。反向中段得到 $a\to j\to i\to b$ 的两个按次序的时间标记。另一项反序，两种次序之和给 $T_i T_j$。若 $a$ 与 $b$ 配对就得到 $\int G^q_{ab}\,d\pi_{ii;jj}$。此计算与 (1) 在外腿重合时同样按标签进行。由余图单调性得 (2)。同点二次导只须注意 $\cos^2(2\theta_i)$ 除常数外是四荷。

## 各阶时间的常数

回到三维全格。取 $3/2<\rho<3$，记
$$
   b_r=\sqrt{C(2\cdot0-2r e_1)},\qquad
   B_R=\max_{1\le r\le R}(r/R)^\rho b_r,\qquad
   g_R=R^{-3}\sum_{x\in Q_R}G_{0x},\qquad \Gamma_R=R^3 B_R .
$$
$a,b,c,d$ 均取支在固定倍率大盒内、每点不超过 $C R^{-3}g_R^{-1/2}$ 的稠密窗。给定固定大盒 $S=Q_{C R}$，有
$$
            \int [T(S)/\Gamma_R]^m\,d\mu_{ab}\le (C m)^{C m}
                                   \qquad(m\ge1).                   \tag{4}
$$
这里 $T(S)=\sum_{i\in S}T_i$，常数可依赖 $\rho$。同样适用于任意有限自由子图。与[有限桥任意阶 (3)](../../large-charge/finitebridge.md#任意集合)相比，这里只须稠密端窗，而且允许 $\rho$ 靠近三。给出修改。

对标记 $x_1,\ldots,x_m$ 两两间距至少 $l$ 且离固定端点 $u,v$ 也至少 $l$ 时，$1\le l\le C R$，有
$$
 \int\prod_j T_{x_j}\,d\mu_{uv}
     \le (Cm)^{Cm}
       \left[G_{uv}+g_R(1+R/l)^3\right]
                   \left[B_R(1+R/l)^\rho\right]^m .                 \tag{5}
$$
右侧 $G$ 用全格。若 $l\le C_1(m+2)^4$，用 $T_i\le1$，因 $B_R\gtrsim R^{-\rho}$ 而成立。否则每种标记次序在各切口交替换向，保留两枚普通端与 $m$ 枚双荷，放开配对只增大，按 $m!$ 种次序求和。用[互离标记 (2)](barrier.md#互离标记)的等长辅助偶极展开，取辅助长度
$h=\lfloor l/(C_*(m+2)^4)\rfloor\ge8$。双荷取 $b_{\lfloor h/8\rfloor}\lesssim (Cm)^C B_R(1+R/l)^\rho$，普通一对取 $G_{0,h e_1}\lesssim (Cm)^C g_R(1+R/l)^3$。两普通端可互近，只在它们直接经普通配对时须把这一对的权改成 $G_{uv}$，只发生一次，计数与其它支付不变。即得 (5)。

固定 $u,v$ 先分格，取 $m(3-\rho)\ge12$。设边长 $r$ 的格块为 $D$，$r$ 为二幂，取二幂 $M\asymp(C_2m)^{C_3}$。当 $r\ge M$ 时令 $l=r/M$。按各点 $T_i$ 的归一权在 $D$ 独立抽 $m$ 次。若符合 (5) 的分离条件概率不足一半，则某座边长 $l$ 的子块至少承载 $c/m^2$ 比例的总时间，见[按访问次数放回抽样](../../large-charge/finitebridge.md#任意集合)。否则 $T(D)^m$ 至多是分离位置乘积和的两倍。

于是对 $r\le C'R$ 归纳得
$$
       \int T(D)^m\,d\mu_{uv}
           \le (Cm)^{Cm}(G_{uv}+g_R)
                      \Gamma_R^m(r/R)^{m(3-\rho)-3}.                \tag{6}
$$
确实代入 (5) 后分离项满足同阶上界，所有 $M$ 的损失已放入 $(Cm)^{Cm}$。子格和取归纳界后仅乘
$(C m^2)^m M^{6-m(3-\rho)}$，选 $C_3,C_2$ 大使该数小于 $1/2$。$r<M$ 由 $T(D)\le r^3$ 与 $\Gamma_R\gtrsim R^{3-\rho}$ 直接成立。用一座 $r\asymp R$ 的格块覆盖 $S$，对两端乘窗求和，$\sum_{u,v} a_u b_v (G_{uv}+g_R)\lesssim1$。低阶用 Hölder 即得 (4)。

## 按真实亏损计价

对所有上述端窗，允许只取这些窗的部分。用 $\log_+ u=\max(\log u,0)$。有
$$
 \begin{aligned}
  \sum_{i\in S}\partial_i E_h[X_a X_b]&\lesssim \Gamma_R,
      &\sum_{i,j\in S}\partial_i\partial_j E_h[X_a X_b]
                   &\lesssim \Gamma_R^2,\\
  \sum_{i\in S} |\partial_i A_h(a,b;c,d)|
   &\lesssim \Gamma_R A(1+\log_+(1/A))^C.&&
 \end{aligned}                                                       \tag{7}
$$
在 $A=0$ 时右侧取零。导数后自由穷竭即给全格情形，涉及的 $h$ 只在 $S$ 变化。第一行来自 (2)、(4)。对第二行用 $0\le G_{cd}-G^q_{cd}\le C$，结合 (1)、(4) 及 Hölder，
$$
             \sum_{i\in S}L_i(ab;cd)
                       \lesssim (Cm)^C \Gamma_R A^{1-1/m}.
$$
交换两组再相加，$A>0$ 时取 $m=2+\lceil\log_+(1/A)\rceil$。若要求不同位置的 $h_i$ 改变方向不同，(7) 仍按变化率的最大值付费。特别在 $B_R\lesssim b_R$ 时，(7) 的剂量是 $1/(R^3 b_R)$。尚需把末式的相对损失及更高阶响应在该剂量上控制，才能直接转成高斯聚点处四阶亏损的极限变分。
