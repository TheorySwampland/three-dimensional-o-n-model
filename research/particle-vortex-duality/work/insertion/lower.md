# 只用磁输入的长波四阶下界

**条件定理，研究推导待复核。** 沿三维零场自由 XY 的格距列 $a\downarrow0$，$0<\beta_a\le\beta_\chi$。取[一片相位检验](phase.md)的磁输入，即紧盒磁二点总质量有界与分离磁二点非零。先取纯磁二点有极限的一列，记分离点的径向密度为 $G(r)>0$，见[质量表示 (2)](phase.md#一枚固定窗)。本页**不要求流的任何先验上界**。用精确线积分 $X_a$，给实光滑紧支向量窗 $f$，$\operatorname{curl} f\ne0$，写
$$
      A_L(y)=L f(y/L),\qquad
      C(L)=\liminf_{a\to0}\operatorname{cum}_4 X_a(A_L).
$$
允许为正无穷。

## 结论

若
$$
                          \lim_{r\to\infty} r G(r)=0,                  \tag{1}
$$
则对充分大 $L$，
$$
            \boxed{\qquad C(L)\ge
                    \frac{c_f L^3}{1+\int_1^{C_f L}r^2G(r)^2\,dr}.
                     \qquad}                                        \tag{2}
$$
特别当 $G$ 在远处平方可积，例如有正的**可见磁谱隙**时，$C(L)\ge c_f L^3$。如果 $\liminf m(\beta_a)/a>0$，由[原格反射隙](../mass/threshold.md#谱的下限)即有这两项条件。此时若四阶长波展开已经存在，立刻给出[严格正的旋度四次系数](susceptibility.md)，不需在有单位外荷时估计三次或四次流矩。

更精确地，若在无隙端有
$$
               G(r)=r^{-q+o(1)}\quad(r\to\infty),\qquad 1<q<3 ,
$$
则按**单位荷**换算的流满足
$$
 \boxed{\quad \text{每个 }\epsilon>0,\quad
       \liminf_{a\to0}\operatorname{cum}_4
               X_a\big(L^{-1}f(\cdot/L)\big)\ge c_{f,\epsilon} L^{-\epsilon}
                 \quad (L\text{ 充分大}).\quad}                        \tag{3}
$$
若在大距离有 $G(r)\asymp r^{-q}$，则 (3) 右端可取固定正数。短距离版本见末段。以上先取格距极限，不要求 $L$ 与格距联合改变时已有标度律。

还有另一条件，若 $\lim_{r\downarrow0}rG(r)=\infty$，则 (2) 对**全部** $L\ge1$ 成立，且每个固定 $L>0$ 均有 $C(L)>0$。此时不需 (1)。即使存在原点的磁二点质量也可用。

## 一次多项式给出的漂移比较

令 $Y=X_a(A_L)$，$V=\mathbb E Y^2$。写 $C_u=\langle z^u\rangle$，$\mathbb E_u$ 是再除以 $C_u$ 的带荷期望，$b_u=\mathbb E_uY$，$\Delta_u=\operatorname{Var}_uY-V$。这些量在每个固定格距、固定有限测试上都有定义。用[含荷和差 Gram (4)](susceptibility.md#含荷的和差-gram)，有三个恒等式，
$$
 \begin{aligned}
 K((u,S-b_u),(u,S-b_u))&=C_u\Delta_u,\\
 K((u,S-b_u),(v,1))&=C_q C_r(b_q+b_r-b_u),\\
 K((0,S^2-2V),(2u,1))&=2 C_u^2\Delta_u .
 \end{aligned}                                                       \tag{4}
$$
第二式用 $u=q+r,\ v=q-r$。同一多项式在第二侧按差变量 $D$ 取值，故第一式只需展开 $(Y_1+Y_2-b_u)(Y_1-Y_2-b_u)$，第二份流是真空。特别 $\Delta_u\ge0$。第三式的第一向量范数平方为 $2\operatorname{cum}_4 Y$。

给四个磁点 $x,y,z,w$，用位置表荷，取
$$
     q=x-y,\quad r=z-w,\quad q'=x-w,\quad r'=z-y,\qquad
     u=q+r=q'+r',\quad v=q-r,\quad v'=q'-r'.
$$
为避免和下文的长度 $r$ 混淆，荷符号 $q,r$ 仅在 (4)–(5) 这组公式内使用。记
$\mathfrak d=b_q+b_r-b_{q'}-b_{r'}$。两次 Cauchy 即给
$$
       |\mathfrak d|\le\sqrt{C_u\Delta_u}
                     \left(\frac{\sqrt{C_v}}{C_q C_r}
                             +\frac{\sqrt{C_{v'}}}{C_{q'} C_{r'}}\right).
                                                                         \tag{5}
$$
无需先控制 $b_u$ 本身。

## 大于二端间距的流壳

以下证明一个单对源估计。取 $p=x-y$ 这张荷表，端点位于距中心 $c$ 不超过 $D r$ 的球内，$|x-y|\asymp_D r$。对向量测试 $U$ 写 $b_p(U)=\mathbb E_p X_a(U)$。若它支在距 $c$ 为 $d$ 到 $2d$ 的壳内，$d\ge C_D r$，则在固定几何后
$$
                \limsup_{a\to0}|b_p(U)|
                  \le C_D\, d\,\|U\|_\infty
                                       \frac{G(c_1 d)}{G(C'_D r)} .    \tag{6}
$$
$c_1>0$ 为常数。在中心球及较近的壳内可直接用 $C_D d\|U\|_\infty$。估计允许端点随格距在上述区域内移动，对单个固定 $d,r$ 的光滑有界族一致。

说明为什么每个分量都能用**远的**投影。对坐标轴用[逐面移荷式 (1)](../current/port.md#结论)。对格步坐标中的面对角 $H=\{v_i+v_j=n\}$，令面点
$$
               N_H(v)=\tfrac12
                   (I_i(v-e_i)+I_j(v-e_j)+I_i(v)+I_j(v)).
$$
两源离面正距时，
$$
       \sum_{v\in H}|\mathbb E_p N_H(v)|
               \le\tfrac12\sum_{\alpha=1}^2
                  \min\{1,C_{p^{(\alpha)}}/C_p\},
$$
$p^{(\alpha)}$ 为只把一端原号反射。确实，按[端口折叠](../current/port.md#折叠端口)把上侧折到下侧。面内边可拆成两份半强度，或只按原角直接积分；两个方向中仅和方向要在面点满足原散度。面内边不读差方向，全部其它边分属两侧。面点上差方向的净入量恰是 $2N_H(v)$，因为上侧原箭头方向再取一次负号。内部半边配对，面点不配对，面到面迹反向抵消，端到面迹按单端换向即得上述界。有限对称自由盒上先证明，再以任意有限面点集送极限。$e_i-e_j$ 情形只需翻转一轴。

在壳上取一小片，选离中心最远的坐标 $j$，及使 $e_i+\epsilon_i e_j$ 投影在该片也离原点至少 $c_1 d$ 的两个符号，$i\ne j$。这里以 $c$ 为原点。以 $e_j$ 和这两根斜法向为基分解测试，固定有限片即可。对斜法向，按面点求和的 $a N_H(v)$ 乘位置测试，等于相应两轴逐键线积分至 $o_a(1)$。每个原键是两个端点各付一半，光滑取样误差按坐标轴的逐面绝对和与紧支层数控制。每张远投影面的镜像端点和留在原处的另一端相距至少 $c_1 d$，故压到归一磁二点之比。面数为 $O(d/a)$。这就给 (6)。这里没有使用远处横向切片的逐样本流绝对值。

## 平行四边形的四个小球

选单位坐标方向 $e,e'$，使 $e\cdot\nabla f\cdot e'-e'\cdot\nabla f\cdot e$ 在某个开球内有相同严格符号且绝对值有正下界。写作方向导数就是
$e'\cdot\partial_e f-e\cdot\partial_{e'}f$，坐标顺序按这个式子取。取 $c/L$ 在其较小同心闭球内。以长度 $r$ 和固定充分大数 $D$，令
$$
             p=r e,\qquad q=D r e',\qquad
           (x_0,y_0,z_0,w_0)=(c,c+p,c+p+q,c+q).
$$
在四个顶点各加独立同律小位移，取半径 $\epsilon_0 r$ 的球上均匀分布，$\epsilon_0>0$ 固定充分小。格点上 $c,p,q$ 各自取最近格点向量，保持平行四边形关系；位移用同一离散球。在每个单独的漂移平均中可自由重用取样。于是 $\mathfrak d$ 的位置平均为
$$
   \mathbf E\,\mathfrak d
      =-\mathbf E\, b_{x-y}\big(A_L(\cdot+q)-A_L\big)
         +\mathbf E\, b_{x-w}\big(A_L(\cdot+p)-A_L\big) .             \tag{7}
$$
例如 $(z,w)$ 与 $(y+q,x+q)$ 同分布。这个安排使大幅度 $A_L$ 先变成大小 $O_D(r)$ 的平移差，随后才使用单端上界。

设 $r/L$ 足够小。对任一移位 $v=p,q$，令 $u_v=(v\cdot\nabla)f(c/L)$。用截断梯度
$$
                   d\big(u_v\cdot(y-c)\,\eta((y-c)/L)\big)
$$
近似 $A_L(y+v)-A_L(y)$，$\eta$ 在单位球内为一、固定紧支。两端在内球，故该梯度的漂移精确为 $u_v$ 与从正端到负端的位移之积。按 Taylor，误差在半径 $C_D r$ 内至多 $C_D r^2/L$，在 $C_D r\le d\le C_f L$ 的二进壳上至多 $C_{D,f} r d/L$，更远为零。用 (6) 后，(7) 与
$$
              -u_q\cdot p+u_p\cdot q
                 =D r^2(e'\cdot\partial_e f-e\cdot\partial_{e'}f)(c/L)
$$
之差的绝对值除以 $r^2$，在格距上极限中至多
$$
       C_{D,f}\left\{\frac rL+
            \frac{\displaystyle\sum_{C_D r\le d\le C_f L}
                                d^2 G(c_1 d)}
                 {L r G(C'_D r)}\right\}.                            \tag{8}
$$
和式取二进半径。位移扰动的均值为零，故主项无平均误差。对每个固定的 $r$，(1) 使 (8) 趋零。于是先取 $r=1$ 时所有这些位置均有 $|\mathbf E\mathfrak d|\ge c L^0$ 于充分大 $L$ 及随后充分小格距。下文在 (8) 足够小时统一写下界 $c r^2$。

## 荷表 Gram 的空间求和

先设 $r=1$。四球上的磁因子有一致估计
$$
         z_a^4 C_u\ge c,\qquad
         z_a^4(C_v+C_{v'})\le C,\qquad
         z_a^2 C_{x-y},\ z_a^2 C_{z-w},\
         z_a^2 C_{x-w},\ z_a^2 C_{z-y}\ \ge c .
$$
二点用分离核的局部一致收敛，上界用复 Wick。第一项可直接由 Ginibre
$2C_{x-y}C_{z-w}\le C_u+C_v$
和
$C_v\le C_{x-y}C_{z-w}+C_{x-z}C_{y-w}$
得到，取 $D$ 大使后一跨长边的积至多近边积的一半。故由 (5) 和位置 Jensen，
$$
                \mathbf E\, z_a^8 C_u^2\Delta_u\ge c .
$$

在 $c/L$ 的可选开区中放 $\asymp L^3$ 个中心，彼此间距至少 $10D$，并可要求每个单位盒内有界个中心。对每个中心取 (4) 的向量
$$
              Z_c=\mathbf E\ z_a^8\big((2u,1)-C_u^2(0,1)\big).
$$
减项是该向量的真空投影，和第一侧 $S^2-2V$ 正交。其 Gram 为
$$
       \langle Z_c,Z_{c'}\rangle_K =
          \mathbf E\ z_a^{16}
            ( C_{u+u'}C_{u-u'}-C_u^2 C_{u'}^2).
$$
同一中心时两个点表独立取样。按[双荷先积分](phase.md#含荷的相位等号)，$u+u'$ 在同球内的标签同号，复 Wick 只需给 $u-u'$ 的每个同球付一次 $\widetilde G_a$ 的局部积分。不同中心的间距 $d$ 足够大时，
$$
          \limsup_{a\to0}|\langle Z_c,Z_{c'}\rangle_K|
                         \le C G(c_2 d)^2.                            \tag{9}
$$
确实，对 $C_{u\pm u'}-C_u C_{u'}$ 用[实颜色跨组 Wick 上界](../../../ising-to-o-n/work/os/cluster.md#结论)，每组有四枚标签，至少两条跨边，其余分离因子有界。两个八点的差逐项展开即可。固定 $L$ 时所有中心都先取格距极限。由 (9) 及径向单调性，
$$
        \limsup_{a\to0}\left\|\sum_c Z_c\right\|_K^2
               \le C L^3\left(1+\int_1^{C_f L} s^2 G(s)^2\,ds\right).
$$
与 $S^2-2V$ 配对，由 (4) 及各中心下界，平方后左端所测至少 $c L^6$，右端至多上一式乘 $2\operatorname{cum}_4 Y$。取实现流四阶下极限的子列，得 (2)。

若 $rG(r)$ 在零点趋于无穷，改取一个充分小的固定 $r$。由磁谱表示，$tG(t)$ 随 $t$ 不增，故 (8) 中每一项
$$
      \frac{d^2G(c_1 d)}{L rG(C'_D r)}
$$
至多 $C_D d/L$，这里取 $C_D$ 充分大保证 $c_1d\ge C'_D r$。先将 $d\le \eta L$ 的和压到 $O_D(\eta)$，再对 $d\ge\eta L$ 用 $c_1d G(c_1d)\le c_1\eta G(c_1\eta)$（$L\ge1$），分母中的 $rG(C'_D r)$ 可任意大。这样可使 (8) 对全部 $L\ge1$ 充分小。取 $D$ 足够大与 $r$ 无关，由 $G(t r)\le G(r)/t$ 对 $t\ge1$ 即得上述四球不等式，常数可依赖选好的 $r$。中心数对充分大 $L$ 仍有 $\asymp L^3$，在有界 $L$ 区间只须用一个中心。遂得 (2) 在全部 $L\ge1$ 的版本。对每个 $0<L<1$ 固定后缩小 $r$ 同样适用。

## 让四个小球也随波长增长

对一般 $r$ 可只用一个中心。置
$$
    U(r)=\limsup_{a\to0}
           \frac{a^3\sum_{|x|\le C r}\widetilde G_a(x)}{r^3 G(r)},
$$
$C$ 取固定充分大数。在 $G(r)=r^{-q+o(1)}$ 的长距情形，
$$
             U(r)\le r^{o(1)},\qquad G(c r)/G(r)=r^{o(1)}
                            \quad (r\to\infty)
$$
对每个固定 $c>0$。第一式在单位盒内用磁二点总质量界，盒外先在每个固定 $r$ 传到连续积分，再用 $q<3$。页首引用的磁谱表示还给 $G(t r)\le t^{-1}G(r)$ 于 $t\ge1$，故上一节的 $C_u$ 下界可对所有大 $r$ 一次选定 $D$，以近边最远距离 $(1+2\epsilon_0)r$ 为比较点即可。

取 $r=L^{1-\delta}$，$0<\delta<1$。(8) 右边为
$O_{D,f}(L^{-\delta\min(1,q-1)+o(1)})$，由分子中 $d^{2-q+o(1)}$ 的二进求和即得。
故 $|\mathbf E\mathfrak d|\ge c r^2$。把上节各磁单位 $z_a$ 改成 $z_a/G(r)^{1/2}$，分离因子的上下界及双表积分的代价至多各为 $r^{o(1)}$。因此
$$
          \liminf_{a\to0}\langle S^2-2V,Z_c\rangle_K
                       \ge r^{4-o(1)},\qquad
          \limsup_{a\to0}\|Z_c\|_K^2\le r^{o(1)} .
$$
Cauchy 给 $C(L)\ge r^{8-o(1)}$。因为 $X_a(L^{-1}f(\cdot/L))=L^{-2}Y$，任取小的固定 $\delta$ 即得 (3)。若有两侧同次幂界，取 $r=\delta L$，(8) 代价至多 $C(\delta+\delta^{q-1})(1+|\log\delta|)$，且 $U(r)\le C$。固定 $\delta$ 充分小就得到所称正常数。

对短距离 $L\downarrow0$，若 $G(r)=r^{-q+o(1)}$ 于零点，$1<q<3$，且磁二点位移测度极限在零点没有原子，则 $U(r)\le r^{-o(1)}$。取 $r=L^{1+\delta}$，同一证明给 (3) 的短距版，右边换成 $c_{f,\epsilon}L^\epsilon$。若有两侧同次幂界，仍可取 $r=\delta L$，给正常数下界。这里没有交换格距极限与两端的波长极限。
