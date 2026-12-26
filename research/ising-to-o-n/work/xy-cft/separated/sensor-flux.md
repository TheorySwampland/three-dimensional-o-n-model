# 平面上平移与相似运动的交换

**条件推导，待复核。** 仍在[两个尺度的应力构造](sensor-tensor.md)的三个假设下。使用[两处得分](sensor-pair.md)的记号，实射线方向 $n$ 取单位长度，先在任意有限表上置
$$
 J_{ij}(n)=\sum_{B\in\mathcal B}\eta_B
     \big\{P_i(Bn) S_j[B y]-S_i[B y]P_j(Bn)\big\}.                 \tag{1}
$$
这里 $y$ 是作用速度的位置变量，$P_i,C_i,S_i$ 都指按未加权真场计算的随机得分。式 (1) 关于 $n$ 线性。它是反对称配对，且有以下三个性质。

* **无散度。** 任意有限表逐输出有 $\sum_j J_{ij}(n)=0$，这是全表平移及相似运动的总得分为零。故对任一分拆 $D=I\sqcup I'$，$\sum_{i\in I,j\in I'}J_{ij}(n)=0$。
* **无须选原点。** 同时把 $S_i[B y],S_j[B y]$ 换成 $S_i[B(y-z)],S_j[B(y-z)]$ 不改变 (1)，任意 $z$ 均可。确实
$$
        \sum_B\eta_B (Bn)_a(Bz)_b
           = n_a z_b+z_a n_b-\delta_{ab} n\cdot z
$$
关于 $a,b$ 对称。故 (1) 可以在两点间的任一处取原点，速度的费用至多随两点距离一次增长。
* **特殊共形平移差。** 在
$$
 A_{ij}(z)=\sum_k\big\{
      P_i(e_k)S_j[K_{e_k}(y+z)]-S_i[K_{e_k}(y+z)]P_j(e_k)
                            \big\}
$$
中有 $A_{ij}(z)-A_{ij}(0)=2J_{ij}(z)$。二次常向量部分由同一对称性为零，线性部分用 $\nabla K_e(z)=2\sum_B\eta_B(e\cdot Bz)B$。这里 $z$ 无须是单位向量。

## 固定法向

设 $l=M^4$，$0<c<1/8$。以零为根的 Palm 表在半径 $l$ 的球内保留全部普通点。令 $r_j=x_j-x_0$，
$$
       Z_M(n)= \frac{d_M}{2} E_{\rm Palm} E_{Y\mid\Phi,D}
           \sum_{0<|r_j|\le c l}(r_j\cdot n) J_{0j}(n)^\circ .
                                                                    \tag{2}
$$
圆圈表固定表下减均值。它是单位面积穿过平面的定向近对和，两种根取法各占一半。在 $n$ 法向切平面上，每对的根可从高度 $-r_j\cdot n$ 移至零，若 $r_j\cdot n>0$ 才能按根在负半空间、另一点在正半空间穿过平面。把交点限制在任意面积一的切向窗，平移根的体积恰为 $(r_j\cdot n)_+$。反向过面时取负号，仍将所选根移回插入点。故两种根各半给式 (2)。

有
$$
  \boxed{\quad
      \mathcal U
           = 2\int_{\mathbb S^2} [Z_M(n)]_3\,\frac{d n}{4\pi}
                           + O_J(M^{-J})
           = \frac23\sum_{a=1}^3 [Z_M(e_a)]_3+ O_J(M^{-J}) .
         \quad}                                                   \tag{3}
$$
可对任一固定法向的结果取空间旋转标量部分，再乘二取得同一信号。$\mathcal U=-2\operatorname{tr}T$。与[薄壳的近对](sensor-tilt.md#只用跨中面的近对)相比，(3) 无大球半径，三阶系数只用固定方向的局部表。若约定的分离外测已作空间旋转平均，则不必对法向再平均。

## 整个应力的第一矩

实际有比 (3) 强的等式。以 $a,b\in\{1,2,3\}$ 表空间分量，定义
$$
 \mathcal J_{ab}
     = d_M E_{\rm Palm}E_{Y\mid\Phi,D}
               \sum_{0<|r_j|\le cl} r_{j,b} J_{0j}(e_a)^\circ .
$$
则
$$
          \boxed{\qquad T_{ab}=-\tfrac16[\mathcal J_{ab}]_3
                                      +O_J(M^{-J}).\qquad}          \tag{4}
$$
取迹给 (3)，而且每个固定方向有 $[Z_M(n)]_3=-3T_{ab} n_a n_b +O_J(M^{-J})$。此处重复分量指标求和。整张矩阵都只用常平移、伸缩和转动的单点得分。

**证明。** 下文 $\doteq$ 表示三阶系数的误差可为 $O_J(M^{-J})$。按[有限维方程](sensor-tensor.md#应力的构造)取 $A^M=[C^M-D^M_{(\cdot\,\cdot)}]_3$，括号只对最后两个指标取平均。取
$$
       \Xi_{a\alpha\beta s}=\sum_B\eta_B B_{\alpha a}B_{\beta s}
          =\delta_{\alpha a}\delta_{\beta s}
           +\delta_{\alpha s}\delta_{\beta a}
           -\delta_{\alpha\beta}\delta_{as}.
$$
由[与精确解的距离](sensor-pair.md#收敛到固定插入)，$A^M$ 的前两个指标对称至所需精度，因此
$$
           -6 T_{ab}\ \doteq\ 2\Xi_{a\alpha\beta s}
                                          A^M_{\alpha\beta s b}.    \tag{5}
$$
固定 $a,\alpha$ 时，$(\beta,s)$ 为指标的 $\Xi$ 是相似速度矩阵。固定 $a,\beta$ 时对 $(\alpha,s)$ 亦然。

对有根对量 $L_{0j}$，记
$$
        \langle\!\langle L\rangle\!\rangle
          =\left[d_M E_{\rm Palm} E_{Y\mid\Phi,D}
                     \sum_{j\in D} L_{0j}^\circ \right]_3 .
$$
以下每项允许先限 $|r_j|\le c l$，再换根，随后恢复求和。理由是[后验替换与远项消去](sensor-pair.md#两点检验)也适用于任意固定次数的单位速度。换根用到的项全部在空间中心反演下为偶，因此一阶平移误差仍有镜奇增益。写 $P_j^\beta=P_j(e_\beta)$，$C_j^{\beta s}=C_j(e_\beta\otimes e_s)$，$r=r_j$。把[两个速度的系数](sensor.md#局部多项式)中第一点的 $W_0$ 换成单点条件得分，展开关于第二点的局部坐标，得
$$
 \begin{aligned}
   2[C^M_{\alpha\beta s b}]_3
    &\doteq
       \langle\!\langle P_0^\alpha
            (P_j^\beta r_s r_b+C_j^{\beta s} r_b+C_j^{\beta b} r_s)
                            \rangle\!\rangle,\\
    [D^M_{\alpha\beta s b}]_3
    &\doteq \langle\!\langle C_0^{\alpha b}
                         (P_j^\beta r_s+C_j^{\beta s})
                            \rangle\!\rangle .
 \end{aligned}                                                     \tag{6}
$$
第一行略去 $P_0^\alpha S_j[e_\beta(y-x_j)_s(y-x_j)_b]$，因为换根后平移得分求和为零。两式中原定义的被减项不含本点报告，其与 $W_0$ 相乘后在给定真场下积分为零。

将 (6) 代入 (5)。$\Xi D^M_{\alpha\beta s b}$ 因第二速度为相似运动恰为零。在其余各项中
$$
 \Xi_{a\alpha\beta s}
 \langle\!\langle
        P_0^\alpha C_j^{\beta b} r_s -
        C_0^{\alpha s} C_j^{\beta b}
           \rangle\!\rangle
   \ \doteq\
  -\Xi_{a\alpha\beta s}
 \langle\!\langle
        C_0^{\beta b}(P_j^\alpha r_s+C_j^{\alpha s})
           \rangle\!\rangle=0 .
$$
这是换根后 $(\alpha,s)$ 所给相似速度的总得分。于是只余
$$
  \Xi_{a\alpha\beta s}
   \langle\!\langle r_b
          \big(P_0^\alpha(P_j^\beta r_s+C_j^{\beta s})
                      -C_0^{\alpha s}P_j^\beta\big)
                         \rangle\!\rangle .
$$
按 $\Xi$ 的定义及 $\alpha,\beta$ 的对称性恰是 (4) 所需第一矩。证毕。

## 真条件协方差的局部流

更强的是在对数据取任何平均之前，有一条带源的反对称流。给定全部输出 $Y$ 和点表 $D$，写 $C_*(U,V)=\operatorname{Cov}(U,V\mid Y,D)$，令
$$
 \begin{aligned}
    H_{ij}(u,v)&= - C_*(W_i[u],W_j[v])
                         + C_*(W_i[v],W_j[u]),\\
    \Gamma_{ij}(n)&=\sum_B\eta_B H_{ij}(Bn,B y).
 \end{aligned}                                                     \tag{7}
$$
这里 $u,v$ 均为全局相似速度。则逐输出有
$$
   \boxed{\quad
     \sum_j H_{ij}(u,v)= S_i[[u,v]],\qquad
     \sum_j\Gamma_{ij}(n)=3 P_i(n) .
   \quad}                                                         \tag{8}
$$
与 (1) 相同，$\Gamma$ 不依赖原点，关于 $i,j$ 反对称。证明 (8) 时，在给定固定输出后，按 $v$ 同时移动所有输入并重新计算 $W_i[u]$。由全场相似不变性，积分不变，微分给
$$
        \sum_j C_*(W_i[u],W_j[v])
                         =-E[\mathcal D_v W_i[u]\mid Y,D].
$$
交换 $u,v$ 取差，二阶似然导数抵消，而
$\mathcal D_v W_i[u]-\mathcal D_u W_i[v]=W_i[[u,v]]$，
括号约定为 $[u,v]=u\cdot\nabla v-v\cdot\nabla u$。最后用
$\sum_B\eta_B B^2=3I$。该证明也适用于包含指定探针的有限表。

不同于两点得分的乘积，(7) 的远对在**数据的每个预定有限阶均值**中已经是小量。确实只要一端有完整保护圈，就可直接用[条件协方差裁剪](../screen/crop.md#两种直接操作)。在有完整圈的局部表上，(7) 的近对也可改用共同小球内的条件律，误差同样任意小。此外
$$
  \boxed{\qquad
    T_{ab} =
       -\frac{d_M}{6}\left[
       E_{\rm Palm} E_{Y\mid\Phi,D}
                \sum_{0<|r_j|\le c l}
                     r_{j,b}\Gamma_{0j}(e_a)\right]_3
                      +O_J(M^{-J}) .
         \qquad}                                                   \tag{9}
$$
为此只需证 (4) 中把 $J$ 换成 $\Gamma$ 的差没有三阶系数至所需精度。由 (7)，差是 $W_0,W_j$ 的对应乘积在已知全表下的条件均值。若配上分离外测 $F$，用覆盖两点的完整圈及[探针卷积](sensor-tilt.md#改变后验的两项)，可将这个条件均值换成乘积本身。给定真场后不同点独立且各自均值为零，所以余项消失；$j=0$ 不出现。最后对有限个外测作共同移位即得 (9)。三阶常数项对确定常量为零，故式中省去固定表中心化。

(8) 与有限表上 $\sum_j J_{ij}=0$ 并不矛盾。二者对分离外测的区别小，并不允许在给定输出时忽略右端 $3P_i$。尤其以逐表零行和丢弃有限域所有边缘项，尚不能证明 (3) 的右端为零。
