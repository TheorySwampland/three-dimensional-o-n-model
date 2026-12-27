# 全分量宽纪录上同时退化的两层荷比

**研究推导，待复核。** 三维最近邻零场球面，任意固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md)先取原温度周期热力学极限 $\pi$，设 W。用 $G(i,j)=\pi[z_i\bar z_j]$，$g_r=G(0,re_1)$，$b_r^2=\pi[z_0^2\bar z_{re_1}^2]$，$d_r=b_r/g_r$。取 $r\ll s$ 均为 $3/2<\rho<2$ 的宽二荷纪录，沿共同子列取分离极限，内端有[向外正则半径](../blocktilt/horizon.md#结论)。本页不要求二荷可积，也不用角 Gram。

## 结论

取支于 $s$ 级壳上的非负外窗 $H$，$G(0,H)=1$，高度 $O(1/(s^3 g_s))$。令 $u_0$ 为内尺度任意固定有界紧支概率密度的格胞权，记
$$
         \lambda_j=\frac{\pi[z_H^j\bar z_{u_0}^{\,j}]}{j!},
                  \qquad \theta=d_s/d_r .
$$
则
$$
 \boxed{\qquad
        \lambda_2\sim\theta,\qquad
        a_p^{\rm out}=\ell_p a_p^{\rm in},\qquad
                     \ell_p=\lim\frac{\lambda_p}{\theta^{p-1}}
                     \quad(p\ge1).
          \qquad}                                                   \tag{1}
$$
$a_p$ 按[分离微观荷](../blocktilt/monomial.md#分离公式)的单位 $g_R^{p/2}d_R^{p-1}$，必要时取进一步子列。$\theta\to0$ 时仍在该单位有 (1)。因此若[共同宽纪录极限](../blocktilt/floor.md#结论)为零，则**全部宽纪录**上
$$
                        \boxed{\quad a_p=0\quad(p\ge3).\quad}       \tag{2}
$$
这里 $a_2=1/\sqrt2$ 不变。此消失结论没有改用真荷自身的二点方差定标。

若 $\theta$ 有正底，(1) 即[共同回归 (3)](../blocktilt/pairwise.md#结论)，下文处理 $\theta\to0$。核心是用[保留直连项的终点壳](compensate.md#记号与结论)确定[两弱腿与单根的二次余项](../blocktilt/residue.md#最高偏差与二次项)的符号相反的一侧。

## 双臂单位与可用的上界

令 $g=g_r,\ b=b_r,\ S_i=z_i/\sqrt g,\ V=\sqrt g\,z_H$，对 $f$ 作内普通窗时用 $S(f)$。把 $V$ 作同一份两根外腿，记 $m=\lambda_2$。有 $m\asymp\theta$。确实按 $G(0,a)H_a$ 独立抽两个外位置，保留相距至少固定小比例 $s$ 的点对与内窗相距固定小比例 $r$ 的点对，用[两团下界](../onset/pin.md#结论)。在这里内窗点对指两枚内腿彼此的间距，两团间距是 $s$ 级。上界只需两团宽度分别为 $O(s),O(r)$，所以内部可以重合。

写 $p_i(f)=K(i,f)$，$K=G/g$，$L(f)=\int f$。在每个固定内盒有
$$
 \begin{aligned}
    \pi[V\bar S_i]&=1+o(1),\\
    \frac{\pi[V^2\bar S(f)\bar S(l)]}{2m}&\to L(f)L(l),\\
       A_i:=\frac{\pi[V^2\bar z_i^2]}{m b}
                  &=\frac{2\alpha\theta}{m}+o(1),
                        \qquad\alpha=1/\sqrt2 .
 \end{aligned}                                                       \tag{3}
$$
第一行用普通外行，第二行由[两弱腿常数形状](../blocktilt/horizon.md#结论)及极化。具体先限制两外点间距至少 $\eta s$，此处常数形状及[整张磁平方和](../blocktilt/traceclass.md#结论)按每列外点一致。较近外点对的概率至多 $O((\eta+1/s)^3)$。其二腿点核除以 $m$ 还一致有界，因两团上界只用了宽度上限。其全部固定阶 Wick 张量除以 $m$ 后也一致有界，由[共同实位移](translate.md#结论)，只须头两阶方向值，近对的两外腿可不同。故第二行还给 $(-\mathrm i V)^2/m$ 的相对整张磁回归。第三行由外端[微观根的同窗公式](../blocktilt/pairwise.md#两端的系数)给出，误差在固定内盒上一致。若 $u_0$ 不是光滑窗，第二行用点界和一次逼近。

说明[第三色二次修正](extra.md)及[终点壳](compensate.md)在此处的输入。$V$ 的两臂末图恢复由[实际质量公式](../frame/rare.md#接口)，只需 (3) 的前两项和方差可趋零的固定大窗列，后者取越来越大的概率窗。两位置和高矩上界由[直接桥及双臂](../overlap/limb.md#结论)、[两枚格点](../overlap/pinned.md#两枚互离标签)和[直接桥单点界](../frame/direct.md#一枚格点上的统一界)。在这些上界中两外点间只须距离上限：其证明取 $R=s$，用 $A=g_s,\ \Lambda=b_s g_s$，全部涉及两外腿的初始两团上界分别为 $C\Lambda/d_r$ 和 $C\Lambda$。短偶极分母仅用一根外腿。故无论两外点是否挨近，同一证明均以 $C\Lambda/b_r$ 为上界单位。按 $\sqrt g H$ 乘回外腿，$\Lambda g/(b_r g_s^2)=\theta\asymp m$。$A_i$ 的正底和一访的除法只在混合后使用，来自 (3)。[单对磁响应](../blocktilt/rank.md#结论)及[直接桥按一次占时取样](../frame/direct.md#结论)于是也可用。所有这些表的内极限只用 (3)，没有再把当前盒缩小，亦不作直连稀疏假设。

## 二次余项为零

取任一与待测内盒以坐标面分开的非负光滑内窗 $f$，$L(f)=1$，用本页定标读[两枚弱腿](extra.md)的
$$
       \Phi_i=\frac{V^2\bar z_i^2}{m b},\qquad
       P_i(u,v)=\pi[\Phi_i\exp\{uS(f)+v\bar S(f)-uvK(f,f)\}].
$$
在内位置测度的每个聚点，
$$
       P_i(u,v)=A_i+C_i p_i(f)uv+\alpha p_i(f)^2 u^2v^2 .
$$
$C_i$ 有统一界。按[终点壳 (2)](compensate.md#记号与结论)，任意弱星极限 $C(x)\le4\alpha$ 几乎处处。

另一方面，取 $X=-\mathrm i V,\ Y=-\mathrm i\bar S_i$，用 $F=X^2/m,\ B=Y^2/(\alpha d_r)$，则 $FB=\Phi_i/\alpha$。对每个典型点列应用[二次余项 (4)、(10)](../blocktilt/residue.md#令互配消失)。可用性同[两枚对两枚](doubleweak.md#两枚对两枚)：$F$ 的相对平方和刚已验证，$FY$ 多留一枚普通槽，$XB$ 用[单弱腿与真二荷](../blocktilt/stiff.md#结论)，初始全表用[两个小量 (4)](doubleweak.md#两个小量可以同时提取)后给的方向界，未用 $\lambda_2\sim\theta$，只需两者可比。$XB$ 的单窗混合按[微观根上界](../blocktilt/pairwise.md#对两处独立平移)逐个外点再平均即可。

初始时两根参考自配为零，互配趋于 $-1$。令 $u,v$ 为纯虚数，记 $x=-\mathrm i v,\ y=-\mathrm i p_i(f)u$。则参考式为 $x^2 y^2-4xy+2$，实际式是
$$
        P_i/\alpha=x^2y^2-(C_i/\alpha)xy+A_i/\alpha .
$$
所以[初始余项及其守恒常数](../blocktilt/residue.md#一个可保留均值的常数)给
$$
                 \sigma_0=4-C_i/\alpha\le0,\qquad
                       A_i/\alpha-2+\sigma_0=0 .                   \tag{4}
$$
这些是典型点列的极限值，第一式可对任一指定的 $f$ 如上读取，第二式在增加所需测试后不改变。故 $C_i$ 的缺额 $(4\alpha-C_i)_+$ 局部一次均值趋零。和终点壳的反向上界合并即得 $C_i\to4\alpha$ 局部一次均值，因而 $\sigma_0=0$、$A_i\to2\alpha$。由 (3) 得 $m/\theta\to1$。这里仅用[精确调零的下界](../frame/zero.md#单臂与双臂)不足以给 (4) 的等式。

现在[带均值代价的二次系数](doubleweak.md#二次系数带一个均值代价)可原样用于 $FB$，得到在典型内位置上全部固定阶的强磁回归。这一段证明只要求初始 $\sigma_0=0$，没有用角 Gram 或可积纪录。特别对于预先给定的检测盒及靠近内点的球表，全部所需的初始方向可以同时使用。

## 弱远幂按二荷比的幂归一

还须将 $X^j$ 在 $\theta^{j-1}$ 的单位下回归。给内尺度实窗 $f$，令
$$
           J_j(f)=\frac{\pi[V^j\bar S(f)^j]}{j!\,\theta^{j-1}}
                      \qquad(j\ge1).
$$
各 $J_j$ 的点核在固定盒逐点一致有界。对任意 $j$ 个位置取它们的均匀概率窗，则 $J_1$ 有正底，$J_2$ 有上界，由 (3) 及两团上界。沿同一窗用 Newton 不等式，再用非负性取出指定的 $j$ 枚腿。故也能对任意内盒上有界二阶密度的变动实窗抽取多项式极限。

在每个这种有限窗表的系数极限中，$J_1=L,\ J_2=L^2$，其中 $L$ 是极限总质量。将证 $J_j=\ell_j L^j$。在[微观三次型](../blocktilt/degree.md#同一根的全平移)的实根证明中，以 $(\theta z+X)^p/\theta^{p-1}$ 代替单根。$p=3$ 给出实根式
$$
                       3L(f) z^2+3 L(f)^2 z+J_3(f).
$$
因此 $J_3=L(3L^2/4-Q)$，$Q$ 为半正定二次型，且 $Q(f,f)\le 3L(f)^2/4$ 于非负窗。取两份非负概率窗 $f_1,f_2$，可随格距变动。用[常数行的共用外扇面](cloud.md#消去二阶核中的零势方向)使 $L(T f_i)>0$ 趋零，且 $L(|(I-T)(f_1-f_2)|)\to0$，先格距后球数。正号由[向外球的精度](../blocktilt/horizon.md#向外取许多互离的球)保证。由[弱同号表 (2)](persist.md#结论)取 $p=3,\lambda=\theta^2$，在每份有限扇面上 $J_3(T f_i)\ge0$。初始方向界只须刚证的点界。于是在共同极限里 $\|Tf_i\|_Q\le\sqrt3 L(Tf_i)/2$。给两窗之差的扣除补入正负部分作方向，三角不等式得 $\|f_1-f_2\|_Q=0$，同[近根窗的消去](../blocktilt/cubic.md#脱去共同的近根窗)。故 $J_3$ 只读总质量。对 $p\ge4$ 同样平移，实根式的头三项在 $L=1$ 上都固定，全部根的平方和固定，最后系数沿该仿射面有界，只能为常数。遂得
$$
                    J_j(f)=\ell_j L(f)^j\quad\text{于每个聚点}.
$$

若 $\ell_j>0$，则所有较短阶也有正底。由[同号切片](../blocktilt/traceclass.md#同号切片)，在各自 $\lambda_k$ 单位下已得到 $k\le j$ 的逐点界和平方和，故[相对整张回归 (1)](weakpower.md)给出所需强逼近。若 $\ell_j=0$，则 $X^j/\theta^{j-1}$ 的头 $j$ 阶在全部非负磁方向上一致趋零。低于 $j$ 次时由总荷恰好为零，第 $j$ 阶用上述变动窗结论。由[共同位移 (1)](translate.md#结论)所有固定阶张量在二阶范数趋零，亦给出强逼近。

## 回到微观根

现在[两个小量的相对传递](doubleweak.md#更高的微观荷)的全部输入具备。混合 $X^pY^q$ 初始方向界用该页 (4)，其证明只需 (3) 和两团上界。两边各有两枚时的强逼近已由 (4) 的零余项得到，单有一侧的强逼近也已证，较高次数在两根各自平移后[切断一处](../blocktilt/sever.md#多项式)。故同一归纳给出 (1)。

若共同宽纪录极限为零，固定 $p\ge3$。由[无碰撞概率 (2)](interpolate.md#同一对窗的无碰撞概率)，当 $\theta\to0$ 时有 $\ell_p\le p/2^{p-1}<1$。选一列微观系数趋于给定宽纪录表上极限的半径。可各自向内略调成有向外正则半径的宽纪录，不改变这些系数，见[内侧调整](../blocktilt/pairwise.md#内核不要求向外增长时)。从调整后的列前后选取两端，使 $d_s/d_r\to0$，$r/s\to0$。两端的第 $p$ 阶极限相同，(1) 及严格收缩迫使该极限为零。非负性给 (2)。
