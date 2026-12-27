# 一张空带的复平移只需两侧普通共轭范数

**研究引理，待复核。** 在一份连续平移不变的普通概率中，两份局部读数 $F,G$ 支在两半空间。把靠近各自的壁作基准面，壁间留正距 $t$，另允许横向相对平移 $x$。以 $B_{t,x}(F,G)$ 记产品均值，按双线性读。假定正侧允许对同一组变量作任意有界 Borel 函数，位置平移时保持该函数本身。假设对平方可积函数已经有
$$
       |B_{z,w}(F,G)|\le\|F\|_2\|G\|_2
              \qquad(\Re z>\gamma|\Im w|),
\tag{1}
$$
表示实平移读数的全纯延拓，$\gamma>0$。反射正定、正时间收缩及 $|\mathbf P|\le\gamma H$ 即给 (1)。这里的 $\|\cdot\|_p$ 始终为**普通概率**范数。

## 结论

对任意 $1<p<\infty$、$1/p+1/q=1$，在 $z=t>0,w=x$ 周围，
$$
     \boxed{\qquad
          |B_{z,w}(F,G)|\le\|F\|_p\|G\|_q
          \quad\text{若}\quad
          |z-t|+\gamma|w-x|<c\,t\min(1/p,1/q).
           \qquad}
\tag{2}
$$
$c$ 是绝对正数。此处包括只知 $F\in L^p,G\in L^q$ 时的局部全纯延拓。与[原整层复时间插值](../../../ising-to-o-n/work/xy-cft/locality/placement.md#同时移动时间和空间)相比，本页不要求条件分布给 Markov 转移，只插值两侧读数的配对。不能在尚未取连续极限时直接将任意正实时间当作格点距离。

## 时间和横移共用一条带

先取单位范数简单函数并使 $p\ge2$，置 $\theta=2/p$。在 $0\le\Re\zeta\le1$ 取
$$
 F_\zeta=\operatorname{ph}(F)|F|^{p\zeta/2},\qquad
 G_\zeta=\operatorname{ph}(G)|G|^{q(1-\zeta/2)}.
$$
零值处恒设为零，$\operatorname{ph}(a)=a/|a|$。原函数在 $\zeta=\theta$ 得到。取 $\alpha=\pi/6$，设
$$
 \begin{aligned}
    z(\zeta)&=a_+e^{i\alpha\zeta}+a_-e^{-i\alpha\zeta},\\
    w(\zeta)&=x_0+d(e^{i\alpha\zeta}-e^{-i\alpha\zeta}),
 \end{aligned}
$$
$a_\pm$ 为严格正数，$d,x_0$ 是实横向量。若 $\gamma |d|\tan\alpha<\min(a_+,a_-)$，则全带满足 (1)，因为
$$
   |\Im w(\zeta)|\le |d|\sin\alpha
        (e^{-\alpha\Im\zeta}+e^{\alpha\Im\zeta}) ,
   \qquad
    \Re z(\zeta)\ge\cos\alpha
        (a_+e^{-\alpha\Im\zeta}+a_-e^{\alpha\Im\zeta}).
$$
$B_{z(\zeta),w(\zeta)}(F_\zeta,G_\zeta)$ 在整带有界，简单函数的二范数在带中有限且一致。在左边界 $z>0,w$ 都为实数，普通 Hölder 用 $\infty,1$ 给界一。右边界用 (1) 及 $2,2$ 亦得一。三线定理即给中间的界一。

任给 (2) 中的 $z,w$，令 $x_0=\Re w$，
$$
  a_\pm=\frac12\left(\frac{\Re z}{\cos(\alpha\theta)}
                  \pm\frac{\Im z}{\sin(\alpha\theta)}\right),
              \qquad d=\frac{\Im w}{2\sin(\alpha\theta)} .
$$
取 $c$ 充分小保证上面的严格不等式并使 $a_\pm\ge t/4$，此时 $z(\theta)=z,\ w(\theta)=w$。若 $p<2$ 则交换两份指数的选法。最后按各自的普通范数逼近，双线性界使全纯函数在小闭盘一致收敛，实平移处由普通 Hölder 识别，得 (2)。

## 在 GG 上的两侧普通概率

取[固定小半径的局部修正角](../diagonal/coat.md#定义)及其[普通概率聚点](../diagonal/smear.md#结论)，只取正负单位荷。物理修正半径 $\delta>0$ 固定，记 $U_b(g)$ 为含同一逐点常数 $e^{b[b]}$ 的修正角对光滑窗 $g$ 的积分。选择各层普通质量或从普通质量取得的单侧。可对每份物理模型固定任一聚点，不需先证概率律唯一。各处只用如下三项。

1. 计入 $\delta$ 的支撑膨胀后，沿坐标半空间有 (1)。对有限组修正角的有界连续函数在[原格的角表示和谱锥](../lattice/stiffness.md#角表示和谱锥的接入)上取复平移。所需整数边量的加入见[两份边缘和空间反射](../diagonal/parallel.md#两份边缘和空间反射)。取各方向动量的主区间，正空带给固定小复域和 (1) 的二阶上界，所有实际格平移取最近格点。格距送零时，测试的小实平移在普通二阶范数连续，先对线性测试用[局部二矩](../diagonal/smear.md#从矩到概率)，再对有界连续函数用概率收敛。于是沿正规族得到连续位置配对及 (1)。有界 Borel 函数按普通二阶范数逼近。对 $L^2$ 读数同样可用。有界性插值只在这一步之后使用。
2. 当各窗支撑两两相距超过 $2\delta$，$E\prod U_{b_i}(g_i)$ 就是这些窗对真实纯点核 $S_{\mathbf b}$ 的积分，见[分离配对 (4)](../diagonal/coat.md#矩恒等式)。修正球留有正物理余量。
3. 对每个固定偶数 $k$，设 $V$ 是[完全扣去 Maxwell 项的单位角](../lattice/phase.md#结论)。有
   $$
       \|U_b(g)\|_k
                   \le C_\delta\|V(|g|)\|_k .
   \tag{3}
   $$
   将绝对 $k$ 次矩展开为半数正腿和半数负腿。普通矩密度和 $V$ 的同号核只相差[修正梯度的乘子 (2)](../diagonal/coat.md#矩恒等式)。由平方非负，这一乘子至多 $\exp(C_\delta k)$。各项核非负，故换成 $|g|$ 取界即可。

后两项在固定实质量紧段可照用。修正角的有限层等式是代数恒等式，碰撞界按[角场的固定物理极限](../lattice/phase.md#极限和碰撞)及有界的修正乘子传递，或对负增量用[纯点质量序](../current/unique.md#真实磁通倾斜的质量序)上控到正增量。第 1 项只在原格要求相应的反射正性及正谱。后文若用一般方向，先由[真点全旋转](rotation.md#结论)将纯点和各窗一次转回坐标时间，再作修正，不需普通角概率在所有方向的反射正性。
