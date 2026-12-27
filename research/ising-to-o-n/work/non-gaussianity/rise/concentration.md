# 双臂同时无时间迫使直连一访集中

**研究推导，待复核。** 用[同号多点](roots.md)及[双臂高矩](tandem.md#两个单位)的三维最近邻四分量模型、偶周期磁化率端点与原温度周期热力学极限。假设 W，取[共同纪录、严格向外幂和有效图](read.md)，$3/2<\rho<2$。以下 $D=sK$ 是测量区内部的固定比例盒，保留非负弱端 $U,P$，普通终窗 $F=\mathbf1_D/(s^3\sqrt g)$ 及
$$
         M=\tfrac12\langle z_U z_P\bar z_F^2\rangle_q,\qquad
           A=\int L_D\,d\mu^q_{U,P}.
$$
位置求和及实际时间的单位仍为 $d\ell=s^{-3}d\#$，$L_D=T_D/(s^3b)$。记 $\Pi_F$ 为两条臂 $U\to F,P\to F$ 共同扣量的未归一测度。

## 结论

令 $A>0$。若在一列上
$$
           \int L_D^1 L_D^2\,d\Pi_F=o(A),
                                                                    \tag{1}
$$
则直连桥的相对一访密度
$$
     \boxed{\qquad
         A_i=\frac{\langle z_U z_P\bar z_i^2\rangle_q}{2bA}
                         \longrightarrow0\quad\text{依格胞测度}.
       \qquad}                                                       \tag{2}
$$
$\int_D A_i\,d\ell=1$，故其几乎全部质量都在体积分数趋零的集合上。特别地，若 $M/A$ 有上界，(1) 还使任意 $p>1$ 的直连高矩满足 $\int L_D^p\,d\mu^q_{U,P}=o(A)$。若 $M/A\to0$，由[合计高矩](tandem.md#结论)和 Hölder 自动有 (1)，两个必要条件同时成立。

先独立证明 (2)，只需[分离角词](../frame/chamber.md#结论)和[单弱端一访](../frame/restart.md#结论)的有效性。在 $M$ 远小于两端普通行之积时，下述交错也不除以两端普通行的乘积。

### 在直连桥的切口分配两个平面

取一列 $A>0$ 且
$$
                  \int L_D^1L_D^2\,d\Pi_F=o(A) .                   \tag{3}
$$
在这个条件下取 $m=2A$，给一根弱腿取 $\lambda=V_q(U,F)$。可在足够大的周期上使用同样检验，或直接在有限图序列证明。$\lambda>0$，否则第一根到盒内无路，$A$ 为零。

任取支在盒内的非负非零光滑普通窗 $f$，逐点至多为 $C_f F$，$C_f$ 固定。取格点权 $0\le v_i\le2$ 于 $D$，其余为零，记 $L(v)=\sum v_iT_i/(s^3 b)$。用[同号钟](../overlap/pole.md#一枚正荷和两枚正荷)的记号
$$
 \begin{aligned}
     S&=\sum_i v_i\bar z_i^2/(s^3 b)+t z_f,\qquad
      Z_0=\langle e^S\rangle_q,\quad
      Z_1=\langle z_U e^S\rangle_q/\lambda,\quad
      Z_2=\langle z_U z_P e^S\rangle_q/m,\\
     Q(v)&=[t^2]Z_0,\qquad B(v)=[t]Z_1,\qquad
            A(v)=Z_2(0)=2\int L(v)\,d\mu^q_{U,P}/m .
 \end{aligned}
$$

$\mathbf1$ 表整盒指示，故 $A(\mathbf1)=1$。把 $v$ 的系数分别记为 $Q_i,B_i,A_i$，按 $d\ell$ 求和。精确地，
$$
       Q_i=\frac{\langle z_f^2\bar z_i^2\rangle_q}{2b},\quad
       B_i=\frac{\langle z_U z_f\bar z_i^2\rangle_q}{\lambda b},\quad
       A_i=\frac{\langle z_U z_P\bar z_i^2\rangle_q}{m b}.
$$
$A_i$ 没有逐点上界。记 $p$ 是以 $q$ 为起表走完 $U\to P$ 后的图，$Q_p(v)$ 在该图计算，$\Pi_f$ 用终窗 $f$。按[两项分解](../overlap/pole.md#一枚正荷和两枚正荷)，
$$
     [t^2]Z_2=\frac4m\int L^1(v)L^2(v)\,d\Pi_f
               +\frac2m\int L(v)Q_p(v)\,d\mu^q_{U,P}.
$$
尤其第一项由 (3) 一致趋零。第二项有逐系数的上界 $A(v)Q(v)$。确实在格点 $i$ 把直连桥切开，把 $U,P$ 各自接到 $i$ 的两段在第一张圆周取同号弱腿。另把 $Q_p$ 在第二张圆周上展开，接回以后正好是两张纯角表的共同矩，两个平面都保留实际半径，见[共同染色](../traceaxis/color.md#一份公共的底层测度)。由[两块反向关联](../../os/vector/cluster.md#振幅单调差与正链权)，两表的联合平均至多为各自的积。**要先在直连桥上选定这枚时间，才把两段做成同号表。** 因此
$$
                     [t^2]Z_2-A(v)Q(v)\le o(1).                   \tag{4}
$$

## 双臂的额外根消失

按[单标记的绝对误差](../frame/chamber.md#结论)和[单弱端一访](../frame/restart.md#结论)，可取共同子列使
$$
       Q_i=\alpha p_f(i/s)^2+o(1),\qquad
       B_i=2\alpha h(i/s)p_f(i/s)+o_{L^1}(1),                       \tag{5}
$$
其中第一项的误差对 $i\in D$ 一致，$p_f=G*f$ 是分离极限磁行，$\alpha=1/\sqrt2$。$h$ 为按 $\lambda$ 归一的 $U$ 行的强一次极限，按格胞函数解释第二式，$h>0$ 几乎处处。具体在较大的内盒用一个覆盖窗作[换胞](../frame/adjacent.md#结论)及一访的归一，再除以趋于正数的 $F$ 行，正性用[正比例子集的下界](../flux/visit.md#一访的正底)。可在选取子列后同时为任意给定的两枚 $f$ 保留同一份 $h$。$p_f$ 连续且在整盒有正下界，$B(\mathbf1)$ 有正下界。

对 $Z_0$，有
$$
           \sup_{0\le v\le2\mathbf1}
                     |2[t^4]Z_0-Q(v)^2|\to0 .
$$
事实上两处同号二荷各接两条 $f$ 腿时，按[同号源 Rayleigh](../overlap/meeting.md#反号腿与有限图比较)，左侧之差在取绝对值前逐项非正。其积上界由 (5) 逐点有界。两点法向相隔固定正比例时由分离角词取等，剩余位置只占任给小比例。此处两枚二荷同号，未出现二荷二点的不可积项。

现在对[一侧二次源](../overlap/heat.md#保留稳定性与两种符号)作两次正荷微分。按[根的两次交错](../overlap/pole.md#格点子窗上的一致交错)，逐个固定系数，关于 $v$ 一致有
$$
 \begin{aligned}
       Z_0&=e^{Q(v)t^2}+o(1),\\
       Z_1&=B(v)t\,e^{Q(v)t^2}+o(1),\\
       Z_2&=A(v)e^{Q(v)t^2}+o(1).
 \end{aligned}                                                       \tag{6}
$$
末式的理由是 $Z_0$ 在 $t^2$ 的根参数平方和趋零，第一根外腿使原点阶数增一，第二根使原点阶数减一。$Z_2$ 只有首个参数可能留下，去掉这一个参数后的根参数和加指数项为 $Q(v)+o(1)$。首个参数乘 $A(v)$ 非负，由 (4) 至多为 $o(1)$。不需要 $A(v)$ 有统一正底。可先在 $v>0$ 及严格正耦合图上读系数，再按连续性去掉这些限制。

## 在有界的那部分取等

反设 (2) 不成立。由 $\int A_i\,d\ell=1$，可取固定 $0<c<C<\infty$ 和子列，使
$$
       E_s=\{i\in D:c\le A_i\le C\},\qquad
                        \ell(E_s)\gtrsim1 .
$$
在 $v=\mathbf1_{E_s}$ 而非全盒取 (6)，另在被积式中插入 $1+\bar z_i^2/b$，得到 $Z_{1,i}^+,Z_{2,i}^+$。即在原值上加一次沿 $s^3\delta_i$ 的导数。写 $A'=A(v),\ B'=B(v),\ Q'=Q(v)$。前两项有统一正底，$B'$ 的下界用 (5)、$h>0$ 几乎处处及 $\ell(E_s)$ 的正底。则在 $E_s$ 上
$$
 \begin{aligned}
     e^{-Q't^2}Z_{1,i}^+
          &= t\,[B'+B_i+B' Q_i t^2]+o_{L^1}(1),\\
     e^{-Q't^2}Z_{2,i}^+
          &= A'+A_i+A'Q_i t^2+o_{L^1}(1).
 \end{aligned}                                                       \tag{7}
$$
只须保留第一行的一、三次和第二行的零、二次。事实上 (6) 每个固定次数的误差是 $v$ 的有界次多项式，在 $v+\tau u$、$|u|\le v$、$|\tau|\le1$ 上均匀趋零。插值再以误差的符号取 $u$ 即可。

插入因子的算子在实稳定变量下为 $1-b^{-1}\partial_i^2$，仍可分为两个一次算子。于是由[同一点的二次微分](../overlap/pole.md#取一格点上的二次微分)，$Z_{2,i}^+/Z_{1,i}^+$ 在开右半平面有非负实部。在零点展开，其 $t$ 系数非负，故
$$
       [t^2]Z_{2,i}^+\,[t]Z_{1,i}^+
                    \ \ge\ Z_{2,i}^+(0)\,[t^3]Z_{1,i}^+ .
$$
可先在稳定多项式上用实奇正实部有理函数的部分分式。除去原点极点，各项为非负倍的 $t$ 或 $t/(1+\lambda t^2)$，$\lambda>0$，再按系数取极限。共同乘上 $e^{-Q't^2}$ 不改变此式。对 $B_i$ 先作有界截断，用 (7) 得
$$
             \int_{E_s} (B'A_i-A'B_i)_+\,d\ell\to0 .
$$
确实 $Q_i$ 有统一正底，被截部分只需 $A_i\le C$ 和 $B_i$ 的一次上界。两项在 $E_s$ 上积分相等，因此
$$
            \int_{E_s}\left|A_i/A'-B_i/B'\right|d\ell\to0.         \tag{8}
$$
这里有意不在 $A_i$ 发散的格点上用 (7) 相乘。

取 $\mathbf1_{E_s}$ 的弱星极限 $e$，在盒内 $0\le e\le1$ 且积分有正底。左边第一份密度与 $f$ 无关。按 (5) 及 (8)，任意两枚这样的 $f$ 必有
$$
             p_f\ \big/\!\int e\,h\,p_f
                               \quad\text{在 }\{e>0\}\text{ 上几乎处处相同}.
$$
这里用 $h>0$ 取消公共因子。取两处相隔的内密度点，在第一处周围取小半径概率窗。由[分离磁核](../tensor/apply.md#结论)的正 Yukawa 混合，第一处附近的 $p_f$ 可任意大，第二处附近一致有界。改用一枚固定正窗则两处都在固定正上下界之间，矛盾。这证明 (2)。

## 从浓度到高次时间消失

补出 (2) 的高矩推论。对任意格点集合 $E\subset D$，在[同号固定点的分格](tandem.md#一层不能承载正量时间)中将所有真标记限制到 $E$，取足够大奇数 $k$。未带树费的自由分量根每处可多乘
$$
                     C\min(1,L^3\ell(E))
$$
（这一行 $L=s/d$ 是格胞尺度比）。取一个这种根就够。按相同的递推，取 $k(3-\rho)>39$，非空 $E$ 在底档有 $\ell(E)\ge s^{-3}$，得到
$$
                 \int L_E^k\,d\mu^q_{U,P}
                     \lesssim \ell(E)(M+A).
$$

若 $M\lesssim A$，取 (2) 所给 $\ell(E)\to0$ 而 $\int_{D\setminus E} A_i\,d\ell=o(1)$ 的一列集合。在 $E$ 用上界和全体一次矩插值，在余集用全体高矩与余集一次矩插值，得所述 $p>1$ 的消失。特别地，对每个固定 $\epsilon>0$，在充分晚的有效图上有
$$
    \int L_D^2\,d\mu^q_{U,P}
                   \le \epsilon A+C_\epsilon M,\qquad
      A\le \epsilon \|\mu^q_{U,P}\|+C'_\epsilon M .
$$
第一式若不成立，由[高矩界](tandem.md#结论)可取 $M/A\to0$ 的反例，已证不可能。第二式用 Cauchy 即得。此处不能舍掉桥总质量乘小常数，因为尚未排除极多的短时直连。
