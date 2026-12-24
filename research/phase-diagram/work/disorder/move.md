# 有背景整数荷时再移一个偶极

研究推导，待复核。本页先在圆周上证明移动任意多个同向偶极的代价，再对球面模型中给定半径的圆周应用。核心是允许已有大范围的同号源读数作权。

## 圆周上的三点

有限铁磁 XY 图，不另加场。有共同固定方向时把它视为顶点 $g$ 的方向。对总荷零的整数表 $q$，写
$$
       C(q)=\langle \exp(\mathrm i q\cdot\theta)\rangle,
       \qquad U=C(i-l)
$$
其中顶点字母在荷表中代表对应单位向量。取非负整数 $k,t$。有
$$
 \boxed{\qquad
    C((k+t)i-tl-kg)\ \ge\ C(k(i-g)) U^{t(2k+t)} .
       \qquad}                                                      \tag{1}
$$
$k=0$ 是[整数荷的二次幂下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)。先补正键使各个 $C$ 严格正，最后按连续性还原。

先看任意三点间的同次谐波。固定 $l$ 的角为零，普通键不变，触及 $l$ 的边成为齐向场。于是
$$
      C(k(i-g))\ge C(k(i-l))C(k(l-g)).
$$
确实两余弦的期望乘积可由 Ginibre 下估，两个正弦的乘积期望非负。对后一点，写 $z=e^{\mathrm i\theta}$，按圆周实配对展开 $\langle z_i^k\bar z_g^k\rangle-\langle z_i^k z_g^k\rangle$。同一组的外腿互接都给零。两组之间没有互接时差为零，有互接时只在首项留下非负贡献。这个差就是正弦乘积期望的两倍。

设 $f(j)=C((k+j)i-jl-kg)$。由[双角 Gram 比较](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，
$$
       f(j+1)f(j-1)\ge f(j)^2 U^2,\qquad j\in\mathbb Z .
$$
在该证明中用荷向量取代荷的倍数，取两个 Gram 下标为 $(k+j)i-jl-kg$ 与 $i-l$ 的和及差即得。因而 $v(j)=\log f(j)-j^2\log U$ 离散凸。若 $k\ge1$，刚证的三点比较给
$$
             f(-k)\le f(0)/C(k(i-l))\le f(0) U^{-k^2}.
$$
故 $(v(0)-v(-k))/k\ge 2k\log U$，再往右的每步斜率至少如此。这正是 (1)。

## 在球面图上固定一个横向平面

有限球面铁磁 $N\ge3$，允许任意非负 $X$ 场表。选两根横轴 $Y,Z$，写
$$
   z_i=Y_i+\mathrm i Z_i=r_i\omega_i,\qquad
   T_{il}=\langle Y_iY_l\rangle,\qquad
   K_{il}=\langle Y_iY_l\mid r\rangle.
$$
给定整张 $r$ 表，角 $\omega$ 是普通无场圆周模型。记 $\lambda$ 为这张表的真实分布。给定 $b_j\ge0$，置
$$
      z_b=\sum_j b_j z_j,\qquad
      F_k(i;b)=\frac{\langle z_i^k\bar z_b^k\mid r\rangle}{2^k k!}.
$$
特别地 $F_0=1$，$F_1=(Kb)_i$。对 $p=t(2k+t)$，
$$
 \boxed{\qquad
      \mathbb E_\lambda F_k(i;b) K_{il}^{p}
           \le C_{k,t}(Tb)_i^k T_{il}^{t}.
       \qquad}                                                      \tag{2}
$$
这里的常数不随图、键强和真实场表改变。在齐次场和周期边界，取 $b=\mathbf1$ 得
$$
        \mathbb E_\lambda \bigg[\Big(\sum_j K_{ij}\Big)
                             K_{il}^{t(t+2)}\bigg]
                   \le C_t S_h T_{il}^{t},\qquad
                           S_h=\sum_j T_{ij}.
$$
这给出按条件磁化率加权后两点仍有的高阶矩控制。不要求半径表的格条件。

证明中在条件圆周图加一个零角根 $g$，强度 $u b_j r_j$ 连到各点。对 (1) 两边同除 $u^k$，再送 $u\downarrow0$。由总荷平衡，左边最低非零候选项是 $k$ 次，每条根边都须给负荷。右边的第一因子相同。乘回半径，用 $2K_{il}=r_i r_l U$ 及 $p\ge t$，得
$$
        F_k(i;b)(2K_{il})^p
             \le \frac1{2^k k!}
                  \langle z_i^{k+t}\bar z_l^t \bar z_b^k\mid r\rangle .
                                                                    \tag{3}
$$
真实场只在正交补中，故积分后右端是全模型相同的矩。

取任意 $a\ge0$，则全模型有
$$
        \langle z_i^m \bar z_a^m\rangle
                          \le 2^m m! (Ta)_i^m .
$$
事实上以 $Y$ 作时间轴，对 $Y,Z$ 平面用[两个独立荷源](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，真实场为其余方向的实背景。归一配分中只加 $v z_i+\bar z_a$，即得 $v$ 的非负系数整函数，在齐次实稳定逼近中一个变量特化之外的源都取实值，所得一元多项式只有非正实根。其常数项趋于一，故逐阶系数至多按常数项归一后一次系数的指数展开。一次系数是 $2(Ta)_i$，第 $m$ 次系数是左端除以 $(m!)^2$。

在此式取 $m=k+t$、$a=b+w e_l$，左端关于 $w$ 的系数都非负。只保留 $w^t$，取 $w=(Tb)_i/T_{il}$ 即得 (2)。有零分母或零分子时按连续性处理。

## 零场时再带一条正交方向的路

取上节的零真实场，令 $X$ 为平面外的一根轴，并记 $K^\perp_{xy}=\langle X_x X_y\mid r\rangle$。此时还有
$$
 \boxed{\begin{aligned}
   \mathbb E_\lambda F_k(i;b) K_{il}^{p} K^\perp_{il}
         &\le C_{k,t} (Tb)_i^k T_{il}^{t+1},\\
   \mathbb E_\lambda F_k(i;b) K_{il}^{p} (K^\perp b)_l
         &\le C_{k,t} (Tb)_i^k T_{il}^{t} (Tb)_l .
 \end{aligned}}                                                     \tag{4}
$$
给定表后两块独立，因此在 (3) 右端分别加两枚外腿 $X_i,X_l$ 或 $X_l,X_b$，积分后都按全模型配对。两枚 $X$ 必互接，所有 $z$ 必连负荷。第一式中组 $i,l,b$ 之间依次要求 $i$ 到 $l$ 有 $t+1$ 条，$i$ 到 $b$ 有 $k$ 条，$l$ 到 $b$ 没有。第二式则依次为 $t,k,1$ 条。

所需上界是[未来零向量三角形 (2)](../anisotropy/null.md#指定匹配)在任意固定重数的版本。这里真实场为零，三根轴已足够。具体地，三个非负表用 $a_1=e_i,a_2=e_l,a_3=b$，三根未来零向量 $v_j$ 满足 $v_j^2=0$、$v_j\cdot v_m=3/2$ 对 $j\ne m$。在
$$
       \left\langle\exp\Big(z\sum_j q_j v_j\cdot s_{a_j}\Big)
                                                          \right\rangle
$$
中，取 $z^{2n}$ 系数，$n$ 是指定连线数之和。该项至多
$[(3/2)\sum_{j<m}q_jq_m T(a_j,a_m)]^n/n!$。这是偶性、锥管无零点及一元虚根乘积给出的系数界。这里 $T(a_j,a_m)=a_j^{\mathsf T}Ta_m$。各配对贡献非负，取 $q_j>0$ 使三个 $q_jq_m T(a_j,a_m)$ 同为一，只留所需配对并除掉相应的 $q$ 幂，即得每条连线付一个 $T(a_j,a_m)$ 的上界。标号与同类腿的收缩常数都只依赖 $n$。边界零值用逼近即可。

## 每张表上的远点

零磁化时的三维零场周期极限上，对固定 $i$ 有
$$
            K_{il}\le C(r,i,\alpha)(1+|i-l|)^{-\alpha}
                         \qquad\text{几乎处处，}\quad 0<\alpha<1/12.
$$
这里用给定半径后的圆周自由核。[条件方向律](../../../ising-to-o-n/work/embedding/charge-axis.md#给定正交补的方向律)表明这就是所需的条件核。(2) 对有限支撑 $b$ 仍然成立，可先用同表上的固定自由盒圆周读数，以 Ginibre 比较至偶环面，送体积后扩大自由盒。最后取 $k=0,t=6$，由零磁化时三维点值红外界 $T_{il}\le C/(1+|i-l|)$ 和 Markov 不等式，半径 $R$ 至 $2R$ 间存在 $K_{il}>R^{-\alpha}$ 的概率至多 $C R^{-3+36\alpha}$。沿二进半径求和即可。此处逐表结论只用到了 (1) 中的无背景情形。
