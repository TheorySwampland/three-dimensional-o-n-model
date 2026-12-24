# 两枚远源之间的一次二荷换色

**有限图推导与未闭合目标。** 取任意有限零场铁磁单位球面图，$N\ge3$，$z=s^1+\mathrm i s^2$，$v=2/N$。下面只用同一格点 $x$ 处的两根普通腿作 Rayleigh 检验。两窗作差时必须保留同一项中的两枚窗，丢掉它们会给出尚未证明的下界。

## 有限形式

取非负窗 $U_1,U_2,U_3$，写 $Z_i=z_{U_i}$。取非负权 $h$，定义
$$
 Q=\sum_j h_j\bar z_j^2,\qquad
 \begin{aligned}
   p_i&=\langle Z_i\bar z_x\rangle,&
   b_i&=\langle Z_i z_x Q\rangle,\\
   d_{ij}&=\langle Z_i Z_j Q\rangle,&
   l_{ij}&=\langle Z_i Z_j |z_x|^2 Q\rangle,\\
   j_*&=\langle Z_1 Z_2 Z_3\bar z_x Q\rangle,&
   k_*&=\tfrac12\langle Z_1 Z_2 Z_3 z_x Q^2\rangle .
 \end{aligned}
$$
对任意实数 $a_1,a_2,a_3$ 记 $a_*=a_1 a_2 a_3$。在 $\sum a_i p_i,\sum a_i b_i$ 上用记号 $p(a),b(a)$，在 $\sum_{i<j}a_i a_j d_{ij},\sum_{i<j}a_i a_j l_{ij}$ 上用记号 $d(a),l(a)$。有
$$
 \boxed{\quad
   [p(a)-a_*j_*][b(a)-a_*k_*]
                    +[1-d(a)][v-l(a)]\ge0 .
 \quad}                                                            \tag{1}
$$

为证此式，用[锥管的稳定逼近](../../continuity/cone-source.md#实铁磁图)给每枚标签加 $-\mathrm i$ 倍荷源。乘权 $e^Q$ 仍有实稳定逼近。可先给每个 $j$ 单列一个变量 $y_j$ 加入 $-\mathrm i y_j\bar z_j$，施加 $\exp(-h_j\partial_{y_j}^2)$ 后把 $y_j$ 置零。为避免对局部一致收敛直接使用无限阶算子，先将此算子换成 $(1-h_j\partial_{y_j}^2/n)^n$。两个一阶实根因子分别保稳定，由对数导数在上半平面的虚部非正即得。每个固定 $n$ 先取原配分的逼近极限，得到的格点权为 $\prod_j(1+h_j\bar z_j^2/n)^n$。再送 $n\to\infty$，有限图自旋有界保证紧一致。

给 $Z_1,Z_2,Z_3,z_x,\bar z_x$ 的标签各自[只留零次与一次](../reconnect/exchange.md#全体标号的齐次多仿式)。前三个变量在实数 $a_i$ 特化，余下两个为 $u,w$。所得多仿式是
$$
 \left\langle e^Q\prod_{i=1}^3(1-\mathrm i a_i Z_i)
               (1-\mathrm i u z_x)(1-\mathrm i w\bar z_x)\right\rangle
   =1-d(a)-u[b(a)-a_* k_*]-w[p(a)-a_* j_*]+uw[l(a)-v].
$$
各系数由总荷守恒得到，故无须在热力学极限估计指数矩。对 $u,w$ 用 Rayleigh 即为 (1)。同样的式子适用于热力学极限中的任一固定有限组窗。

## 一次差窗

设在某个极限中 $U_1,U_2$ 固定，$U_3,h$ 可变，并有
$$
 b_1,b_2,d_{12},l_{12},k_*\longrightarrow0,\qquad
                    b_3\longrightarrow b>0 .
$$
对 $i=1,2$ 取定实数 $c_i$。在 (1) 中取 $a_i=c_i/a_3$，先固定 $a_3\ne0$ 取以上极限，再送 $a_3\to0$。各式按共同聚点写，假设 $p_3$ 有界且下列量有有限聚点。得到
$$
 b\left[\sum_{i=1}^2 c_i p_i-c_1c_2 j_*\right]
   +\left[1-\sum_{i=1}^2 c_i d_{i3}\right]
    \left[v-\sum_{i=1}^2 c_i l_{i3}\right]\ge0 .                    \tag{2}
$$
球面约束给出精确分解
$$
        l_{i3}=v\,d_{i3}
            +\langle Z_i Z_3 (|z_x|^2-2/N) Q\rangle .               \tag{3}
$$
若选 $c_1,c_2$ 使 $c_1 d_{13}+c_2 d_{23}=0$，两项的标量部分都被消去。可是异号 $c_1,c_2$ 在 (2) 中还增加 $b|c_1c_2|j_*$。因此单凭 $p_1,p_2$ 与 $d_{13},d_{23}$ 比例不同不能推出 (1) 矛盾。

## 外壳上的消失项

取三维最近邻零场铁磁单位球面，偶周期磁化率端点 $\beta_*$，先送热力学极限。记 $V(y,z)=\langle z_y\bar z_z\rangle,\ g_S=V(0,S e_1),\ b_S^2=\langle z_0^2\bar z_{S e_1}^2\rangle$。令 $S\to\infty$，有
$$
       b_l\lesssim(S/l)^\rho b_S\quad(1\le l\le S),\qquad 1<\rho<3/2 .
$$
取 $h_j\le C/(S^3 b_S)$，支于固定比例的 $S$ 级紧环带。取非负 $U_3$，只须在该环带上有 $V(U_3,j)\lesssim1$。$U_1,U_2$ 是任意**固定**有限支撑非负窗，$x$ 固定。则
$$
         b_1+b_2+d_{12}+l_{12}\lesssim g_S^2/b_S,\qquad
                       k_*\lesssim g_S^3/b_S^2 .                   \tag{4}
$$
常数可依赖固定的窗。确实由[单腿交换 (1)](../reconnect/exchange.md#结论)依次与空表作交换，每个定长表至多付一个只随标签数变化的常数乘最大异号配对积。每枚 $\bar z_j$ 必须接一根正腿，所有固定正腿到它的二点至多 $C g_S$，由[宽纪录的普通轴值](../twoplane/envelope.md#二荷纪录处的普通轴值)。前四项都需要两份这样的二点。最后一项中四枚这样的负腿只有一枚能接 $U_3$，其余都付 $C g_S$。即使两个负二荷位置重合也一样。用 $\sum h_j\lesssim1/b_S$ 即得 (4)。由红外界 $g_S\lesssim S^{-1}$ 以及 $b_S\gtrsim S^{-\rho}$，最后一项为 $O(S^{2\rho-3})=o(1)$，其余也都消失。

若[固定净一表的换端](constant.md)成立，插入 $Z_3 Q$ 就等效于插入一根反号远磁腿乘常数。此时 (2) 本身正是用这一枚反号腿和两枚正号窗作普通多仿 Rayleigh 后所得的式子。单次换色并未增加约束。
