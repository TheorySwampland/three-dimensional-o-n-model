# 任意两端的一访上界只用近端以内的荷二壳

三维零场最近邻 XY，取 $\beta_\chi$ 的全空间自由态。固定各距离后由自由盒穷竭，再让这些距离增大。沿用[三标记](threemark.md)的记号，$z_x=e^{\mathrm i\theta_x}$，
$$
 \begin{gathered}
 G(u)=\langle z_u\bar z_0\rangle,\quad
 K(u)=\langle z_u^2\bar z_0^2\rangle,\quad
 H_{ab}(x)=\langle z_x^2\bar z_a\bar z_b\rangle,\quad
 g(l)=G(le_1),\quad k(l)=K(le_1),\\
 Q_l=[-l,l]^3\cap\mathbb Z^3,\quad
 X_l=\sum_{Q_l}G,\quad Y_l=\sum_{Q_l}K,\quad a_l=X_l/l^3 .
 \end{gathered}
$$
用最大范数。对 $0<\eta<1/2$ 定义
$$
 w_j=2^{3j}k(2^j),\qquad
 V_i=\max_{0\le j\le i}2^{-\eta(i-j)}\sqrt{w_j}.
$$
常数只依赖 $\eta$ 和固定模型。设 $r=\min(|a-x|,|b-x|)\vee1,\ D=\max(|a-x|,|b-x|)\vee1,\ i=\lfloor\log_2 r\rfloor$。本页证明
$$
 \boxed{\qquad H_{ab}(x)\le C_\eta a_D\,r^{-3/2} V_i .\qquad}        \tag{1}
$$
此处 $a_D$ 只用远距处的普通二点和。近端因子只取半径 $r$ 以内的荷二轴值。即使普通二点在中间某段下降很快，估计不含该段上普通二点的比值。特别地，若 $k(l)\lesssim (1+l)^{-3}$，则右端可用 $C a_D r^{-3/2}$。若只有下极限指数 $t=3/2$，也可用 $C_\epsilon a_D r^{-3/2+\epsilon}$ 对所有 $\epsilon>0$ 成立。无需[两种长度的荷二估计](lengthcharge.md)中普通二点的双边幂律和严格指数间隔。

定义等权磁窗 $M_R=\sum_{u\in Q_R} z_u/\langle|\sum_{u\in Q_R}z_u|^2\rangle^{1/2}$。作为相遇矩的应用，令
$$
 P_R=\sum_{x\in Q_R}\langle z_x^2\bar M_R^2\rangle^2 .
$$
则有无条件的同尺度和累积控制
$$
 \boxed{\qquad
 P_{2^i}\le C_\eta V_i^2,\qquad \sum_{i=0}^n P_{2^i}\le C Y_{2^n}.
 \qquad}                                                           \tag{2}
$$
下面还将改进荷二衰减上极限指数的约束。

## 用三个独立的反射方向移动远端

平移使 $x=0$，近端写作 $u$、远端写作 $v$。用 $s=2^i$ 表示近端的壳半径，$s\le |u|<2s$。若 $s<64$ 或有端点在原点，普通配对 $H_{uv}(0)\le G(u)G(v)$ 足够。若 $D\le 64s$，由[逐腿反射 (1)](pointmirror.md)，
$$
 H_{uv}(0)\le C a_D\sqrt{k(\lfloor s/8\rfloor)}\le C a_D s^{-3/2}V_i .
$$
这里和下文用 $g(d)\le C a_d$ 以及 $a_l\asymp a_d$ 对固定倍率的距离成立，见[临界位置比较](../infrared/scale.md)。这些由自由态位置比较和分壳给出。以下 $D>64s$。

取 $A_i=\{y:s/8\le |y|<s/4\}$。对任一 $y\in A_i$，$G(-y)\ge g(s)\ge G(u)$。用[背景三角式](threemark.md#格点输入)仅在近端插入 $-y$，由逐腿反射得
$$
 H_{uv}(0)
 \le 2\frac{G(v)}{G(-y)} H_{u,-y}(0)
        +2\frac{G(u)}{G(-y)} H_{-y,v}(0)
 \le C a_D\sqrt{k(\lfloor s/64\rfloor)}+2H_{-y,v}(0).                \tag{3}
$$
为平均远端，使用[单普通腿反射比较](shellcost.md#把固定端的访问换成同窗访问)。若格点反射 $\theta$ 把 $v$ 送到原点同侧的 $v'$，则
$$
 H_{-y,v}(0)\le H_{-y,v'}(0)+H_{\theta(-y),v'}(0).                   \tag{4}
$$
确实，先给另一腿加上镜像权以达到反射对称，使用比较后展开。可用坐标整面、半整面和过顶点的整数对角面。

选坐标使 $v=(D,b,c)$，$0\le b,c\le D$。顺次把当前点 $p$ 变成 $p-h_j n_j$，其中
$$
 n_1=e_1,\qquad n_2=e_1+e_2,\qquad n_3=e_1+e_3,\qquad
 \lceil D/64\rceil\le h_j\le\lfloor D/32\rfloor .
$$
每次使用面 $n_j\cdot q=n_j\cdot p-h_j|n_j|_2^2/2$。它具有上述允许的格点类型，且新点与原点同侧。各步新点的最大范数至少 $D/2$，各镜面的常数项至少 $D/2$，故 $\theta(-y)$ 到原点的最大范数至少 $D/4$。每步只继续处理 (4) 的首项，第二项立即用逐腿反射界至多付 $C a_D\sqrt{k(\lfloor s/64\rfloor)}$。三个方向线性无关，最终点 $v'$ 有至少 $c_1D^3$ 种不同选择。再平移 $y$，$H_{-y,v'}(0)=H_{0,v'+y}(y)$。由非负性可把新远端的和放大到 $\mathcal A_D=\{b:D/4\le |b|\le2D\}$。对三个位移和 $y$ 平均得
$$
 \frac{H_{uv}(0)}{a_D}
 \le C\left(s^{-3/2}V_i+m_{i,D}\right),\qquad
 m_{i,D}=\frac1{|A_i|D^3 a_D}\sum_{y\in A_i,\ b\in\mathcal A_D}
                                      H_{0b}(y).                    \tag{5}
$$
这里没有把 $G(v)$ 放在分母。三个镜像误差中，原近腿的镜像和新远腿都在宏观距离，因而无需再插入一个远端作三角比较。

## 保留混合链的总质量

令
$$
 U_i=\sup_{2^i\le |u|<2^{i+1},\ |v|\ge |u|}
       \frac{2^{3i/2} H_{uv}(0)}{a_{|v|}},\qquad
 Z_i=\max(1,\max_{0\le e\le i} U_e/V_e).
$$
每个 $U_i$ 有限，因为 $H_{uv}(0)\le G(u)G(v)$。证明
$$
             (s^{3/2}m_{i,D})^3\le C V_i^3 Z_i .                    \tag{6}
$$

对每个 $b\in\mathcal A_D$，取有限自由盒里 $0,b$ 两根第一色外腿的球面配对展开，除以真空配分但不除以二点值，所得测度记作 $\mu_{0b}$。置
$$
 \nu=(D^3 a_D)^{-1}\sum_{b\in\mathcal A_D}\mu_{0b}.
$$
总质量的热力学极限是 $(2D^3a_D)^{-1}\sum_{b\in\mathcal A_D}G(b)\le C$。令 $P_y$ 为开放链在 $y$ 的接合数除以二加该点全部接合数的两倍。由[有序访问 (3)](orderhit.md)，$0\le P_y\le1/2$，且
$$
 \lim_{\rm vol}\int \sum_{y\in A_i}P_y\,d\nu=|A_i|m_{i,D}/8 .
$$
在 $A_i$ 内取直径至多 $s/64$、互距至少 $l=2^j$ 的三点 $x,y,z$。则
$$
 \limsup_{\rm vol}\int P_xP_yP_z\,d\nu
     \le C\,l^{-9/2} 2^{3\eta(i-j)}V_i^3 Z_i .                                   \tag{7}
$$

为核实，切开三个接合并交替换色，见[三标记 (7)、(10)](threemark.md)。对 $\mu_{0b}$ 积分，上界是 $C(2x+2y-2z-0-b)$ 的三种标记排列之和乘数值常数，$C$ 表示 Fourier 矩。该文 (7) 的推导只用 $G(p-b)\le C g_R$（$p=0,x,y,z$）来估计含远腿的普通二点。此处这些上界均可用 $C a_D$，所以同一交换直接给出
$$
 C(2x+2y-2z-0-b)
 \le C a_D k(\lfloor l/8\rfloor)
 \left(\sqrt{k(\lfloor l/8\rfloor)}
        +\max_{p\ne q}\frac{H_{pb}(q)}{a_D}\right)
$$
其中 $q$ 是任一标记，$p$ 是原点或其它标记。没有使用 $G(b)\gtrsim a_D$。相距 $|p-q|$ 的壳编号 $e$ 满足 $j\le e\le i$，远腿 $b-q$ 的长度与 $D$ 可比。由 $U_e$ 的定义，最后的比值至多
$$
  C2^{-3e/2}U_e\le C l^{-3/2} Z_i\, 2^{\eta(i-j)}V_i ,
$$
因为 $V_e\le 2^{\eta(i-e)}V_i$。又 $\sqrt{k(\lfloor l/8\rfloor)}\le C l^{-3/2}V_j$，$V_j\le 2^{\eta(i-j)}V_i$。对 $b$ 求和并除以 $D^3 a_D$ 即得。

给出剩余分格以说明可取的 $\eta$ 范围。选 $\epsilon>0$，$3\eta+\epsilon<3/2$。用边长 $d=L^h$ 的嵌套格分割 $A_i$，其中 $L$ 是固定的大二次幂，$1\le d\le s/64$。写
$$
 T_E=\sum_{y\in E\cap A_i}P_y,\qquad F(d)=\limsup_{\rm vol}\sum_E\int T_E^3\,d\nu .
$$
底层 $F(1)\le Cs^3$。对每格按 $P_y/T_E$ 独立抽三点，若有一半以上概率出现距离小于 $l=d/L$ 的一对，则某直接子格至少占 $T_E/162$。否则互距至少 $l$ 的有序三元组的乘积和至少为 $T_E^3/2$。零总量时直接跳过。由 (7)，至多 $C(s/d)^3$ 格、每格至多 $d^9$ 个三元组，故
$$
 F(d)\le C_1 F(d/L)+C_L s^3 d^{3/2}(s/d)^{3\eta}V_i^3 Z_i
 \qquad(d\ge L).
$$
取 $L$ 足够大使 $C_1\le L^\epsilon$，$C_1$ 是与 $L$ 无关的数值常数。迭代至不超过 $s/64$ 的最大 $L$ 幂，每层增幅至多 $(s/d)^\epsilon$，几何求和得最上层的 $F$ 至多 $C s^{9/2} V_i^3 Z_i$。底层项也满足该界，因为 $V_i\ge s^{-\eta}\sqrt{k(1)}$。最上层只有 $O_L(1)$ 格，又 $\nu$ 的质量一致有界，Hölder 即给 (6)。

由 (5)、(6) 及可比距离的直接上界有 $U_i\le C V_i(1+Z_i^{1/3})$。对所有 $e\le i$ 应用同式并用 $Z_e\le Z_i$ 得 $Z_i\le C(1+Z_i^{1/3})$。这证明 (1)，无须先对无穷多个半径取有界上确界。

## 同窗相遇量

令 $R=2^i$。普通窗方差与 $R^3 X_R$ 可比。对 $x\in Q_R$，把两个普通腿到 $x$ 的距离分别分壳，较小者编号 $j$，较大者编号 $e$，端点零距并入首壳。由 (1)，
$$
 \langle z_x^2\bar M_R^2\rangle
 \le \frac C{R^3 X_R}\sum_{e=0}^{i+1} X_{2^e}
                           \sum_{j=0}^e 2^{3j/2}V_j
 \le C R^{-3/2}V_i .                                                \tag{8}
$$
末步先用 $V_j\le 2^{\eta(e-j)}V_e$，再用 $X_{2^e}\le C X_R$、$V_{i+1}\le\sqrt8 V_i$ 及同一几何和。故 $P_R\le C V_i^2$。对 $i$ 求和时，将 $V_i^2$ 中的最大值放大为和，几何求和并用 $\sum_{j=0}^n w_j\le C Y_{2^n}$ 即为 (2)。其中 $P_R$ 是[差方向两条开迹](jointgate.md)在 $Q_R$ 共同访问的不同点数的期望。

## 上极限指数

令
$$
 s_0=3-\limsup_{l\to\infty}\frac{\log X_l}{\log l},\qquad
 t_-=\liminf_{l\to\infty}\frac{-\log k(l)}{2\log l},\qquad
 t_+=\limsup_{l\to\infty}\frac{-\log k(l)}{2\log l}.
$$
由[三标记 (2)](threemark.md)，$1\le s_0\le t_-\le3/2$。有
$$
 \boxed{\qquad t_+\le\min\left\{2,\frac{3-t_-}{s_0}
                 \left(2-\frac{(s_0-1)^2}{2-s_0}\right)\right\} .
 \qquad}                                                           \tag{9}
$$
这把[径向上界 (1)](radialcharge.md)第二项中的 $3-s_0$ 换成 $3-t_-$。特别在尚未由荷二增长判据解决的 $t_-=3/2$ 情形，该项变成 $3(3-s_0^2)/(2s_0(2-s_0))$，当 $s_0>4-\sqrt7$ 时严格小于二。

第一项取自[逐点下界](../infrared/sector.md#全部荷的逐点下界)。只需考虑 $s_0>1$。记 $F(\sigma)=2-(\sigma-1)^2/(2-\sigma)$。若第二项不成立，可取 $1<\sigma<s_0,\ \sigma<\tau<t_-$ 充分接近各自右端，再取 $q_0<t_+$ 和 $\lambda,\delta$ 使
$$
       (3-\tau)/\sigma<\lambda<\lambda+\delta<q_0/F(\sigma).
$$
于是 $g(r),a_r\le C r^{-\sigma}$，$\sqrt{k(r)}\le C r^{-\tau}$，$2^{-3i/2}V_i\le C 2^{-i\tau}$。在一列 $L\to\infty$ 上有 $\sqrt{k(L)}\le L^{-q_0}$。依[径向上界的选半径](radialcharge.md#半径的选择)，在 $[L^\lambda,L^{\lambda+\delta}]$ 内选整数 $R$ 使 $g(\lfloor R/16\rfloor)\le C g(3R)$，这使用临界下界 $g(r)\ge c r^{-2}$，常数允许依赖所选指数。

引用[该文 (4) 的首次停止分解](radialcharge.md#保留停止深度的有限尺度界)，在内区保留未放大的访问量。以 $b=3Re_1$，$m=\lfloor R/16\rfloor$，除以 $g(3R)$ 并用半径选择后得
$$
 1\le C\sum_{|y|\le R/2} H_{0b}(y)
    +C R^2\sum_{d=0}^{2R} g(d)
                 \min\left\{\frac{1+d}{R}g(2R),\sqrt{k(m)}\right\}. \tag{10}
$$
具体地，内区距各停止面至少 $R/2$，故原系数至多 $C g(R)$。外区每面深度 $d$ 处各点的访问上界和浅层差分上界取小，得到第二项。

取 $F(\sigma)<q<\min\{2,q_0/(\lambda+\delta)\}$。有 $\lambda>1$，故 $m\ge L$ 且 $\sqrt{k(m)}\le R^{-q}$。在 $d=R^{1+\sigma-q}$ 分开，第二项至多
$C R^{3-\sigma^2-(2-\sigma)q}=o(1)$。在 $|y|<4L$ 的内区，用 (1) 得和至多 $C R^{-\sigma}L^{3-\tau}=o(1)$。余下内区直接用[径向上界 (2)](radialcharge.md)，和至多
$C L^{-q_0}R^{3-\sigma}=o(1)$，因 $F(\sigma)\ge3-\sigma$。这与 (10) 矛盾。

以上改进未把 $t_-\le3/2$ 变为严格不等式。(2) 给出同窗相遇一阶矩的上界，尚需估计条件于相遇后的聚集，才能用这类访问比较排除高斯极限。
