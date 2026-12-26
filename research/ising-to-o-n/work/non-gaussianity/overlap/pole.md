# 双臂各切一次与直连末图再开一访不能同时消失

**研究推导，待复核。** 取[双弱端放大](../frame/zoom.md)的假设和单位，固定有限 $N\ge3$，内端宽纪录 $3/2<\rho<2$，W 及相应共同子列。两外端先取同一个 $w$。论证也允许两外端 $w,w'$ 不同。先取[磁化率端点](../../continuity/endpoint.md)的偶周期热力学极限。对没有预设极限的桥读数可照放大时取足够大的有限周期图。用磁源 $z=s^1+\mathrm i s^2$，$V$ 为单色二点，$G$ 为磁核极限。用 $\lambda$ 定标 $w$ 到内磁窗的单臂，用 $m$ 定标从 $w,w'$ 到内磁窗的两条指定臂。

## 两个正项与一项扣除

记内坐标 $y_i=(i-o)/r$，$b=b_r$，非负紧支钟 $v$ 的时间为 $L(v)=\sum_i v_i T_i/(r^3 b)$。内磁窗 $f$ 已带格点单位。设
$$
      \nu=\mu_{ww'}/m,\quad
      \Xi=\Pi_{(w,f),(w',f)}/m,\quad
      Q_q(v)=\int L(v)\,d\mu^q_{f,f},\qquad Q=Q_{\mathbf1}.
$$
$Q_q$ 只在扣掉直接桥的真实时间后读取，格点半径也随之改变。$\Xi$ 上两臂的时间分别写 $L_1,L_2$。存在固定非负非零光滑紧支 $v,f$，支撑相距严格正，满足
$$
 \boxed{\qquad
    \liminf \left\{4\int L_1(v)L_2(v)\,d\Xi+
                 2\int L(v)[Q_q(v)-Q(v)]\,d\nu\right\}>0 .
           \qquad}                                                  \tag{1}
$$
给定一个开盒，可以令两个支撑都在其内部。若后一项的上极限非正，则 $\Xi$ 归一后两条臂各有一份固定正时间的概率有正底。确实 $\|\Xi\|\to(\int f)^2>0$，由[双臂高矩](limb.md#结论)，两时间乘积一致可积，先截断两臂再用 (1)。如 $w=w'$，可将终窗扩大到任何支配所选 $f$ 固定倍数的内窗，再按其自身质量归一，结论仍成立。

直接桥的条件磁矩由[一次取样](../frame/direct.md)控制。这里的 $Q_q$ 还包含一次真实时间，不能仅按条件磁矩替换。

## 一枚正荷和两枚正荷

设
$$
 \begin{aligned}
     D(v)&=\sum_i v_i \bar z_i^2/(r^3 b),\qquad
           S=D(v)+t z_f,\\
     Z_0(t)&=\langle e^S\rangle,\quad
     Z_1(t)=\langle z_w e^S\rangle/\lambda,\quad
     Z_2(t)=\langle z_w z_{w'}e^S\rangle/m,\\
     B(v)&=\langle z_w z_f D(v)\rangle/\lambda,\qquad
     A(v)=\langle z_w z_{w'}D(v)\rangle/m=2\int L(v)\,d\nu,\\
     U(v)&=[t^2]Z_2-A(v)Q(v).
 \end{aligned}
$$
$U(v)$ 就是 (1) 大括号内的量。按[翻转活动腿 (5)](argument.md#全部反号以后)，两外端可以各经一枚二荷接到磁端，或各接同一枚二荷，另一枚二荷留到直接桥的末图。因此
$$
           [t^2]Z_2=4\int L_1(v)L_2(v)\,d\Xi
                      +2\int L(v)Q_q(v)\,d\nu .
$$
这两项作为 $v_i$ 的二次式均有非负系数。

用下标 $i$ 代表在 $v$ 处沿 $r^3\delta_i$ 的方向微分。例如
$$
  Q_i=\frac{\langle z_f^2\bar z_i^2\rangle}{2b},\qquad
  B_i=\frac{\langle z_w z_f\bar z_i^2\rangle}{\lambda b},\qquad
  A_i=\frac{\langle z_w z_{w'}\bar z_i^2\rangle}{m b}.
$$
在内紧区、与 $f$ 支撑有固定正距时三者有统一上界，且 $A_i$ 有统一正底。用[逐点界](../onset/pin.md)、[近远腿 (3)](../twoplane/regular.md#结论)与[带窗三点](../offdiagonal/window.md#把窗当作单腿)。特别 $A_i$ 的两侧常数在一座预定紧盒内与 $f$ 无关。

## 格点子窗上的一致交错

固定非负光滑钟 $v$。先允许换成任意格点表 $0\le a\le2v$。下面各式右边的 $Q,B,A,U$ 都按这份 $a$ 定义。只需假定 $[t^2]Z_2[v]$ 有界，由非负系数 $[t^2]Z_2[a]$ 也一致有界。则逐个固定系数有
$$
  \begin{aligned}
      Z_0[a]&=e^{Qt^2}+o(1),\\
      Z_1[a]&=Bt\,e^{Qt^2}+o(1),\\
      Z_2[a]&=(A+U t^2)e^{Qt^2}+o(1),\qquad U\ge-o(1).
  \end{aligned}                                                      \tag{2}
$$
误差对所有这些格点表一致。

先取 $a=v$。$Z_0$ 的 $t^{2j}$ 系数乘 $j!$ 是 $j$ 条 $f,f$ 共表桥每条读一份 $L(v)$ 的质量。由[逐桥追加](../nullcone/full.md#结论)在初图使用，前两阶分别给 $Q\to\alpha\int v(G*f)^2$ 及 $2[t^4]Z_0-Q^2\to0$。要传到格点子窗，只需注意 $Q^2-2[t^4]Z_0$ 逐项非负。固定正磁源 $z_f$ 后，逐次插入负荷，每次插入其余负荷的导数比只会降低，见[固定一侧源的比较](meeting.md#反号腿与有限图比较)。特别
$$
     \langle\bar z_i^2\bar z_j^2 e^{z_f}\rangle
           \le \langle\bar z_i^2 e^{z_f}\rangle
                     \langle\bar z_j^2 e^{z_f}\rangle ,
$$
所用空项 $\langle e^{z_f}\rangle=1$。故子窗上的差至多为原差的四倍。

现在用[单侧热算子](heat.md#保留稳定性与两种符号)。$Z_0$ 在 $t^2$ 的根参数平方和就是上述差，所以趋于零。沿正外腿两次插入，原点阶数先从零到一，再从一到零。因此第一次去掉原点幂后仍只有趋零的根参数，第二次最多新增一个不消失的参数。其余根参数和及公共指数与初图的 $Q$ 相差趋零，见[反号交错](label.md#给换接表的末图留一枚反号荷)。恢复常数和一次系数即 (2)。还原第二行时 $B$ 有界，第三行的额外根只需它乘 $A$ 有界，正由 $[t^2]Z_2[a]$ 控制。$a=0$ 时直接成立。以上对任意表列适用，故有一致性。

## 取一格点上的二次微分

反设 (1) 大括号内的下极限非正，固定 $v,f$，下节再选择。取 $U(v)$ 有上界的违例列。由于 $A(v)Q(v)$ 有界，(2) 适用，故可设 $U(v)\to0$。记 $\mathrm d\ell(i)=r^{-3} v_i$。则
$$
          \int |U_i(v)|\,\mathrm d\ell(i)\to0 .                     \tag{3}
$$
的确对任意 $|h|\le v$ 有 $U(v\pm\epsilon h)\ge-o(1)$。$U(h)$ 一致有界，由定义中的两份非负系数二次式在 $v$ 的值即可。展开后先取极限，再令 $\epsilon\downarrow0$，得一次变分趋零，取 $h_i=v_i\operatorname{sgn}U_i(v)$ 即可。

(2) 中两边的误差沿 $r^3\delta_i$ 作一次微分后，在 $\ell$ 的一次绝对均值仍趋零。确实每个固定 $t$ 系数是关于钟表的固定次数多项式，沿 $v+\tau h$ 在 $-1\le\tau\le1$ 一致趋零，插值再按误差符号取 $h$ 即证。结合 (3)，给任意固定 $\eta>0$，在 $Z_1,Z_2$ 积分中加因子 $1+\eta\bar z_i^2/b$ 后所得 $Z_{1,i}^\eta,Z_{2,i}^\eta$ 满足
$$
 \begin{aligned}
      e^{-Q t^2}Z_{1,i}^\eta
             &=t\big[(1+\eta Q_i t^2)B+\eta B_i\big]+o(1),\\
      e^{-Q t^2}Z_{2,i}^\eta
             &=(1+\eta Q_i t^2)A+\eta A_i+o(1)
 \end{aligned}                                                       \tag{4}
$$
逐系数在 $\ell$ 的一次绝对均值成立。此处不要求任意多次同点微分。

沿误差逐系数趋零的一列格点取聚点，右边字母暂表各自极限值，假定 $Q_i,B>0$。两条新式仍有
$$
     \Re\!\left(Z_{2,i}^\eta\overline{Z_{1,i}^\eta}\right)\ge0
                            \qquad(\Re t>0).
$$
这是因为旋转到实稳定变量 $u_i$ 上，新增的因子对应 $1-(\eta/b)\partial_{u_i}^2$，能分解为两个保稳定的一次算子。再对 $w'$ 的正荷源取对数导数即可。这里用的是一枚指定格点，未用若干平方微分之和的截断保稳定性。所取极限可在复紧集上代入 (4)，因为各 $Z_{j,i}^\eta$ 除去原点幂后在 $t^2$ 仍有非负根参数，首项有正底、下一项有界，故整函数在紧集上一致有界。

消去指数模平方，令
$$
              t=\epsilon+\mathrm i
                 \sqrt{\frac{B+\eta B_i}{\eta Q_i B}},
                      \qquad\epsilon\downarrow0 .
$$
第一行多项式在此虚轴根的导数为 $-2(B+\eta B_i)$，故第二行在根处的值必须非正。得到
$$
                        A_i\le A B_i/B .                            \tag{5}
$$
若所有 $Q_i$ 在所取支撑上有统一正底，$B$ 也有正底，按格点取违例子列即知 (5) 的正部误差在 $\ell$ 的积分趋零。两边在取极限以前的积分都精确为 $A$，因而
$$
         \int \big|A_i-A B_i/B\big|\,\mathrm d\ell(i)\to0 .          \tag{6}
$$
这要求两类一访在整个支撑上成比例。

## 两座盒上的比值

在给定开盒内平移原点。取 $f$ 为半径 $\delta$ 球内的光滑非负概率密度，$v$ 支在两座与 $f$ 支撑有正距的小盒，各在内部为正。第一座盒到原点距离介于 $2\delta$ 与 $4\delta$，第二座在固定正距外，$\delta$ 充分小。固定 $\delta$ 后，逐点一致有
$$
        p_i=V(i,f)/\sqrt{g_r}\to (G*f)(y_i),\qquad
        Q_i\to\alpha (G*f)(y_i)^2 .
$$
第一式由磁核收敛，第二式由[磁链一访](../tensor/apply.md#结论)。后一式也可先对 $i$ 取光滑平均，由[带窗公式](../offdiagonal/window.md#结论)通过两个普通窗的碰撞，再作平移。把 $i$ 移到附近格点只使两个光滑窗平移相同距离，误差由宏观位移乘固定光滑包络上的相应三点上界控制，故从平均可传到逐点。特别 $Q_i$ 有正底。

由[单点弱腿比较](../twoplane/weak.md#第二端放到固定倍数的大胞)，
$$
              B_i\ \ge\ \frac{V(w,i)}{\lambda\sqrt{g_r}}\,
                                  \frac{Q_i}{p_i}.
$$
前因子在固定紧盒内一致有正底。$G$ 是非零正 Yukawa 混合，在小距离至少为牛顿核的固定正倍数，故第一座盒上 $B_i\gtrsim1/\delta$，也有 $B>0$ 的统一下界。第二座盒则由[近远腿逐点上界 (3)](../twoplane/regular.md#结论)得到 $B_i\lesssim1$，只用了 $f$ 的积分和两盒距离。两处 $A_i$ 的正上下界与 $\delta$ 无关。先固定充分小的 $\delta$ 使 $B_i/A_i$ 的两个值域相隔，再沿格距列取限，即与 (6) 矛盾。这就证明 (1)。

尚须处理 (1) 中的后一项。它在同一直接桥末图中用一条**新桥**的一次时间，直接桥自身二次时间小并不直接消去该项。

## 正增量的一阶约束

保留固定非负 $v$ 及上述分离条件，设 $B$ 有正底，$[t^2]Z_2[v]$ 有界。此时不令 $U$ 趋零。仍以 $\ell$ 和沿格点的方向微分为记号，则
$$
 \boxed{\quad
    U_i\ \ge\ \frac{B_i}B\,U+
          Q_i\left(\frac{B A_i}{B_i}-A\right)_+
                          -o_{L^1(\ell)}(1) .
    \quad}                                                         \tag{7}
$$
特别积分后由二次齐次性得
$$
                U\ \ge\ \int Q_i
                    \left(\frac{B A_i}{B_i}-A\right)_+
                              d\ell(i)-o(1).
$$
这里固定支撑上 $B_i,Q_i$ 均有正底。

为证，(4) 第二行右边仍有
$$
       (1+\eta Q_i t^2)(A+U t^2)
                               +\eta(A_i+U_i t^2)+o(1).
$$
各方向导数 $U_i$ 在 $\ell$ 的一次范数有界，因 $U$ 是两份非负系数二次式之差，故可在 $|U_i|$ 有界的格点列上取极限。沿用同一个虚轴根，第二行的值非正，得到
$$
        U_i\ge \frac{B_i}B U+
           \frac{\eta Q_i B}{B+\eta B_i}
                   \left(A_i-\frac{A B_i}B\right)
$$
对每个固定 $\eta>0$ 成立。先在可数个正有理数上取极限再对 $\eta$ 取上确界即可。因而 (7) 的负部误差依 $\ell$ 测度趋零。又 $U_i\ge-A_i Q-A Q_i$ 由非负系数逐项成立，故负部有界，得到所写的一次范数结论。式 (7) 也可只在 $v$ 支撑的一小部分积分，不要求单点导数均为正的先验输入。
