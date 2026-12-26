# 真二荷、非高斯自旋和一次流的共同复返列

**研究推导，待复核。** 采用[真二荷盒和的正幂下界](../../../ising-to-o-n/work/xy-cft/endpoint/power.md#真二荷壳在正下密度半径上有正幂下界)。下文把二荷增长纪录、一荷和二荷的两向指数、格距上的流下界以及任意重叠磁窗的一次 Ward 插入选在同一子列。对二荷直接使用 $z_x^2$。不要求标准柱曲率上界、精确伸缩律、共形性或全格距极限。

## 结论

在三维最近邻零场自由 XY 取 $\beta_\chi$。记 $z_x=e^{\mathrm i\theta_x}$，$G(x)=\langle z_x\bar z_0\rangle$、$K(x)=\langle z_x^2\bar z_0^2\rangle$，$X_R,Y_R$ 分别为它们在最大范数盒 $Q_R$ 中的和。置
$$
      g_R=G(Re_1),\quad b_R=\sqrt{K(Re_1)},\quad
      Z_R(f)=\frac1{R^3\sqrt{g_R}}\sum_x f(x/R)z_x,\qquad
      U_R(f)=\frac1{R^3 b_R}\sum_x f(x/R)z_x^2 .
$$
可选一列二进 $R\to\infty$，有以下同时结论。

* $(Z_R,U_R)$ 有联合随机温和分布极限 $(Z,U)$，并有所有固定阶混合矩收敛。两点核均无原点质量。按格胞延拓，任意固定个磁位置的混合矩密度局部强 $L^{1+\delta}$ 收敛，$\delta>0$ 可取共同的数。一荷二点还局部强 $L^2$ 收敛。$Z$ 非高斯，$\langle U\bar Z\bar Z\rangle$ 在所有互异位置严格正。分离核给出同一套一荷与二荷的局域 Wightman 场。
* 极限二点写成 $G_*(r),K_*(r)$，欧氏单位距离均为一。存在
  $$
                 1<q<y<3/2
  $$
  使两个方向 $r\downarrow0$ 和 $r\to\infty$ 都有
  $$
      \boxed{\qquad G_*(r)=r^{-q+o(1)},\qquad K_*(r)=r^{-2y+o(1)} .\qquad} \tag{1}
  $$
  两场联合律按各自的二点单位换元，可沿趋零和趋于无穷的二进倍率各自返回本身。这里的 $q,y$ 并未认定为原格所有尺度的指数。
* 用[净流出号](../current/port.md)插入一次带源净流，允许有限个一荷、二荷窗及其共轭随意重叠，也允许流与它们重叠。所得混合测度在同列收敛，满足下节的 Ward 公式。特别 $U,\bar U$ 两端有单位一荷的两倍通量。这里的一次插入不预设流有随机场极限。
* 以 $N(l),V(l)$ 分别表示带负号的法向角流二点及切向角流二点，按原格单键读。对每个 $\zeta>0$ 有 $c_\zeta>0$ 使
  $$
    \boxed{\qquad
       \liminf_R (tR)^4
           \min\{N(\lfloor tR\rfloor),V(\lfloor tR\rfloor)\}
                   \ge c_\zeta\min(t^\zeta,t^{-\zeta})
                       \qquad(0<t<\infty).
     \qquad}                                                       \tag{2}
  $$
  每个正距紧区间有共同正下界，没有加任何分离两流的上界。另有趋零和趋于无穷的两串 $t$，右边可用同一正常数。特别[有界电荷尺度](../current/atom.md#结论)的严格分离两流匹配在本列上不成立。

## 先用二荷和选根

[正幂下界](../../../ising-to-o-n/work/xy-cft/endpoint/power.md)给 $Y_R\ge R^\eta$ 于全部充分大 $R$，取 $0<\epsilon<\min(\eta,1)$。用 $Y_{2^j}2^{-\epsilon j}$ 从起点至今的纪录作标志 $I_j=1$。由[壳与盒的比较](../../../ising-to-o-n/work/large-charge/hardycharge.md#选点)，$Y_{2R}/Y_R$ 有共同上界，故截至任一充分大的 $n$ 至少有 $cn$ 个标志。每个标志满足
$$
   \frac{Y_s}{Y_R}\lesssim(s/R)^\epsilon,\qquad
   \frac{X_s}{X_R}\lesssim(s/R)^{(3+\epsilon)/2}
                       \qquad(1\le s\le R).                         \tag{3}
$$
第二式和同盒四阶亏损的统一正下界来自[两种增长纪录 (3)–(4)](../../../ising-to-o-n/work/xy-cft/winding/record.md#同一列的两个性质)。同处给
$$
   X_R\asymp R^3g_R,\quad Y_R\asymp R^3 b_R^2,\qquad
   \frac{a_s}{g_R}+\frac{b_s}{b_R}\lesssim(R/s)^\sigma ,
        \quad a_s=X_s/s^3,\quad \sigma=(3-\epsilon)/2<3/2 .         \tag{4}
$$
对任一固定外倍率，轴值之比还有正下界，由半径一半的上界和正转移对数凸性即可。故每枚标志是[一荷和二荷的合格壳](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#结论)，其参数可取任意固定 $0<\lambda<1/2$。

## 磁矩不需删掉接触

对 $n$ 个带号标签 $q_i\in\{\pm1,\pm2\}$，用 $D_i=1\vee\min_{j\ne i}|x_i-x_j|_\infty$，令 $C_R(\mathbf x)$ 是原格角色矩乘各槽的 $g_R^{-1/2}$ 或 $b_R^{-1}$。由[各点隔离界 (1)](../../../ising-to-o-n/work/large-charge/isolation.md)，允许重合，按 (3)–(4) 得
$$
   0\le C_R(\mathbf x)\le (Cn)^{Cn}
      \prod_{i=1}^n \big(1+R/D_i\big)^{\sigma |q_i|/2}.              \tag{5}
$$
若 $D_i>R$，可先把隔离半径截到 $R$。在物理位置的格胞延拓上用最近距加 $1/R$ 代替 $D_i/R$，只损失常数。取 $(1+\delta)\sigma<3/2$，按[最近点有向图](../../../ising-to-o-n/work/xy-cft/integrated.md#最近点有向图)，右端的 $1+\delta$ 次方有与 $R$ 无关的局部可积支配。也可直接分成有限多张最近点图，除去入度零的顶点后，最小距离无平手时只余二环，其指数和 $<3$。平手集在连续坐标用 Euclidean 最近点即可舍去。

由[分离解析图](../../../ising-to-o-n/work/embedding/association/harmonic-array.md#解析图)可在所有互异位置取共同局部一致极限。于是 (5) 给出所述强收敛，一荷二点用 $2\sigma<3$。在固定单位盒，(5) 或[二荷的自身高矩](../../../ising-to-o-n/work/large-charge/hardycharge.md#定理)给每一固定矩的一致上界。按平移盒求和可用于 Schwartz 测试，二阶界给[随机温和分布紧性](../../../ising-to-o-n/work/os/field.md)，取联合弱子列并以较高矩传每个固定阶。标志的同盒亏损用 (5) 在指示窗上保留，故 $Z$ 非高斯。每个分离位置的三点由[有限桥 (1)](../../../ising-to-o-n/work/embedding/association/harmonic-bridge.md#结论)在当前两种单位下有严格正下界。由于合格参数 $\lambda<1/2$，分离核的联合旋转及实时间局域性直接来自[一荷与二荷的联合局域场](../../../ising-to-o-n/work/embedding/association/harmonic-complete.md#结论)。对角上的积分没有单独项，所以各磁矩在整个测试空间都旋转不变。尚未由矩增长证明二荷的欧氏律由矩唯一决定。

## 一次流的共同测度

令 $A_R(h)$ 为格距 $1/R$ 的逐键线积分。对磁腿格点乘积窗用 $R^{-3n}\prod f_i(x_i/R)$ 求和，仍保留 (5) 的各腿单位，以 $\mathcal J_R(\mathbf f;h)$ 表示在相同荷表下插入 $(n,A_R(h))$ 的方括号，$n$ 在此配对中为整数净流。固定磁点时将每条键的期望沿物理线段摊开。由[任意整数荷的逐面绝对和 (1)](../current/port.md#结论)，在流的第 $j$ 个坐标分量中，变化量投影到该坐标被
$$
               \tfrac12\sum_i |q_i|\,C_R(\mathbf x)\,du_j
$$
支配。对磁位置求和及 (5) 给所有位置的联合测度局部紧性，以及任一聚点对磁位置和流位置每个对应坐标投影的同一支配。不仅磁点彼此重合处无质量，流与任一磁点重合处也无质量。平移分盒和上述界给温和增长。可同时取全部有限荷表及流分量的子列，传入任意紧支连续测试。特别有
$$
  \boxed{\quad
    \mathcal J(\mathbf f;d\xi)
      =-\sum_i q_i
        \left\langle\prod_{l\ne i}\Phi_{q_l}(f_l)\,
                               \Phi_{q_i}(f_i\xi)\right\rangle ,
    \quad \Phi_1=Z,\quad\Phi_2=U,\quad\Phi_{-l}=\overline{\Phi_l}.
        \quad}                                                     \tag{6}
$$
这是格点势差公式，不需流的二次矩。$q_1=2,q_2=-2$ 且两窗非负互离时，势分别取一、零，给出非零读数。亦可在三个互离小盒放 $2,-1,-1$，由严格正的三点得到相应的非零混合响应。

## 同时读两种增长与返回

说明如何在前面各次取列时保证 (1) 和复返。对每个二进指标 $j$ 记录 $I_j$、$\log_2 X_{2^j}$ 与 $\log_2 Y_{2^j}$ 的单步增量，并记录按各自盒二阶单位定标的联合场律。即 $Z_R,U_R$ 中先把 $g_R,b_R$ 换成 $a_R,\sqrt{Y_R/R^3}$。还记录上节的一次流测度，同样换单位。单步增量非负有界。全体下标而非仅有标志时，磁矩用普通 Wick 和[二荷高矩 (2)](../../../ising-to-o-n/work/large-charge/hardycharge.md#定理)及 Hölder，一次流用逐面界，故这些坐标都相对紧。在有限标签表中，磁矩的求和可先取非负窗的绝对值，所有角色矩非负。再记录[平滑荷比的增量](../../../ising-to-o-n/work/xy-cft/virial/slope.md#两项同时的单向比较)，即对 $3/2<\rho<3$ 记
$$
 A_j=\max_{i\le j} 2^{-\rho(j-i)}a_{2^i},\qquad
 B_j=\max_{i\le j} 2^{-\rho(j-i)}b_{2^i},\qquad
 L_j=\max_{i\le j}\log_2(A_i/B_i),\quad v_j=L_j-L_{j-1} .
$$
$v_j$ 非负有界，且 $L_j-\log_2(A_j/B_j)$ 一致有界。

用[二进平移表](../../../ising-to-o-n/work/non-gaussianity/selection/return.md#用磁场律作为表中坐标)的前缀经验极限，得平稳概率。选一张满足 $I_0=1$ 的支撑表，要求双向遍历极限、双向返回和下述概率一的结论都成立。这样的表有正概率可选。记 $X,Y$ 增量的条件遍历均值为 $\lambda_1,\lambda_2$。沿一条实现此表的真实标志列工作，必要时再抽取前面各项。各个固定二进倍率的盒质量比都由标志列的核积分确定，因两点无接触且盒边界无质量。对 $G,K$ 轴值也可用同一换元，由分离核的连续性。故平移表中的联合场与一次流就是同一份极限按对应倍率重标，沿返回 $I_m=1$ 且整张表回到原表的子列，轴值单位与盒单位之比也返回。后一点可把分离二点在两单位的轴值比直接加入表中，标志处有正下界。流窗的伸缩按一形式的逆长度因子，逐键积分恰好相容。

由 (3) 向过去取遍历极限得 $\lambda_2\ge\epsilon$、$\lambda_1\ge(3+\epsilon)/2$。由[无质量高斯的判别和滑动红外](../../../ising-to-o-n/work/xy-cft/slope.md#合并两种选择时的精确损失)，非高斯部分 $\lambda_1<2$。而在有标志的下标，(4) 给 $A_j\asymp a_R$、$B_j\asymp b_R$。比较任意两处标志，$L$ 的差与
$$
       \Delta\log_2 X-\tfrac12\Delta\log_2 Y
                            -\tfrac32\Delta j
$$
只差一致常数。故沿任意无穷多次标志的返回，$v$ 的遍历均值为 $\lambda_1-\lambda_2/2-3/2$。

这个数在所选部分几乎处处严格为正。确实若有正概率为零，非负性使该不变部分上 $v_i=0$ 对所有整数 $i$ 同时成立。取一张有标志的非高斯双向复返表。任意两枚返回标志上的真实 $b/a$ 比有与返回间隔无关的双边常数。照[联合纪录证明的 (2)](../../../ising-to-o-n/work/xy-cft/virial/slope.md#两项同时的单向比较)，在一个固定的返回间隔 $m$ 上用[远标的同号平方下界](../../../ising-to-o-n/work/xy-cft/drift/visits.md#同号两腿下界)。所需普通全历史和二荷包络都由两端的 (3)–(4) 给出，可把 $\rho$ 固定充分靠近三。先取真实格距极限，再让内返回倍率 $2^{-m}\downarrow0$，同号两腿的点裂反射平方有正下界。可是[伸缩不变概率的非高斯部分](../../../ising-to-o-n/work/xy-cft/kelvin/orbit.md)上，同号点裂必须为零。矛盾。

取 $q=3-\lambda_1$、$y=(3-\lambda_2)/2$ 即得 $1<q<y<3/2$。标志在这张表的两方向都有相同的严格正频率，因条件频率为零的部分几乎处处无标志。每个足够远下标 $m$ 距左右两侧最近标志都为 $o(|m|)$，否则沿一段固定比例空段的两端不能有同一正频率。在有标志的倍率上，(4) 及盒质量的双向遍历极限给 (1)。任意中间半径按轴值单调夹在左右标志间，即得 (1) 全部。

## 同列的流下界

每枚真实标志有 $R^3 g_R\gtrsim X_R$，由[一次磁增长给出的流带 (1)](../current/band.md#一步结论)，有共同的 $d,c>0$，在 $[dR/2,dR]$ 上有 $l^4\min(N(l),V(l))\ge c$。现在任取表内的 $I_m=1$，在实现列上充分大后 $2^m R$ 也有标志。将上述固定带换成 $[d2^m/2,d2^m]$ 的物理距离带。若 $t\le d2^m$，轴值不增给
$$
       \liminf_R (tR)^4\min\{N(\lfloor tR\rfloor),V(\lfloor tR\rfloor)\}
                         \ge c\,(t/(d2^m))^4 .
$$
取不小于 $\log_2(t/d)$ 的最近标志，用刚才的相对间距趋零即得 (2)。在 $t=d2^m$ 上给同一正下界。全过程只用了可数多个固定倍率，没有将回看纪录假定在原格所有半径成立。
