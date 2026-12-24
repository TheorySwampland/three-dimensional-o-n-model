# 一条弱桥在两个荷比匹配的内尺度上同时计时

**研究推导，待复核。** 三维最近邻零场铁磁单位球面，固定整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的平移不变态工作，先取热力学极限。假设 W。取 $r\ll s\ll R$，两处比值均趋于零，$r,s$ 为[可积二荷牛顿纪录](../arrival/hard.md#时间读数)，$R$ 为宽二荷纪录。记 $g_d=V(0,de_1)$，$b_d^2=\langle z_0^2\bar z_{de_1}^2\rangle$，$m_d=d^3 b_d$，$z=s^1+\mathrm i s^2$。沿用[同点一访比](../saturation/dust/metric.md#结论)的 $c_d,T_0,u_d$。本页要求
$$
                c_s/c_r\to1,\qquad c_s\to0 .
$$
两者均有 $c_d\sim b_d/(\sqrt2 g_d)$。未假定任何两个尺度之间的普通磁振幅之比有正下界。

## 结论

外端 $w$ 用 $R$ 级固定非零非负光滑环带窗。内端 $f$ 用 $r$ 级光滑紧支概率密度，格点权正比于 $f(i/r)$。令 $\mathbb P$ 为从 $w$ 到此内端的普通桥概率，$T_x$ 为在 $x$ 的实际时间。记
$$
         L_d(h)=m_d^{-1}\sum_x h(x/d)T_x,\qquad G(x)=1/|x|_2,\qquad
          p_f=G*f,\qquad \alpha=1/\sqrt2 .
$$
沿共同子列令
$$
          \ell=\lim\frac{T_0(u_s,u_R)}{c_s}
               =\lim\frac{T_0(u_r,u_R)}{c_r}\in[1/2,1] .
$$
第二项与第一项相同，因[半正定距离](../saturation/dust/metric.md#结论)的 $\|e_r-e_s\|=o(\sqrt{c_r})$，而 $\|e_R-e_s\|=O(\sqrt{c_r})$，可用[三段恒等式](visible.md#允许一段中间尺度)。对光滑紧支测试 $h,k$，$k$ 的支撑避开原点，有
$$
 \boxed{\quad
         \mathbb E_{\mathbb P} L_r(h)L_s(k)
                 \longrightarrow
             \alpha^2\ell\int h(x)p_f(x)\,dx\int k(y)G(y)\,dy .
       \quad}                                                        \tag{1}
$$
只计**先 $s$ 后 $r$** 的有序二访仍有同一极限。反序的总质量趋零。尤其在任一联合占用聚点上，两处的零占时事件几乎处处相同。这里的零占时指该尺度的整份局部有限占用测度等于零。

## 三次与二次齐次式

取移动格点 $x/r\to X$，$y/s\to Y\ne0$。令
$$
 \begin{aligned}
        I&=\delta_x/\sqrt{g_s},& J&=\delta_y/\sqrt{g_s},
        & W&=\sqrt{g_s}\,w/V(w,0),\\
        B_i&=\sqrt{g_s}\,f(i/r)/(r^3g_r),&
        [v]_s(i)&=v(i/s)/(s^3\sqrt{g_s}).
 \end{aligned}
$$
在负源上用 $v$ 兼指 $[v]_s$。取有限组光滑紧支非负 $s$ 级窗，并允许在这些窗、$B,J$ 的实线性张成空间上取系数。定义
$$
    P(v)=\langle z_I^2 e^{\bar z_v}\rangle,\qquad
    Q(v)=\langle z_I^2 z_W e^{\bar z_v}\rangle .
$$
这是二次和三次齐次式。对每个非负方向 $a$，在**所有实基点**均有
$$
               P\,\partial_a Q-Q\,\partial_a P\ge0 .               \tag{2}
$$
由[实稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)，在正源中固定两枚 $I$ 后，对正源 $W$ 和负源的**相反变量**用实 Rayleigh，再把 $W$ 参数置零。两枚固定正腿只产生共同总符号，负源从相反变量换回时符号再变一次，得 (2)。允许负源的基点有任意符号。对 $v\ge0$ 另有 $0\le Q(v)\le V(W,v)P(v)$，由[同号比较](../reconnect/pin.md#钉点后的同号源)。

记 $c=c_s,\ \delta=g_s/g_r\to0,\ a=p_f(X)>0,\ b=G(Y)>0$。对 $s$ 级窗记 $a_v=(G*v)(0),\ h_v=\int v$。两个线性式延到 $B$ 取 $a_B=a,\ h_B=0$。以下凡写 $v$ 属于窗空间，均允许含 $B$ 但不含 $J$。有
$$
 \begin{aligned}
      V(I,v)&\to a_v,& V(W,v)&\to h_v,&
      V(I,J)&\to b,& V(W,J)&\to1,\\
      V(W,B)+V(J,B)&\lesssim\delta,\qquad&
      P(J)/c^2&\to b^2,\qquad&
      P(v+tJ)/c&\to a_v^2+2tb a_v .
 \end{aligned}                                                       \tag{3}
$$
最后一式按系数理解。只含 $s$ 级窗和 $J$ 的项由[磁链](../tensor/apply.md#结论)、[允许重叠的磁窗](../offdiagonal/window.md#结论)及[二荷余核为零](../plateau/selector.md)得到。$P(B)$ 直接在 $r$ 使用同一公式。$B$ 与 $J$ 的交叉项由[外点比较](../saturation/dust/point.md#平滑外点)和 $c_s/c_r\to1$ 得到，其[全部固定有限分量的适用性](../arrival/hard.md#时间读数)只用单弱腿一访。该比较允许近窗 $f$ 相对 $x$ 有固定平移，见所引证明末段。再对 $J$ 的位置平均即得 $B$ 与 $s$ 级窗的交叉项。若后者不避开原点，也可用[一访矩阵](../traceaxis/active.md#一访的矩阵)直接比较两个窗向量。确实二者与各自尺度上以 $x$ 为心的参考窗距离为 $o(\sqrt c)$，两参考窗的距离也是 $o(\sqrt c)$，故其互响应除以 $c$ 趋一。以上位置收敛在固定紧区一致。

## 一枚真实反端以前

先有
$$
                       Q(v)/c\to h_v a_v^2 .                       \tag{4}
$$
先取纯 $s$ 级非负窗 $v$。用[额外一访 (1)](../arrival/mark.md#结论)，把 $W$ 和一枚 $v$ 接成弱桥，其余两枚 $v$ 在一条普通桥上于 $x$ 作标记。三枚负腿相同，故全部配对已由 $3!$ 约去。对光滑位置平均，$\langle z_x^2 z_W\bar z_v^3\rangle/(6 b_s)$ 的极限是 $h_v\alpha\,p_v^2$。在 $v$ 不处处有正底时先加光滑大窗再极化。

说明怎样取回移动的 $x$。先以 $s$ 级位置在 $x$ 周围 $\epsilon s$ 的小盒中光滑平均，再把平移全部转移到 $W,v$。两窗的差分别受 $O(\epsilon s/R)$ 和 $O(\epsilon)$ 乘同尺度较大正窗上控。取绝对权后再归一的误差为 $O(\epsilon)$，由同号上界和 (3) 对大窗的界。故送 $\epsilon\downarrow0$ 得 (4)。同一平移也允许 $x/s$ 绕零作小幅移动。

现给 $v$ 加 $tB$，其中 $v$ 仍为非零的纯 $s$ 级正窗。由[根式交换](../reconnect/exchange.md#结论)，
$$
 \left|\sqrt{\langle z_I^2 z_W\bar z_v\bar z_B^2\rangle}
          -\sqrt{V(W,v)\langle z_I^2\bar z_B^2\rangle}\right|
          \le 2\sqrt{V(W,B)\langle z_I^2\bar z_v\bar z_B\rangle}.
$$
右侧 $O(\sqrt{\delta c})$。故 $[t^2]Q(v+tB)/c\to h_v a^2$，$Q(B)/c\to0$ 由同号上界。对 $t\ge0$，$Q(v+tB)/P(v+tB)$ 由 (2) 单调不减，其任一系数聚点所得比值在 $t=0$ 和 $t\to\infty$ 都是 $h_v$，所以恒定。这里极限分母 $(a_v+ta)^2>0$，各系数有界由同号上界。对窗极化即得 (4)。

## 有一枚真实反端时消去差窗

选固定带号 $s$ 级窗 $F$ 满足 $a_F=a,\ h_F=0$。例如取两枚不同半径的径向概率窗作适当倍数的差，先将这两窗纳入有限窗族。置 $D=B-F$。先提取 $P(v+tJ)/c,Q(v+tJ)/c$ 的共同系数聚点，记为 $P_0,Q_0$。由同号上界及 (3) 有界。$P_0$ 不随 $D$ 方向变化，$Q_0$ 在不用 $J$ 时也一样。断言
$$
                      Q_0(v+tJ+\lambda D)=Q_0(v+tJ)
                     \quad\text{在含 $t$ 至多一次的系数上}.            \tag{5}
$$
取任一纯 $s$ 级非零非负窗 $v$，$U=J+v$。由于 $P_0(D+zU)=z^2P_0(U)$，$P_0(U)>0$，(2) 使
$$
                 z\longmapsto Q_0(D+zU)/(z^2 P_0(U))
$$
在每个非零实点导数非负。分子常数项由 (4) 为零，故其一次项非正。由 (4) 去掉 $v$ 的部分后，这就是 $[\lambda^2]\partial_J Q_0(v+\lambda D)\le0$。另一方面，在 (2) 沿 $J$ 微分，取基点 $v+\lambda D$。除 $\partial_J Q_0$ 外的各项都与 $\lambda$ 无关，且 $P_0(v)>0$。因此该二次项必须非负。它等于零后，一次项也必须为零，因为不等式在全实轴成立。极化给出 (5)。

## 在更小的反端幅度上再比较一次

写
$$
          P_1(v)=P(J+c v)/c^2,\qquad Q_1(v)=Q(J+c v)/c^3 .
$$
有 $P_1(v)\to b^2+2b a_v$。为取 $Q_1$ 的系数极限，尚需
$$
     Q(J)\lesssim c^3,\qquad
                 \langle z_I^2 z_W\bar z_J^2\bar z_v\rangle
                                                      =O(c^2).     \tag{6}
$$
对第一项，在固定 $J$ 的反号源中先冻结一枚 $I$，用同号 Rayleigh，
$$
    Q(J)V(I,J)
       \le P(J)\langle z_I z_W\bar z_J^2\rangle/2
       \lesssim c^3 .
$$
末步用[固定远端 (3)](../twoplane/regular.md#结论)，得 $\langle z_I z_W\bar z_J^2\rangle\lesssim c$，同理 $\langle z_I^2\bar z_J\bar z_W\rangle\lesssim c$。第二项只证于非负基本窗。用[六腿三角式 (2)](../../large-charge/labelexchange.md#三角不等式)，
$$
 \begin{aligned}
 V(I,J)\langle z_I^2 z_W\bar z_J^2\bar z_v\rangle
    \lesssim{}& P(J)\langle z_I\bar z_J z_W\bar z_v\rangle\\
       &+\langle z_I^2\bar z_J\bar z_v\rangle
                              \langle z_J^2\bar z_I\bar z_W\rangle .
 \end{aligned}
$$
普通四点有界，后三点由 (3) 及上述固定远端界均为 $O(c)$，故得 (6)。

于是 $Q_1$ 有系数聚点，次数至多二。其二次齐次部分是 $Q_0$ 中恰好一枚 $J$ 的部分，由 (5) 不随 $D$ 变化。其常数项当然也不变。现在对 $P_1,Q_1$ 在 $v+\lambda D$ 用 (2)，方向取任一纯 $s$ 级正窗 $v_0$。极限中 $P_1$ 及 $\partial_{v_0}Q_1$ 均不随 $\lambda$ 变化，$\partial_{v_0}P_1\to 2b a_{v_0}>0$。所以 $Q_1$ 仅余的一次项也不能在 $D$ 方向变化。即
$$
     \boxed{\qquad
         \langle z_I^2 z_W\bar z_J^2(\bar z_B-\bar z_F)\rangle
                                                    =o(c^2).
             \qquad}                                               \tag{7}
$$
选 $F$ 为同一固定差窗乘 $a=p_f(X)$，在格点上使用 $p_f(x/r)$ 作乘子，(7) 在所述紧区一致，因为任意移动点列均可取到上述极限。

## 取回有序二访

在 $y/s$ 上乘 $k$ 作 $s^{-3}$ 计数平均，记作 $\operatorname{av}_y$。对 $F$ 有
$$
     \frac1{4c^2}\operatorname{av}_y
                    \langle z_I^2 z_W\bar z_J^2\bar z_F\rangle
                   \longrightarrow
                           \ell a\int k(y)G(y)\,dy .                 \tag{8}
$$
先让 $x$ 也在 $s$ 级以小光滑窗平均。把平面表分成 $W\to F$ 直达及其余接合。直达部分读的是弱桥末图上的 $\langle z_x^2\bar z_y^2\rangle_{q_*}$，按[被动恢复 (1)](../arrival/integral.md#结论)给原图二荷核乘 $h_F=0$，在本单位趋零。其余接合只有 $W\to y\to x\to F$，每处两种编号，故是四倍有序二访。对该顺序按[时间切口 (1)](../arrival/clock.md#结论)取一次切口和一枚在后的时间，位置密度为 $\alpha^2\ell G(y-x)p_F(x)$。这里 $x,y$ 表 $s$ 单位位置，两个实际时间各除 $b_s$，故 (8) 的系数是 $(b_s/g_s)^2\alpha^2/c^2\to1$。带号 $F$ 可分项使用。最后以与 (4) 相同的整表平移去掉 $x$ 平均，除 $W,F$ 外还移动 $k$，误差由 (6) 对大窗的上界控制。在缩小的 $x$ 区域和 $k$ 支撑间保留固定间隙即可。

用 (7) 将 (8) 的 $F$ 换回 $B$。直达部分可由反向表控制。事实上
$$
                    \langle z_I^2 z_B\bar z_J^2\bar z_W\rangle
                                                 \lesssim \delta c^2 .
$$
仍在 (6) 的六腿三角式交换 $W,B$，普通四点由 $V(W,B),V(J,B)=O(\delta)$ 得 $O(\delta)$。两份三点一份为 $O(c)$，另一份 $\langle z_J^2\bar z_I\bar z_B\rangle=O(c\delta)$，因为 $J$ 离 $I,B$ 有 $s$ 级间隙，可用[相近两腿的界](../twoplane/average.md#从近端换到一座可平均的盒)。反向表恰包含同一直达部分及四倍反序时间。以上分拆也可见[有序二访的接合](../../large-charge/orderhit.md#单链的次序恒等式)，这里各臂用[实际时间](../tensor/cut.md#原格点恒等式)。

注意 $V(W,B)\sim\delta$，而在 $W,B$ 的磁腿单位下，(8) 左边的有序时间系数为
$$
                \frac{V(W,B)b_s b_r}{c^2g_s^2}\to2 .
$$
故对 $x/r$ 再乘 $h$ 求平均得到 (1)。这一系数也说明只在格点表上把一枚近端换到远处时，需要把 $B$ 的质量缩到上述单位。

## 两尺度的零占时事件

在 $r$ 尺度，按[单弱端 (1)](../arrival/hard.md#时间读数)，局部时间极限是从密度 $f$ 出发的无限布朗占用乘一枚参数 $\ell$ 的零一变量。在 $s$ 尺度，相应布朗运动从原点出发，零一变量仍有参数 $\ell$。说明第二处允许 $r$ 窗收缩到一点。对任意支在固定紧区的有限组时间测试，先把 $s$ 级真实终点移到原点，平移 $W$ 和各测试。对原点出发的桥，任意固定阶紧区时间矩由[一根弱腿的时间矩 (1)](../twoplane/weak.md#结论)给出。确实将终点在 $Q_s$ 上平均并同时平移外窗，取较大的固定盒和较大的光滑外窗作正上界，其响应与原来可比。因而把终点在 $\epsilon s$ 内移动时，光滑时间测试的变化为 $O(\epsilon)$，外窗变化为 $O(\epsilon s/R)$，对每个固定阶误差一致。用 $\epsilon s$ 小窗的弱桥公式后送 $\epsilon\downarrow0$ 即可。上述矩界也保证任一联合极限中的 (1) 可由固定阶一致可积性读出。

分别取[远壳均值](../arrival/ring.md#单臂与交叉项的二阶极限)中 $k$ 个半径按四倍递增的壳，壳窗为 $D^{-2}\psi(\cdot/D)$，$\psi\ge0$ 光滑且支在 $1<|x|_2<2$，第一壳足够大。先固定壳数取联合极限。在各自的布朗部分，壳平均在二阶范数趋于 $a_*=\alpha\int\psi G>0$，只用布朗公式。零测度部分均值恒零。因此两份平均分别趋于 $a_*$ 乘各自的非零指示。按 (1) 先取格距极限再送壳数趋于无穷，乘积均值为 $\ell a_*^2$。两个零一变量的均值都是 $\ell$，故几乎处处相同。
