# 正场电流的单频截断与实际横向轴和

**格点推导，待复核。** 三维最近邻零场自由 XY 取 $\beta_\chi$，齐次实场 $h>0$ 亦取自由耗尽。记 $M=M(h)=\langle\cos\theta_0\rangle_h$，$G(x)=\langle s_0\cdot s_x\rangle_0$，
$$
 k_h(t)=\langle\sin\theta_0\sin\theta_{te_0}\rangle_h,\qquad X_r=\sum_{|x|_\infty\le r}G(x).
$$
$K^{(h)}$ 为内部边的相位曲率，等于包含场边时内部整数流的协方差。记 $L_h(k)=\widehat K^{(h)}_{00}(k)$，$\rho(h)=L_h(0)$，用[正场刚度](../../infrared/stiffness.md#与正场的对接)的约定。

记
$$
    U_h=\langle\cos(\theta_0+\theta_{e_0})\rangle_h,\qquad
    Y_r=1+\sum_{1\le t\le r}t^2 k_h(t).
$$

## 结论

对一切整数 $r\ge1$，有
$$
 \boxed{\quad
    \rho(h)\le L_h(0,1/r,1/r)
           \le C\left(\frac{Y_r}{r^2}+r U_h+r^2 hM\right).
 \quad}                                                             \tag{1}
$$
此处保留同一尺度的实际横向和及相邻同号荷。由坐标反射、面对角反射和[横向单调](../../lee/response.md#正场与分离源)，$k_h(t)$ 非负非增，$Y_r\le C X_r$，后一步也可先用 $2k_h(t)\le G(te_0)$ 再作[位置比较](../../infrared/scale.md)。当 $0<h\le 1$ 还有 $Y_r\le C M/h$。确实由下文的谱锥，轴值 $k_h(t)$ 在 $te_0$ 附近半径 $c t$ 的格点球内至多改变 $C c k_h(\lfloor t/2\rfloor)$，见[横轴附近](../../ward/trace.md#每个好壳的贡献)的同一空带乘子。对 $t=2^j$ 在球内求和，得
$$
   t^3 k_h(t)\le C_c\sum_{|x-te_0|\le c t}\langle Y_0Y_x\rangle_h
                    + C c t^3 k_h(t/2),\qquad Y_x=\sin\theta_x.
$$
先取 $c$ 足够小再按 $j$ 求和即可吸收，首项用 $h\sum_x\langle Y_0Y_x\rangle_h=M$。有限首档由单点正场的磁化下界 $M\ge c h$ 控制。

还有一个不付 $h M r^2$ 的加权尾界，
$$
 \boxed{\quad
     h^2\sum_{|x|_\infty\ge 4r}|x|_2^2\langle Y_0Y_x\rangle_h
                    \le C\left(\frac{Y_r}{r^2}+r U_h\right).
 \quad}                                                             \tag{1a}
$$
可把 $Y_r$ 换成 $C\min(X_r,M/h)$。这个式子允许对同一个正场改变截断半径。

作为特例，当 $G(x)\le C(1+|x|)^{-1-\eta}$，$0<\eta<1/2$，可取 $U_h\le M^2$，得到
$$
               \boxed{\qquad
               \rho(h)\le C M(h)^{2\eta/(1+\eta)} .
               \qquad}                                              \tag{2}
$$
这一特殊幂界也由[正场截尾后吸收](../arm/stiffness.md#截尾后吸收)得到，保留 $U_h$ 的幂界见[放开镜面约束](../arm/orientation.md#在临界谱中的改进)。以下直接给 (1)，无需二点的两尺度下增长。

## 保留带场横向核

在[正场角流面和 (4)](../arm/orientation.md#角流面和)中，先不把 $\langle Y_uY_{\bar v}\rangle_h$ 放大至零场。于是
$$
                0\le D_t(q)\le C\big[k_h(2t+1)+U_h\big],
                             \qquad t\ge1.                            \tag{3}
$$
这里
$$
             D_t(q)=\sum_z K^{(h)}_{00}(t,z)e^{\mathrm i q\cdot z}.
$$
其中 $q=(q_1,q_2)$ 为切向频率。对于 $t\ge1$，它是正时间转移的谱矩，且
$$
   0\le D_t(q)\le C e^{-c|q|_\infty t}
       [k_h(\max(1,\lfloor t/2\rfloor))+U_h].                           \tag{4}
$$
时间键在时间反射下改变符号，故离接触的 $-\langle jj\rangle$ 恰为反射配对。具体以 $0$ 到 $1$ 的角流在时间零反射空间中作向量，时间 $t-1$ 步转移及横向平移的配对即为 $K^{(h)}_{00}(t,z)$。由[联合谱锥](../../ward/flux/cone.md#联合谱的下界)，$D_t(q)$ 至多为 $D_{\lceil t/2\rceil}(q)$ 乘 $\exp(-c|q|_\infty\lfloor t/2\rfloor)$，先对动量测度作比较，再由正场下电流二点可和性逐点使用。该谱锥在齐次场下常数一致，因为证明只用[有界局部词的分离插值](../../ward/flux/chart.md#结论)和坐标、面对角反射，附加单点势不改这些反射正性，插值中用上确界范数，无须场下磁 Wick 估计。由 (3) 得 (4)。

## 同尺度的空间差分

记 $N(t)=K^{(h)}_{00}(t,0)$ 和 $U(t)=-K^{(h)}_{00}(0,t,0)$，均非负递减。由 (4) 积 $q$，
$$
             N(t)\le C t^{-2}(k_h(\max(1,\lfloor t/2\rfloor))+U_h).
$$
对切向轴上两键作一次面对角反射，再沿原切向轴作反射 Cauchy，得 $U(t)\le\sqrt{U(\lfloor t/4\rfloor)N(\lfloor t/4\rfloor)}$，即[横法方向对换](../../ward/trace.md#横轴的正下密度)的同一构造。任意方向两键也用最大坐标反射。写 $s=2^j$，$u_j=s^2 U(s)$、$n_j=s^2 N(s)$，则任意固定 $\epsilon>0$ 有
$$
       u_j\le\epsilon u_{j-2}+C_\epsilon n_{j-2},\qquad
       n_j\le C[k_h(2^{j-1})+U_h]
$$
于充分大 $j$。取 $\epsilon<2^{-8}$ 即有
$$
          \sum_{2^j\le C r}2^{3j}(u_j+n_j)
                         \le C'(Y_r+r^3 U_h).                        \tag{5}
$$
确实 $\sum_{2^j\le Cr}2^{3j}k_h(2^{j-1})\le C' Y_r$，用 $k_h$ 非增和 $Y_s\lesssim(s/r)^3 Y_r$（$s\ge r$），有限个初项由 $Y_r\ge1$ 吸收。因此
$$
 \begin{aligned}
 \sum_{0<|x|_\infty\le r}|x|^2|K^{(h)}_{ij}(x)|
                &\le C (Y_r+r^3 U_h),\\
 \sup_{|x|_\infty\asymp s}|K^{(h)}_{ij}(x)|
                &\le C (Y_s/s^5+U_h/s^2).
 \end{aligned}                                                       \tag{6}
$$
这里两条边的中心距离在使用反射后只缩小固定倍，轴值由固定早几档控制。第二行用 (5) 中的一项即可。由[格基差分](../../infrared/stiffness.md#两端紧性)的空带转移，第二行还可在相应锥内作 $l$ 阶差分，右端再乘 $C_l s^{-l}$，因为证明中两个平方根均读距离 $\asymp s$ 的电流二点。

取 $a=1/r$，直接比较 $L_h(0,a,a)$ 与 $L_h(a,0,0)$。在 $|x|_\infty\le 2r$ 内用偶的光滑截断，余弦差至多 $C|x|^2/r^2$。由 (6) 第一行这部分至多 $C(Y_r/r^2+r U_h)$。外部逐个光滑二进壳及固定方向锥分割，两项各自分部求和。在每个锥中选一个格基方向使频率投影模至少为 $c/r$，用 (6) 的四阶差分，每壳付 $C(r/s)^4(Y_s/s^2+sU_h)$。由 $Y_s\lesssim (s/r)^3 Y_r$，总费用同阶。最后由[轴向 Ward 等式与横向单调性](../../infrared/stiffness.md#与正场的对接)，
$$
          L_h(a,0,0)\le C h M r^2,\qquad
          \rho(h)\le L_h(0,a,a),
$$
得到 (1)。再由同一 Ward 等式，
$$
   \rho(h)-L_h(a,0,0)=h^2\sum_x\langle Y_0Y_x\rangle_h
       \left(\frac{x_0^2}{2}-\frac{1-\cos(ax_0)}{2-2\cos a}\right).
$$
各项非负，因 $x_0$ 是整数。在 $|x_0|\ge 4r$ 上括号至少为 $c x_0^2$。将左端上界于 $L_h(0,a,a)-L_h(a,0,0)$，再对坐标置换相加，得到 (1a)。

取 $r$ 与 $M^{-2/(1+\eta)}$ 同阶。由[临界盒和下界](../growth.md)和[有限窗正场下界 (1)](../../lee/volume.md#有限尺度的不等式)，在小场下有 $h\le C M^3$。具体取 $s$ 使 $h^2 s^3 X_s\asymp1$，则 $M\gtrsim h X_s$，而 $X_s\gtrsim s^{3/2}$ 给 $M^3/h\gtrsim X_s^2/s^3\gtrsim1$。于是 $hMr^2\lesssim M^{4\eta/(1+\eta)}$，其余两项均至多 $C M^{2\eta/(1+\eta)}$，得到 (2)。非小场用 $\rho(h)\le\beta_\chi$ 与 $M$ 单调即可。
