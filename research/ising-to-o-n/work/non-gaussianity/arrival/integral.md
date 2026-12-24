# 可积纪录上弱桥末图的平面二荷矩

**研究推导，待复核。** 使用[任意阶被动恢复](general.md)的 $w,F,W,D$ 和固定有限 $N\ge3$。现在加强二荷纪录为
$$
         \sup_{1\le s\le R}(s/R)^\rho b_s\le C_0 b_R,\qquad
                           1<\rho<3/2 .
$$
仍取 W。把指数稍微换大到 $3/2<\rho'<2$ 就可使用宽纪录的全部结果，以下只在积分时使用原来的 $\rho$。在 $\Pi_0=W^{-1}\mu_{wF}$ 下，走完桥后余下的平方半径记为 $q$。$\langle\cdot\rangle_q$ 在末图上读物理矩，每根腿都含余下半径。令
$$
       D_T(\phi)=\frac1{2m_R}\sum_x\phi(x/R)
                              \mathbf S_x^{\mathsf T}T\mathbf S_x
$$
为带窗的二荷读数，真实实色 $\mathbf S$ 含 $\sqrt2$。$T$ 为实对称无迹矩阵，$\phi$ 光滑紧支于 $D$。

## 结论

对固定两色平面中的任意有限组这样的 $T$，以及该平面内的任意受 $C F$ 控制的光滑磁窗腿，有
$$
         \int \langle M\rangle_q\,d\Pi_0
                      -\langle M\rangle_{\mathbf 1}\ \longrightarrow0
                                                                     \tag{1}
$$
对它们的任意固定乘积 $M$ 成立。允许二荷窗相互重叠。这一步不需纯二荷余核消失。

如果另有
$$
                 K_0=K-2\alpha^2G^2=0,                             \tag{2}
$$
则对**任意颜色**的这样的乘积 $M$ 及每个固定 $p<\infty$、$p\ge1$，
$$
        \boxed{\qquad
         \int \big|\langle M\rangle_q-\mathbb E M_{\rm G}\big|^p
                                      d\Pi_0\longrightarrow0 .
             \qquad}                                                 \tag{3}
$$
$M_{\rm G}$ 用独立的各色磁高斯场 $\mathbf Y$、单色协方差 $G$，把每个 $D_T$ 换成 $\alpha{: \mathbf Y^{\mathsf T}T\mathbf Y :}/2$。这里平均在末图上取完才取绝对值；不要求从某一枚格点的真实振幅恢复有号二荷。

## 一根弱腿只留一个位置权

为去掉 (1) 中的分离条件，需要[弱腿的粗分离估计](../saturation/weak/bound.md)逐标记计费的版本。取该文的平面荷规范，$n$ 枚二荷位置在 $D$，允许重合，普通平面磁窗受 $C F$ 控制，另有一根任意弱腿。写
$$
 \begin{gathered}
        d_i=\max\{1,\min(R,\min_{j\ne i}|x_i-x_j|_\infty)\},
       \qquad B_i=B(d_i),\qquad D_i=\sqrt{g(\lfloor d_i/4\rfloor)},\\
        h_i=V(w,x_i),\qquad
        H_i=\langle \zeta_{x_i}^2\bar\zeta_w\bar\zeta_F\rangle,\qquad
        J_i=1+\frac{h_i}{W\sqrt{g_R}}+\frac{H_i}{W b_R}.
 \end{gathered}
$$
$B$ 用本页的 $\rho$ 平滑。令 $P$ 表一份荷表，二荷位置尚不除 $b_R$，其余权已带入。则
$$
        \boxed{\qquad
         \frac{C(P)}{W b_R^n}
             \ \le\ C\left(1+\sum_i J_i\right)
                             \prod_i(R/d_i)^\rho .
              \qquad}                                                \tag{4}
$$
常数依赖固定标签数。全表换号可令弱腿为负。对零荷不平衡的表左端为零。以下用 $\zeta=(Y+\mathrm i Z)/\sqrt2$。

先说明普通的逐腿费用可用本页指数。用[首次倍增 (1)–(5)](../twoplane/envelope.md#分离多点)和[磁窗估计](../offdiagonal/window.md#把窗当作单腿)。为方便沿用原来的窗腿引理及其 $3/2<\rho'<3$ 假设，可以把**局部**平滑量和辅助距离都按 $\rho'$ 取。它给的每一枚 $B_{\rho'}(d_i)$ 均不超过本页的 $B_i$，因此仍可用 $C(R/d_i)^\rho b_R$。另由[普通轴值的同指数控制](../discovery/tilt/leg.md#普通点的高阶预测和差分)，
$D_i/\sqrt{g_R}\lesssim (R/d_i)^{\rho/2}$。本页实际只需 $D_i/\sqrt{g_R}\lesssim (R/d_i)^\rho$，故也可用 $\rho'<2\rho$ 的宽纪录普通增长。

在每个距离充分大的正二荷中心取辅助点 $y_i=x_i+r_i e_1$，记 $A_i=g(r_i)$、$U_i=B_{\rho'}(r_i)$，有
$$
                D_i\lesssim\sqrt{A_i},\qquad
               U_i D_i/\sqrt{A_i}\lesssim B_i .
$$
有界短中心拆成普通点腿，费用为常数，此时 $B_i$ 有固定正下界。按[弱端交换](../saturation/weak/bound.md#分离位置估计)取 $Q=\sum_i(x_i-y_i)$，和只在选了辅助点的正中心上。其质量至少 $c\prod_i A_i$。冻结各共同正腿一枚，从 $-w$ 开始交换。各输出除以 $C(Q)$，以下省略固定阶常数。

* 换到原表的正普通磁窗或短中心的正普通腿。第一表至多付 $\prod_i B_i$，第二表由普通配对给 $W+\sum_i h_i/D_i$。若目标为短中心，$h_i$ 直接付该根真实腿。没有正二荷时这就是全部费用。
* 换到辅助点 $y_j$。第一表付 $U_j\sqrt{A_j}\prod_{i\ne j}B_i$。第二表在 $j$ 处只剩一枚正腿。它若接 $w$，付 $h_j/A_j$；否则必须跨中心配对，只付 $D_j$，于是第二表至多
  $$
                  h_j/A_j+(D_j/A_j)\sum_{i\ne j}h_i/\sqrt{A_i}.
  $$
  相乘即可。这一步若只把孤腿 $D_j$ 换成 $\sqrt{A_j}$，会丢失一次选距增益。
* 换到正中心 $x_j$。第一表至多付 $D_j\prod_{i\ne j} B_i$。第二表余一枚双荷 $2x_j$，逐次抽去其它普通正腿，最后留一份三点，按[轴点链 (8)](../../large-charge/tensorhardy.md#一个双荷与两个普通端)，第二表至多
  $$
          \frac{C}{\sqrt{A_j}}\sum_i
                    \frac{U_j h_i+H_{w y_i}(x_j)}{\sqrt{A_i}},
          \qquad
            H_{w y}(x)=\langle\zeta_x^2\bar\zeta_w\bar\zeta_y\rangle.
  $$
  其中 $U_j h_i$ 在 $w$ 已先与 $x_i$ 配掉时使用。若留下 $H_{w y_i}$，对 $x_j$ 用[三角式 (3)](../traceaxis/active.md#换端时的两项)，中间腿取大窗 $F$：
  $$
           H_{w y_i}(x_j)\lesssim
                h_j U_j+
                  \frac{V(x_j,y_i)}{\sqrt{g_R}} H_j .
  $$
  这里 $V(x_j,F)\gtrsim\sqrt{g_R}$，而 $H_{y_i F}(x_j)\lesssim\sqrt{g_R} U_j$，由[带窗三点 (3)](../offdiagonal/window.md#把窗当作单腿)，因 $|x_j-y_i|\ge r_j$。最后 $V(x_j,y_i)\lesssim\sqrt{A_j A_i}$，包括 $i=j$。故乘回第一表后，除了已有的 $B_j\sum_i h_i/\sqrt{A_i}$ 型费用，只多一项
  $$
                       C\,D_j H_j\prod_{i\ne j}B_i/\sqrt{g_R}.
  $$
  用前述普通轴值的幂界即够。

同号标签交换及普通窗作为线性腿均用[有限图标签交换](../../large-charge/labelexchange.md#多标签交换)。$D_i\gtrsim\sqrt{g_R}$，所以逐项恢复单位就是 (4)。

## 在一枚固定位置下求和

由[弱腿一访](../saturation/weak/bound.md#分离位置估计)，$R^{-3}\sum_{x/R\in D}J(x)\lesssim1$。在 (4) 的每一项先固定带 $J$ 的位置，其余位置的乘积幂仍有略高于一次的统一可积性。确实取 $1<p_0<3/(2\rho)$，把每个最近邻权的 $p_0$ 次幂用一加所有可能出边的相应权之和上控并展开。每个顶点至多一条出边。无环部分从叶消去，环上每个点至多邻接两份同样的幂，可按 Cauchy 先积一点，再处理剩余链。带固定点的连通块可将所有点平移到相对位置，以任一顶点为原点求和，放大到固定倍数盒即可。等价地在足够大三维离散环面上对每根距离核作截断，连通块固定一枚点所得的积分正好是其全部积分除以环面体积。所有常数与固定位置无关。故有任意一对二荷位置相距小于 $\epsilon R$ 的部分，其一次积分的上极限随 $\epsilon\downarrow0$ 消失。

将整条弱桥染为 $X$，表 $M$ 在 $Y,Z$ 平面。此时 (1) 第一项是原图 $\langle X_w X_F M\rangle/W$。取绝对值上界时可将 $X$ 两根改为 $Y$，用平面平方差上控每枚二荷，因非零圈都为偶数圈，见[同一平面的实配对](../offdiagonal/transverse.md#混色分离估计)。同点标记也成立，直接在格点把各枚无迹矩阵的两根腿标号后展开，长一的圈仍为零。于是 (4) 给去碰撞。原图无弱腿的读数同样可积分。恢复分离位置以后用[弱端被动式 (1)](passive.md#结论)或[一般颜色版本](general.md#结论)即得 (1)。特别所有固定阶磁矩及单个平面平方差的固定高矩在 $\Pi_0$ 乘末图自旋的联合测度下一致有界，任意无迹张量的固定高矩再用有限平面分解及 Hölder。

## 余核为零时

对每个平面平方差用有限个同平面的平滑磁窗构成 Wick 平方近似 $Q_j$，先平滑再用有限和逼近，所有窗可支在 $D$ 内。由 $G^2$ 局部可积及[磁链与余项分解](../frequency/residual.md#等式)，在 (2) 下有
$$
         \lim_{j\to\infty}\limsup_R
             \int\langle|D_T(\phi)-Q_j|^2\rangle_q\,d\Pi_0=0 .
$$
事实上对固定 $j$，(1) 把平方展开的每个读数都换成原图读数。它们的极限就是相应连续矩。另有 $\Pi_0$ 乘末图自旋下 $Q_j$ 任意固定阶的先格距后近似上界，因固定 $j$ 时格距极限为磁高斯矩，二次高斯式的各固定阶范数由二阶范数控制。可以直接用 Wick 配对，中心化后每个闭缩并长度至少二，故由相应二阶矩付费。于是上述平方逼近由插值也在任意固定阶成立。

对任意无迹张量将其分解成有限个平面平方差。对 (3) 里的乘积先逐一作上述替换，用 Hölder 及条件 Jensen 支付误差。固定 $j$ 后所有剩余读数为定标普通磁窗的有限多项式，按[弱端末图 (1)–(2)](../unmarked/extra/weak.md#结论)有平均绝对误差趋零，高矩插值给全部固定次。送 $j$ 趋于无穷即得 (3)。
