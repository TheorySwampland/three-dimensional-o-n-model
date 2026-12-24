# 三、四分量的弱场幂次下界

研究推导，待复核。固定 $N=3,4$。三维最近邻各向同性球面模型在 $X$ 方向加齐次场 $h$，以 $M(h)$ 表示正场热力学磁化。若 $\beta\in\mathcal D_N$，则

$$
                  \boxed{ M(h)\ge c h^{5/11}\qquad (0<h\le1). }        \tag{1}
$$

常数在 $\beta$ 的正紧区间上一致。特别地，在无序而磁化率发散的点，若 $M(h)=h^{1/\delta+o(1)}$，则 $\delta\ge11/5$。这里不对 $\mathcal D_N$ 作区间假设。[圆周的逐点削弱](../../../ising-to-o-n/work/lee/transverse.md)给 $N=2$ 更强的 $1/3$ 指数。此处使用另一种处理削弱历史的办法，在历史末端添同号荷，再把前缀反向，从而只读原图上的高次矩。

## 有限图估计

取任意有限简单图，度数至多 $D$，各向同性键强 $0\le J_{ij}\le L$。记 $X,Y$ 为两根正交轴，$\zeta=X+\mathrm iY$。记 $p\in[0,1]^V$，取指数

$$
            \sum_{ij}J_{ij}p_i p_j s_i\cdot s_j + h\sum_i p_i X_i .
$$

以 $Z(p,h)$ 记配分，记

$$
 c_k(p,i;h)=\langle\zeta_i^k\rangle_{p,h},\quad
 m_i=c_1(p,i;h),\quad a_i=c_2(p,i;h),\quad
 a_{ij}=\langle\zeta_i\zeta_j\rangle_{p,h}.
$$

不写 $p$ 时取 $p=\mathbf1$。所有同号荷矩非负，因为在[球面配对展开](../../../ising-to-o-n/work/phase-diagram/slot.md#三不同开链的全阶比较)中，每个 $\zeta$ 必须接到一个场腿。两枚同号腿相接时收缩为零，接到场腿时为一。主要结论是

$$
 \boxed{
 \begin{aligned}
 0\le \sum_x [2m_x(h/2)-m_x(h)]
 &\le \frac{C}{h}\sum_i c_3(i;h)^{4/5} c_4(i;h)^{1/5}\\
 &\le \frac{C}{h}\sum_i m_i(h)^{16/5} .
 \end{aligned}}                                                       \tag{2}
$$

常数只依赖于 $N,D,L$，取 $0<h\le1$。末步用了[同号开链上界 (3)](../../../ising-to-o-n/work/phase-diagram/slot.md#三不同开链的全阶比较)。

## 两个平面比较

给定各点的 $XY$ 半径 $r_i$，条件律是独立的两个模型。第一个是圆周，耦合 $J_{ij}p_i p_jr_i r_j$，场 $hp_ir_i$。第二个是 $N-2$ 分量模型，半径换成 $\sqrt{1-r_i^2}$，不加场。两者的配分相乘给 $r$ 的密度相对球面半径乘积先验。由圆周 Ginibre 和符号 Griffiths 不等式，两个配分的对数混合偏导均非负，第二块所有半径同时反向不改变此符号。故半径满足 FKG。把场从 $h'$ 增至 $h$，$0\le h'\le h$，配分比随各 $r_i$ 不减，因为第一块的 $\sum_i p_i\langle X_i\rangle_r$ 逐坐标不减。因此半径律也随机增加。

给定半径时 $X_i$ 和 $X_i X_j$ 的期望随半径与场增加，后者可把两个余弦的乘积拆为和、差角余弦之和。给定半径时第二块任一坐标的二点随 $r$ 减少且不显含场。去掉条件后第二块坐标与 $Y$ 等价。因此

$$
 \begin{aligned}
 m_i(p;h')&\le m_i(p;h),\\
 \langle X_iX_j\rangle_{p,h'}&\le\langle X_iX_j\rangle_{p,h},
 &\langle Y_iY_j\rangle_{p,h'}&\ge\langle Y_iY_j\rangle_{p,h}.
 \end{aligned}                                                       \tag{3}
$$

由零场对称，$a_{ij}$ 正好是纵向增加量与单个横向减少量之和。于是

$$
 \big|\langle s_i\cdot s_j\rangle_{p,h}
          -\langle s_i\cdot s_j\rangle_{p,h'}\big|
                      \le (N-1)a_{ij}(p;h).                          \tag{4}
$$

第二个比较是

$$
                  c_3(p,i;h)\ge a_i m_i^5.                           \tag{5}
$$

确实，给定 $r$，令 $C_k=\langle e^{\mathrm i k\theta_i}\rangle_r$。由[双角 Gram 比较](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，$C_2\ge C_1^4$，$C_3\ge C_2^2 C_1$。因 $r_i\le1$，有 $r_i^3 C_3\ge(r_i^2 C_2)(r_i C_1)^5$。右边两个因子都随各半径不减，FKG 与 Jensen 给出 (5)。

## 有限荷下的局部度数

以下两节允许任意 $N\ge3$。在有 $k$ 枚同号外腿的配对展开中，令 $d_i$ 为点 $i$ 上普通键和场腿的总端数，不包括外腿。以 $[F]_{k,i}$ 表示外腿都在 $i$ 时带权 $F$ 的展开和除以普通配分，故 $[1]_{k,i}=c_k(p,i;h)$。固定 $k$ 和 $t>0$ 时，

$$
                       [e^{t d_i}]_{k,i}\le C_{k,t}[1]_{k,i}.          \tag{6}
$$

事实上，未归一化的左端是把触及 $i$ 的各键及该点的场放大 $e^t$ 倍。仍按 $XY$ 半径分解，第二块配分的变化因子有一致上界。第一块带 $r_i^k$ 及角荷 $k$，把场接到同一鬼点，那里自动有相反荷。由[固定余荷的占用矩](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)，每条边对数强度微分给出的占用均值有一致上界，允许强度趋于零。沿改强路径积分，至多 $D+1$ 条边的配分变化因子有一致上界。角荷积分为零的情形由连续性或流的支持不变得到。半径积分处处非负，故 (6) 成立。此证明不需要第二块的相关不等式。

特别有

$$
              p_i h m_i + \sum_{j}J_{ij}p_i p_j a_{ij}
                         =[N+d_i]_{2,i}\le C a_i .                   \tag{7}
$$

把两枚外腿中的第一枚及与它配对的端头取下。若是场腿，剩下一枚 $\zeta_i$。若是键 $ij$，删去键并把另一端变为 $\zeta_j$。取被删副本的选择数正好消去阶乘变化。点 $i$ 的配对数由 $(d_i+2)/2$ 降一，消去的球面分母正好是 $N+d_i$。反向操作唯一地插回指定一对及副本序号。这给出等号。

## 反向前缀

在状态 $(p,x)$，令 $p'$ 只把 $p_x$ 乘 $\sqrt u$，定义

$$
 \begin{aligned}
 d\lambda(u)&=\tfrac N2 u^{N/2-1}du,\qquad 0<u<1,\\
 R_h&=Z(p',h)/Z(p,h),\\
 (\mathcal L_h F)(p,x)
    &=\frac1N\sum_y J_{xy}p_xp_y \int R_h F(p',y)d\lambda(u).
 \end{aligned}
$$

对每个 $i$ 定义正线性泛函

$$
 \mathcal Q_i(F)=h\sum_{x}\sum_{n\ge0}
    \big(\mathcal L_h^n [\mathbf1_{\{\cdot=i\}}F]\big)(\mathbf1,x),
$$

其中方括号表示状态 $(p,y)$ 上的函数 $\mathbf1_{y=i}F(p)$。则对每个固定整数 $k\ge1$，

$$
      \boxed{\mathcal Q_i\big(c_k(p,i;h)\big)\le C_k c_{k+1}(i;h).}    \tag{8}
$$

证明时固定从 $x=x_0$ 到 $x_n=i$ 的游走，允许 $n=0$。各步的 $R_h$ 相乘只剩最终配分与原配分之比。将末端 $c_k$ 的分子展开，给定一份余图，记其普通端数为 $d_z$，该游走在 $z$ 出发的次数为 $v_z$。在 $z$ 的第 $r$ 次出发，$1\le r\le v_z$，该次的 $\sqrt u$ 还乘在 $v_z-r$ 次后续出发、$v_z-r+\mathbf1_{z=i}$ 次后续抵达及 $d_z$ 个余图端头上。因此 $d\lambda/N$ 积分在每点给出

$$
              \prod_{b=0}^{v_z-1}
                      (N+d_z+\mathbf1_{z=i}+2b)^{-1}.                \tag{9}
$$

现在把这段路反向。在 $i$ 加一枚指定的 $\zeta_i$，沿反向路走到 $x$，终止于一枚新场腿。零步时直接与新场腿配对。该段收缩为一，场强正好由 $\mathcal Q_i$ 前的 $h$ 支付。普通键的权也正好一致。依次给路上的副本选编号并给新场腿选编号，选择数消去所有阶乘变化，指定的新增外腿沿配对读回整段，故无多计。

对 $z\ne i$，(9) 正好支付增加的配对分母。在 $i$ 原有 $k$ 个外腿，现再增加 $v_i+1$ 个配对，故 (9) 相对真实新增权的倍率为

$$
           (N+d_i+k+2v_i)
             \prod_{b=0}^{v_i-1}\frac{N+d_i+k+2b}{N+d_i+1+2b}
                 \le C_k(1+d_i+v_i)^{k+1}.                           \tag{10}
$$

例如对乘积取对数，用调和级数上界即可。新图在 $i$ 的普通端数为 $d_i+2v_i+1$，由 (6) 这个多项式代价在 $k+1$ 枚外腿的总和中可吸收。所有项非负，求和即得 (8)。

## 正场削弱

令 $U_b(p,i)=m_i(p;b)/b$，$b>0$。球内散度定理或直接对第一枚外腿配对，给出

$$
 U_b(p,i)=\frac{p_i}N\int R_b
         \left[1+\sum_j J_{ij}p_j U_b(p',j)\right]d\lambda(u).       \tag{11}
$$

在散度定理证明中，球上 $X_i$ 乘一个光滑函数的积分等于球内该函数的 $X_i$ 偏导积分除以 $N$，两处均用概率测度。球内半径平方律就是 $\lambda$。

取 $b=h/2$。沿削弱 $p_i$ 的线段比较 $\log Z(p,h)-\log Z(p,b)$，由 (3)、(4) 得

$$
 |\log R_h-\log R_b|
       \le C\left[h p_i m_i(p;h)+\sum_j J_{ij}p_i p_j a_{ij}(p;h)\right]
       \le C a_i(p;h).                                               \tag{12}
$$

第一步把段内的同号荷矩换到原来较大的 $p_i$，只损失常数。确实，未归一化分子由非负配对展开知不减，普通配分的比由局部指数有界控制。第二步是 (7)。

写 $D_h=U_b-U_h$。由 (11) 相减，保留 $R_h$ 作传播，用 $|R_b-R_h|\le C a_i R_b$ 和 $U_b\le2m_i(p;h)/h$，得到

$$
 D_h(p,i)\le \frac C h a_i(p;h)m_i(p;h)+(\mathcal L_h D_h)(p,i).
$$

迭代的余项趋零。确实固定有限图，$R_h\le1$ 来自非负展开。长度 $n$ 的路只保留出发点的 $p$ 因子，某点出发 $v$ 次时连同每步 $d\lambda/N$ 积分至多为 $1/v!$。故迭代算子在有界函数上的范数至多 $(DL|V|)^n/n!$。于是

$$
 \begin{aligned}
 h\sum_x D_h(\mathbf1,x)
 &\le \frac C h\sum_i \mathcal Q_i(a_i m_i)\\
 &\le \frac C h\sum_i \mathcal Q_i(a_i)^{4/5}
                       \mathcal Q_i(c_3(p,i;h))^{1/5}\\
 &\le \frac C h\sum_i c_3(i;h)^{4/5}c_4(i;h)^{1/5}.
 \end{aligned}
$$

第二行用 (5) 和 Hölder，末行用 (8)。这证明 (2) 的上界。下界由全局 Ward 等式 $U_b(p,i)=\sum_j p_j\langle Y_i Y_j\rangle_{p,b}$ 及 (3) 得到。

## 从周期磁化率到下界

在齐次周期盒写 $M_L(h)=m_0(h)$，$A_L(h)=M_L(h)/h$，$s=11/5$。由 (2) 得

$$
             A_L(h/2)\le A_L(h)\left[1+C M_L(h)^s/h\right].
$$

若某个 $h$ 满足 $q=M_L(h)^s/h\le\epsilon$，其中 $\epsilon$ 小到 $(1+C\epsilon)/2\le2/3$，则 $M_L(h/2)\le(2/3)M_L(h)$，下一步的 $q$ 至多是这一步的 $2(2/3)^s<1$ 倍。逐次二分后括号的乘积一致有界，故 $\chi_L/N=A_L(0+)\le C' A_L(h)\le C'/h$。

取 $\chi_L\to\infty$ 的偶周期子列。固定任一 $h>0$，充分靠后必有 $M_L(h)^s/h>\epsilon$。由[正场压强与选态](../../../ising-to-o-n/work/continuity/face.md)，$M_L(h)\to M(h)$，所以 (1) 成立。

此法的限制在 (3)、(5) 所用的半径比较。若 $N-2$ 分量的[两键正关联](../../../ising-to-o-n/work/continuity/permanent.md#等价定理)成立，同一个推导也适用于对应的 $N$。无此附加假设时，(6) 至 (11) 仍适用于每个有限 $N\ge3$。正场下界本身还没有把周期磁化率发散转成沿各向同性增温参数的自发磁化。
