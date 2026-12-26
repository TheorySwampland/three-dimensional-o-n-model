# 用三线估计同时打开磁源和流源

**原格推导，待复核。** 三维最近邻零场余弦 XY。先在有限周期图推导，不要求磁窗和流窗分离。后半在[一次周期读数 (1)](single.md)下应用。这使得单尺度版本可以同时处理所有接触，且[磁空间局域流](single-field.md)不再需要标准柱曲率。

## 有限环面

在边长 $N$ 的周期立方体上取常逆温 $\beta$。给定非负磁源 $H_x$ 与实边表 $A$，记
$$
 \begin{aligned}
   Z_N(H;A)&=\int \exp\left(\sum_x H_x\cos\theta_x
                      +\sum_b\beta\cos(\nabla_b\theta-\mathrm i A_b)\right)d\theta,\\
   F_N(H)&=\log\frac{Z_N(H;0)}{Z_N(0;0)},\qquad
   P_N(A)=\log\frac{Z_N(0;A)}{Z_N(0;0)} .
 \end{aligned}
$$
$Z_N(H;A)/Z_N(0;0)$ 即[正 Laurent 系数的带源读数](fold.md#记号)
$[e^{\sum H_x s_x^1};e^{A\cdot I}]$。对第 $i$ 方向每一层的横向边表 $A_{i,t}$，记 $A_{i,t}^{\rm rep}$ 为把它在本方向所有层完全相同地重复，只读这些方向的边。

若 $A$ 只有一个方向 $i$，则对 $0<\lambda<1$，
$$
 \boxed{\quad
 \log\frac{Z_N(H;A)}{Z_N(0;0)}
 \le (1-\lambda) F_N\left(\frac H{1-\lambda}\right)
       +\frac{\lambda}{N}\sum_t
                  P_N\left(\frac{A_{i,t}^{\rm rep}}{\lambda}\right).
 \quad}                                                                \tag{1}
$$
磁源可以逐点变化。右端磁压强保留原支撑，不把磁源重复到所有层。任意 $A$ 由正带源测度的三项 Hölder 得同一上界，最后一项换为
$$
             \frac{\lambda}{3N}\sum_{i,t}
                  P_N\left(\frac{3 A_{i,t}^{\rm rep}}{\lambda}\right).   \tag{2}
$$

**证明。** 写 $H'=H/(1-\lambda)$，$A'=A/\lambda$。将
$Z_N((1-w)H';w A')$ 放在 $0\le\Re w\le1$ 的复条带上。有限图的角积分给连续的有界全纯函数，因为两组实幅度有界。在 $w=\mathrm i y$，磁源的虚部取模消失，内部键只有实相位。再将磁源和键的角权作 Fourier 展开，所有无相位系数非负，故模至多 $Z_N(H';0)$。

在 $w=1+\mathrm i y$，磁源变为各层角表象中的酉乘子。沿 $i$ 方向读传递，记 $D$ 为无磁源的层内半权乘子，$C$ 为跨层卷积。它在层 Fourier 基上为非负对角，记由各格点 Fourier 指标组成的算子为 $Q$，符号按给定卷积方向取。第 $t$ 步的卷积变为
$$
       C^{1/2} e^{A'_{i,t}\cdot Q/2}\,
       e^{\mathrm i y A'_{i,t}\cdot Q}\,
       e^{A'_{i,t}\cdot Q/2} C^{1/2}.
$$
中间的一份是酉。两侧连同各自的 $D$ 给出 $L_t^*,L_t$，其中
$L_t=e^{A'_{i,t}\cdot Q/2} C^{1/2}D$。上述核均可直接先在 Fourier 基上定义，Bessel 系数的阶乘下降使所需 Schatten 范数有限。所有层内磁酉乘子和卷积的中间酉都只付范数一。对 $2N$ 个半步用 Schatten Hölder，
$$
 \left|Z_N(-\mathrm i y H';(1+\mathrm i y)A')\right|
     \le\prod_t \|L_t\|_{2N}^2
     =\prod_t\big(\operatorname{Tr}(L_t^*L_t)^N\big)^{1/N}
     =\prod_t Z_N(0;(A'_{i,t})^{\rm rep})^{1/N}.
$$
最后等式正是对某个静态曲面波形重复整圈。三线定理在 $w=\lambda$ 即给 (1)。

## 一次周期条件给任意重叠指数矩

取 $m=2^j\to\infty$，上端 $\beta_*=\beta_\chi$。所需上端输入只有[同一个 $m$ 上的 $F_j+D_j\le C$](single.md)。不带指标 $N$ 的 $F(H)$ 指实际齐次温度 $0\le\beta\le\beta_*$ 的全格自由磁压强增量，$H$ 支撑有限。本页的磁压强 $F(H)$ 与上端的无磁周期余项 $F_j$ 分开。

对边表 $A$ 的每个分量和法向层，写成
$$
               A_{i,t}=m^{-1}\sum_\nu b_{i,t,\nu} u_{i,t,\nu}.
$$
在横向每片支于边长 $m$ 的方块，中心有界重叠，$u$ 满足[每个横向变量至多两阶的差分界 (2)](single.md#各层只用横向导数)。各层可独立分片。置
$$
              B_m(A)=m^{-1}\sum_{i,t,\nu}|b_{i,t,\nu}|^2 .
$$
当 $\sup |b_{i,t,\nu}|\le c$ 时有
$$
 \boxed{\quad
 \log [e^{\sum H_xs_x^1};e^{A\cdot I}]
                   \le \tfrac12 F(2H)+ C B_m(A) .\quad}                 \tag{3}
$$
$c>0$ 只须足够小。事实上取 $\lambda=1/2$，令 $N$ 沿 $m$ 及[复制周期](single.md#反演半波)的公倍数趋于无穷。将 $6 A_{i,t}^{\rm rep}$ 按时间再分成 $N/m$ 个长 $m$ 的胞，其 $P_N$ 由[稀疏指数矩 (3)](single.md#各层只用横向导数)的周期图证明控制在 $C(N/m)\sum_\nu b_{i,t,\nu}^2$ 内。这里只需固定 $m$ 后 $N$ 充分大，若 $\beta<\beta_*$ 先作[纯虚增边比较](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)。而原磁源和未复制的边表支撑均固定，此时角积分只读有限组点的有界连续函数。由[平移不变且内部正交不变的态的唯一性](../../../ising-to-o-n/work/continuity/sphere.md#定理)，周期极限就是自由态。故 (1)–(2) 给 (3)。温度可在随后改变 $m$ 时任意改变。

按[单色 Wick 上界](../../../ising-to-o-n/work/os/cluster.md)，$F(2H)\le C N(H)^2$，此处 $N(H)^2=\sum H_xH_y G(x,y)$ 为[磁场二点范数](fold.md#记号)。对 $l$ 个非负系数的磁角色窗 $P_\alpha$，允许正角荷和负角荷，(3) 给
$$
   [\prod_{\alpha=1}^l P_\alpha;e^{A\cdot I}]
        \le e^{C B_m(A)}(C'\sqrt l)^l\prod_{\alpha=1}^l N(f_\alpha).
                                                                         \tag{4}
$$
零磁腿时直接用 (3)。取
$H=2\sum_\alpha f_\alpha/(\sqrt l N(f_\alpha))$，则 $N(H)\le2\sqrt l$。按磁 Taylor 级数只留每个给定标签的相应一次项，正系数即给 (4)，重复窗也可逐一标号。一般磁测试分为两种角色再将系数取模。任意次流矩可对各净流取绝对值，以单槽小指数矩和 Hölder 估计。同一格距先作有限支撑计算，无限自由态的逐阶操作也可用[有限边集尾界 (1)](fold.md#记号)。

因此只用一次周期条件及磁矩收敛，就有[多流共同响应](limit.md)中的全部重叠矩、全阶 Ward、联合反射正性、聚簇和互离解析核。每个磁槽仍付 $N(f)$，每个流槽付固定盒上的 $C^4$ 范数，且保留沿流自身轴任意振荡的版本。各单位盒可独立平移，(3) 的磁范数只用三角不等式，单流 $B_m$ 也与中心无关。故[重构增长界](reconstruction.md#阶数增长)可将局部 $C^1$ 换成 $C^4$，联合测试的阶数仍为阶数的常数倍。具体在每槽 Fourier 展开中用 $(1-\Delta)^5$，频率代价 $(1+|n|)^4(1+|n|)^{-10}$ 可和。此处只断言增长条件，未由 $C^4$ 推得高阶的全部旋转。

## 缓变梯度给磁压强的局部上界

记实际温度的 $X_m=\sum_{|x|_\infty\le m}G(0,x)$。对任意非负有限支撑 $H$，以边长 $m$ 的标准不交立方体计其支撑占据的盒数 $b(H)$。则
$$
            \boxed{\qquad F(H)\le
                     C\left[b(H)+X_m\sum_x H_x^2\right].\qquad}          \tag{5}
$$
常数与占据盒数、磁场幅度无关。这是在一次尺度上，适用于任意长的重复板的估计。

取固定大整数 $L$。用边长 $Lm$ 量级的光滑局部分割 $\psi_\nu$，平方和恒为一，各点有界重叠，$q$ 阶格差分至多 $C_q(Lm)^{-q}$。例如用规则网格的紧支非负光滑平移族除以其平方和的平方根。只保留支撑与 $H$ 相交的项，故在 $H$ 上仍有平方和一。令
$$
                 \xi=\sum_\nu\epsilon_\nu\psi_\nu,\qquad
                 \epsilon_\nu \text{ 独立等概率正负号}.
$$
保留项数至多 $C b(H)$。在 (3) 取 $A=3\,d\xi$，$d$ 为正向边前差分。在横向作尺度 $m$ 的平滑单位分割，所需的 $b_{i,t,\nu}$ 可取至多 $C/L$，因为 $m\,d\xi$ 和所有横向重标差分均有此上界。支撑所占的单位盒数至多 $C L^3 b(H)$。固定 $L$ 足够大，(3) 适用，且 $B_m(A)\le C_L b(H)$。

把磁源视为接到公共外点的铁磁边。在带这些边的真空整数流上，只把偏移放在原图内部边。按[双定向二次下界 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)，
$$
  \log[e^{\sum H_x s_x^1};e^{3(d\xi,I)}]-F(H)
                       \ \ge\ \tfrac92 V_H(\xi).
$$
$V_H$ 是 $(d\xi,I)$ 在加磁源后归一流中的方差。用角变量实相位 $s\,d\xi$ 规约到磁源上并在 $s=0$ 取负二阶对数导数，得到
$$
 V_H(\xi)=
       \sum_x H_x\xi_x^2 \langle s_x^1\rangle_H
        -\sum_{x,y}H_xH_y\xi_x\xi_y
                              \langle s_x^2s_y^2\rangle_H .
$$
所有比较可先在足够大的自由盒加公共外点，固定 $\xi,H$ 后送极限。对符号取平均，第一项为 $\sum H_x\langle s_x^1\rangle_H\ge F(H)$，由磁压强凸性。第二项只保留同一大胞内的点对。按[横向二点随正场下降](../../../ising-to-o-n/work/lee/response.md#正场与分离源)，其绝对值至多 $C X_{C'Lm}\sum H_x^2\le C_L X_m\sum H_x^2$，用非负性、$\sum_\nu|\psi_\nu(x)\psi_\nu(y)|\le1$ 和固定倍的[磁盒和比较](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)。于是
$$
      \tfrac92\big(F(H)-C_L X_m\sum H_x^2\big)
                  \le \tfrac12 F(2H)-F(H)+ C_L b(H).
$$
由同一横向比较和整体旋转公式，$\frac d{dt}F(tH)/t$ 随 $t>0$ 不增，故 $F(2H)\le4F(H)$。可吸收右侧的 $F(H)$，得 (5)。

## 磁能量及强局域性

对[磁板的实场比较](energy.md#磁板的实场比较)中的宽 $4h$、$0<h\le1$ 平均板，先在单位空间盒内取测试 $h^{-1}\rho((\tau-2h)/h)f(x)$。交替对接 $k$ 次，以 $q_a=a^3 z(a)$ 为磁求和系数。取各板任意正负号，并将总磁场取模对齐。支撑至多占 $C(1+kh)$ 枚边长 $m$ 的格点盒，(5) 的第二项在剂量 $s$ 下至多
$$
              C k s^2 h^{-1}\|f\|_2^2
$$
加 $k\,o_a(1)$，因为 $X_m q_a^2 m^3\le C$，各板支撑互离。取 $s=\sqrt h/\|f\|_2$，零窗跳过。按[同一对接证明](energy.md#磁板的实场比较)得板范数至多 $C h^{-1/2}\|f\|_2$。一般紧支空间窗按单位盒切分相加，常数由固定 Schwartz 半范数控制。对[两方向窄磁窗](single-field.md#两枚流足以封闭这一步旋转)同样代入 (5)，取 $s=h$ 即给 $C h^{-1}$ 的板范数。坐标板和面对角板均适用，因为这里只计三维支撑及平方和。

所以[孤立尺度的磁空间定理](single-field.md)可直接使用 $F_j+D_j\le C$，无需先有 $\mathcal T_{m/32}$ 或磁二点的远端行和。特别有非零分离磁二点时，得到磁空间上的局域守恒流和[内区旋转的真空尾](tail.md)，另有[投影取等](saturation.md)时的任意阶互离联合实现。这个论证没有从 (5) 推回任意强固定端曲率的同阶估计。
