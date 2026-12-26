# 给平面流折叠保留正场，得到刚度的单频上界

**格点推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，齐次实场 $h>0$ 亦取自由耗尽。记 $M=M(h)=\langle\cos\theta_0\rangle_h$，$G(x)=\langle s_0\cdot s_x\rangle_0$，
$$
 g(t)=G(te_0),\qquad X_r=\sum_{|x|_\infty\le r}G(x).
$$
$K^{(h)}$ 为内部边的相位曲率，等于包含场边时内部整数流的协方差。记 $L_h(k)=\widehat K^{(h)}_{00}(k)$，$\rho(h)=L_h(0)$，用[正场刚度](../../infrared/stiffness.md#与正场的对接)的约定。

## 结论

对一切整数 $r\ge1$，有
$$
 \boxed{\quad
    \rho(h)\le L_h(0,1/r,1/r)
           \le C\left(\frac{X_r}{r^2}+r M^2+r^2 hM\right).
 \quad}                                                             \tag{1}
$$
特别地，若 $G(x)\le C(1+|x|)^{-1-\eta}$，$0<\eta<1/2$，则
$$
               \boxed{\qquad
               \rho(h)\le C M(h)^{2\eta/(1+\eta)} .
               \qquad}                                              \tag{2}
$$
某个这样的 $\eta$ 已由[临界磁二点严格幂](../../large-charge/magneticpower.md)给出。这里将[总谱差法](../intersect/stiff.md)中的 $2\eta/(3+2\eta)$ 换成 $2\eta/(1+\eta)$，且可在一个正频率直接使用。没有假设标度极限唯一或磁幂次渐近。

## 带纵场的平面和

对每个 $t\ge1$，
$$
      \sum_{z\in\mathbb Z^2}|K^{(h)}_{00}(t,z)|
                        \le\beta_\chi\big(g(2t)+M^2\big).             \tag{3}
$$
沿用[零场平面和 (1)](../../infrared/plane.md#平面不等式)的有限自由盒、穿缝键 $b$、角流 $j_b$ 与折叠变量 $U,V$。场沿第一轴，折叠后的附加势为 $2h\sum_x U_x^1$，故折叠单项式的非负性完全保留。对右半角加一半角速度，左半减一半角速度的导数 $D$ 作用于附加势得到 $-h\sum_x V_x^1$。对 $F=U_u\cdot V_v$ 分部积分遂得
$$
  \sum_{b\ {\rm 穿缝}}\langle j_b F\rangle_h
      +h\sum_x\langle V_x^1 F\rangle_h
           =\tfrac12\langle s_u\cdot s_{\vartheta v}\rangle_h .
$$
新项非负可以舍去。和零场一样，在内部角流的奇部保留两个折叠词分别上界，过无限体积即得右端为 $\beta_\chi\langle s_0\cdot s_{2t e_0}\rangle_h$ 的 (3)。再用[纵向连通二点不超过横向二点](../../lee/response.md#正场与分离源)，后者又不超过零场值，便得所写形式。这里只在相同齐次场下折叠。

设 $q=(q_1,q_2)$ 为切向频率，
$$
             D_t(q)=\sum_z K^{(h)}_{00}(t,z)e^{\mathrm i q\cdot z}.
$$
对于 $t\ge1$，它是正时间转移的谱矩，且
$$
   0\le D_t(q)\le C e^{-c|q|_\infty t}
       [g(\max(1,\lfloor t/2\rfloor))+M^2].                           \tag{4}
$$
时间键在时间反射下改变符号，故离接触的 $-\langle jj\rangle$ 恰为反射配对。具体以 $0$ 到 $1$ 的角流在时间零反射空间中作向量，时间 $t-1$ 步转移及横向平移的配对即为 $K^{(h)}_{00}(t,z)$。由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，$D_t(q)$ 至多为 $D_{\lceil t/2\rceil}(q)$ 乘 $\exp(-c|q|_\infty\lfloor t/2\rfloor)$，先对动量测度作比较，再由 (3) 的连续性逐点使用。该谱锥在齐次场下常数一致，因为证明只用[有界局部词的分离插值](../../ward/flux/chart.md#结论)和坐标、面对角反射，附加单点势不改这些反射正性，插值中用上确界范数，无须场下磁 Wick 估计。由 (3) 得 (4)。

## 同尺度的空间差分

记 $N(t)=K^{(h)}_{00}(t,0)$ 和 $U(t)=-K^{(h)}_{00}(0,t,0)$，均非负递减。由 (4) 积 $q$，
$$
             N(t)\le C t^{-2}(g(\max(1,\lfloor t/2\rfloor))+M^2).
$$
对切向轴上两键作一次面对角反射，再沿原切向轴作反射 Cauchy，得 $U(t)\le\sqrt{U(\lfloor t/4\rfloor)N(\lfloor t/4\rfloor)}$，即[横法方向对换](../../ward/trace.md#横轴的正下密度)的同一构造。任意方向两键也用最大坐标反射。写 $s=2^j$，$u_j=s^2 U(s)$、$n_j=s^2 N(s)$，则任意固定 $\epsilon>0$ 有
$$
       u_j\le\epsilon u_{j-2}+C_\epsilon n_{j-2},\qquad
       n_j\le C[g(2^{j-1})+M^2]
$$
于充分大 $j$。取 $\epsilon<2^{-8}$ 即有
$$
          \sum_{2^j\le C r}2^{3j}(u_j+n_j)
                         \le C'(X_r+r^3 M^2).                        \tag{5}
$$
确实 $\sum_{2^j\le Cr}2^{3j}g(2^{j-1})\le C' X_r$，用轴点的内壳下界和[位置比较与粗倍增](../../infrared/scale.md)，有限个初项由 $X_r\ge1$ 吸收。因此
$$
 \begin{aligned}
 \sum_{0<|x|_\infty\le r}|x|^2|K^{(h)}_{ij}(x)|
                &\le C (X_r+r^3 M^2),\\
 \sup_{|x|_\infty\asymp s}|K^{(h)}_{ij}(x)|
                &\le C (X_s/s^5+M^2/s^2).
 \end{aligned}                                                       \tag{6}
$$
这里两条边的中心距离在使用反射后只缩小固定倍，轴值由固定早几档控制。第二行用 (5) 中的一项即可。由[格基差分](../../infrared/stiffness.md#两端紧性)的空带转移，第二行还可在相应锥内作 $l$ 阶差分，右端再乘 $C_l s^{-l}$，因为证明中两个平方根均读距离 $\asymp s$ 的电流二点。

取 $a=1/r$，直接比较 $L_h(0,a,a)$ 与 $L_h(a,0,0)$。在 $|x|_\infty\le 2r$ 内用偶的光滑截断，余弦差至多 $C|x|^2/r^2$。由 (6) 第一行这部分至多 $C(X_r/r^2+r M^2)$。外部逐个光滑二进壳及固定方向锥分割，两项各自分部求和。在每个锥中选一个格基方向使频率投影模至少为 $c/r$，用 (6) 的四阶差分，每壳付 $C(r/s)^4(X_s/s^2+M^2s)$。由 $X_s\lesssim (s/r)^3 X_r$，总费用同阶。最后由[轴向 Ward 等式与横向单调性](../../infrared/stiffness.md#与正场的对接)，
$$
          L_h(a,0,0)\le C h M r^2,\qquad
          \rho(h)\le L_h(0,a,a),
$$
得到 (1)。

取 $r$ 与 $M^{-2/(1+\eta)}$ 同阶。由[临界盒和下界](../growth.md)和[有限窗正场下界 (1)](../../lee/volume.md#有限尺度的不等式)，在小场下有 $h\le C M^3$。具体取 $s$ 使 $h^2 s^3 X_s\asymp1$，则 $M\gtrsim h X_s$，而 $X_s\gtrsim s^{3/2}$ 给 $M^3/h\gtrsim X_s^2/s^3\gtrsim1$。于是 $hMr^2\lesssim M^{4\eta/(1+\eta)}$，其余两项均至多 $C M^{2\eta/(1+\eta)}$，得到 (2)。非小场用 $\rho(h)\le\beta_\chi$ 与 $M$ 单调即可。
