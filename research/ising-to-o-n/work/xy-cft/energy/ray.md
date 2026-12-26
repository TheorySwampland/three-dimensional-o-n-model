# 四次零向导数得到两磁腿应力核

**条件推导，待复核。** 取[光锥模群](profile.md)的共形磁网和时间片，磁二点为 $\delta_{ab}|x-y|^{-q}$，$q=2\Delta\in(1,2)$。以下直接处理模群给出的角测度，不要求事先有应力张量。用到的次数与[光变换](https://arxiv.org/abs/1805.00098)在整数维数的退化有关，这里从能量谱计算全部系数。

## 夹在两腿之间

设 $x,y,z$ 为三维欧氏点，$x_0<z_0<y_0$，$\theta$ 表关于第零坐标的反射。以 $n\in S^1$ 作角变量，令 $e_n=(1,i n)$，复向量仍用双线性欧氏点积，故 $e_n^2=0$。取[角能量的反演](profile.md#物理能量与方向) $P_f=\mathcal I\mathcal E(f)\mathcal I$，定义
$$
      \int f(n)\,F_n(z;x,y)\frac{d\theta_n}{2\pi}
        =\left\langle [\Phi^a(\theta(x-z))],\,
                                  P_f[\Phi^b(y-z)]\right\rangle .
$$
两枚方括号内为严格正时间的磁点向量。普通模平移的生成元与整体磁色变换对易，因其各自保持真空及每个切口代数。可先取 $a=b$，异色配对为零。

令 $u=x-z,\ v=y-z,\ A=u^2,\ D=v^2$，
$$
           C=A(e_n\cdot v)-D(e_n\cdot u) .
$$
则角密度连续，且
$$
             F_n(z;x,y)=\delta_{ab}\,
                   q\,|x-y|^{1-q}\frac{(AD)^{3/2}}{C^2} .          \tag{1}
$$
因为 $\Re C>0$，这里没有处方问题。以 $e_n\cdot\partial_z$ 表同时移动切口尖端的复零向导数。结论为
$$
 \boxed{\qquad
        -\frac1{48\pi}(e_n\cdot\partial_z)^4 F_n(z;x,y)
                       = e_n^i e_n^j\,\mathcal T_{ij}^{ab}(z;x,y),
             \qquad}                                               \tag{2}
$$
其中
$$
 \mathcal T^{ab}=-\delta_{ab}\,\frac{3\Delta}{8\pi}\,
                  \frac{|x-y|^{3-q}}{(AD)^{3/2}}
                  \left(\ell\ell^t-\frac I3\right),\qquad
         \ell=\frac{\sqrt{AD}}{|x-y|}
                           \left(\frac vD-\frac uA\right) .          \tag{3}
$$
$\ell^2=1$。这是标准归一的两磁腿应力核。它已确定一个对称无迹矩阵，因 $e_n^i e_n^j T_{ij}$ 的零阶、一次及二次圆谐波合起来确定这样的 $T$。五个等距角度即足够。在 (2) 左端可先按有界角窗读取有穷测度，再在这一对向量间取角密度。

## 从动量到逆坐标

先在 (1) 左边将 $P_f$ 换成 $\mathcal E(f)$，以 $w=y-x$ 记参数。由[一磁腿的方向读数 (1)](collider.md#一磁腿上的精确方向读数)，同色角密度为
$$
       c_\Delta\int_{E>|p|}
         e^{-w_0 E-i\mathbf w\cdot p}
                      \frac{(E^2-|p|^2)^\Delta}{(E-p\cdot n)^2}
                                          \,dE\,d^2p .              \tag{4}
$$

用 $\int_0^\infty s e^{-s(E-p\cdot n)}\,ds$ 代分母的倒数。绝对积分有限，去掉空间振荡后由转动这一积分与方向无关，方向平均恰多一份能量一阶矩。在固定 $s$ 下，光锥上的 Lorentz 不变密度 $(E^2-|p|^2)^\Delta\,dE\,d^2p$ 的 Laplace 变换按缩放及不变性是
$$
              c'\big((w+s e_n)^2\big)^{-\Delta-3/2}.
$$
可先在严格未来的实衰减参数计算，再在实部仍为严格未来的管域延拓到这里的值。因 $e_n^2=0$，分母的平方只含一次 $s$。积分得到常数倍的
$$
                       \frac{|w|^{1-q}}{(e_n\cdot w)^2} .
$$
常数为 $q$，因为在 $\mathbf w=0$ 时代入全部方向得到 $-\partial_{w_0}|w|^{-q}$。此处 $\Delta>1/2$ 保证 $s$ 的积分可收敛。

将 $u,v$ 各自反演为 $u/A,v/D$，再乘 $(AD)^{-\Delta}$。反演与 $\theta$ 对易，故这就换回了 $P_f$。两点距离变成 $|x-y|/\sqrt{AD}$，与 $e_n$ 的差配对是 $C/(AD)$，代入即得 (1)。正时间和严格点距使所有这些表达均可在一个小邻域解析求导。

## 四次导数

令 $z$ 改为 $z+s e_n$，则 $A$ 变成 $A+\alpha s$，$D$ 变成 $D+\beta s$，其中 $\alpha=-2 e_n\cdot u,\ \beta=-2 e_n\cdot v$。$C$ 不变。
由四次二项展开，
$$
    \left.\frac{d^4}{ds^4}
                  ((A+\alpha s)(D+\beta s))^{3/2}\right|_{s=0}
        =\frac9{16}\frac{(\alpha D-\beta A)^4}{(AD)^{5/2}}
        =9\frac{C^4}{(AD)^{5/2}} .
$$
从而 (1) 左边的四次导数给
$9q|x-y|^{1-q}C^2/(AD)^{5/2}$，恰是 (2)–(3)。单位球上的模信息在这一步消去一个逆方向二次分母。

## 完整的两点 Ward 读数

(3) 直接延到所有三点互异的欧氏位置。对 $z$ 用半径相同或分别趋零的小球避开 $x,y$，取球对称有限部。对任意光滑紧支速度 $V$，有
$$
 \begin{aligned}
   \operatorname{FP}\int e(V)(z):\mathcal T^{ab}(z;x,y)\,d^3z
      &=
       \delta_{ab}\left[
        V(x)\cdot\partial_x+ V(y)\cdot\partial_y
           +\frac\Delta3\big(\operatorname{div} V(x)+
                                  \operatorname{div} V(y)\big)\right]
                                         |x-y|^{-q},                 \tag{5}\\
   e(V)&=(DV+DV^t)/2 .
 \end{aligned}
$$
给出直接核算。略去内部指标与常数，写 $B=v/D-u/A$，则 (3) 的张量因子正比于
$(AD)^{-1/2}(B_i B_j-\delta_{ij} B^2/3)$。$\partial_i B_j$ 对称，
$$
   \nabla_z\log(AD)^{-1/2}=v/D+u/A,\qquad
   \operatorname{div}_z B=1/A-1/D,\qquad
   B^2=|x-y|^2/(AD).
$$
代入给散度为零。在 $z=x+\rho n$ 处暂以 $n\in S^2$ 为球法向，记 $d=|x-y|,\,a=(y-x)/d$，则
$$
       \mathcal T n
         =-\frac{3\Delta}{8\pi} d^{-q}\rho^{-3}
            \left(\frac23 n+
              \frac{\rho}d\big(a+(a\cdot n)n\big)
                              + O((\rho/d)^2)\right).
$$
与 $V(x+\rho n)$ 配对取向孔内的通量，余下
$d^{-q}(q\,a\cdot V(x)/d+\Delta\operatorname{div}V(x)/3)$。对 $y$ 同理。这就是 (5)。

此式可与任意相互重叠的光滑磁窗相乘后积分。确实，当 $d\ge 4\epsilon$ 时，取孔径 $\epsilon$，两孔通量之和有上界 $C_V(d^{-q}+d^{-q-1})$，局部可积。当 $d<4\epsilon$ 时，直接在两孔外用 (3) 绝对值积分，得 $C_V d^{3-q}\epsilon^{-3}$，再对相对位置积分是 $O_V(\epsilon^{3-q})$。于是小孔极限与磁窗积分可以交换，右边按分部积分就是[两腿形式的 Ward 等式](../stress/diagonal.md#非零性与-ward)。

## 局域性仍须另证

本页的 (2) 是模算子夹在两枚磁腿之间的恒等式。$P_f\Omega=0$，所以对它作整体平移导数也不能直接产生局部应力应有的非零真空向量。由 (3) 取得的延拓只确定两磁腿核。要作为真正的局域场，还须把它跨过磁腿换序，并给出相容的正反射范数。特别，未证明四磁腿量 $B>0$。若已有 $B>0$，则 (3) 与[面对角模板](../stress/diagonal.md)给出的 Ward 归一三点核相同。
