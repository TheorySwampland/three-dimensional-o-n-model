# 光面上两个分离横区的固定代数

**研究推导，待复核。** 在[光面测度](../action/moment.md)和[有界斜率场的漂移](drift.md#有界斜率场)的前提下，使用真磁网的楔形模群、局域性及唯一真空。以下把已知的单一楔内移同时用于两个不同横向区间。无需预设漂移的一阶项本质自伴，或固定代数有非平凡的有界能量向量。

## 结论

记 $\mathcal M=M(W)$，$W=\{u>0,v<0\}$，$H=P_u$，$p=P_v$，$U_f=e^{-iP_f}$，$T_y(d)=e^{idP_y}$。对横轴上的闭区间 $I$ 定义
$$
      p_{I^c}=\mu(I^c),\qquad
      \mathcal M_I=\mathcal M\cap\{e^{itp_{I^c}}:t\in\mathbb R\}',
      \qquad \mathcal H_I=\ker p_{I^c}.
$$
这里 $I$ 可无界。对每个 $I$ 有
$$
        \overline{\mathcal M_I\Omega}=\mathcal H_I,\qquad
        X\in\mathcal M_I\ \Longleftrightarrow\
                    X\in\mathcal M,\ X\Omega\in\mathcal H_I .
                                                                    \tag{1}
$$
若 $\sup I<\inf J$，则
$$
 \boxed{\quad
       [\mathcal M_I,\mathcal M_J]=0,\qquad
       \omega(XY)=\omega(X)\omega(Y)
                \quad(X\in\mathcal M_I,\ Y\in\mathcal M_J).
       \quad}                                                       \tag{2}
$$
其中 $\omega$ 是真空态。进一步对任意 $d\ge0$，可在这两个代数上分别取恒等和 $\operatorname{Ad}T_y(d)$，同时由一列保持真空的楔代数保幺星同态在强星拓扑逼近。只保证其像包含在 $\mathcal M$ 中。对多个互离区间也有同样结论，只须各自匀速平移时所走过的闭区间互相分离。

先验证 (1)。对 $t\ge0$，$e^{-itp_{I^c}}$ 给楔的正向包含，因 $t\mathbf1_{I^c}$ 可由非负连续有界剖面逐点逼近，在共同谱中取极限。于是若 $X\Omega\in\mathcal H_I$，该群共轭后的 $X$ 仍属 $\mathcal M$，作用于 $\Omega$ 不变。由分离性得到固定性。反向显然。对任一 $X\in\mathcal M$，把共轭后的 $X$ 在 $[0,T]$ 作平均。平均算子在 $\Omega$ 上收敛到 $\mathbf1_{\{0\}}(p_{I^c}) X\Omega$，在 $\mathcal M'\Omega$ 上也强收敛。极限属于 $\mathcal M_I$，得 (1)。同理，$\mathcal M_I$ 的元素与每个在 $I$ 为零的实剖面群交换，可先分正负部分。

两区间不交时，$\mathcal H_I,\mathcal H_J$ 的投影交换，乘积为 $\ker P_v$ 的投影。后者仅有真空，因为正谱锥把 $P_v=0$ 限在一条光射线上。离开零动量若有非零投影，旋转给不可数个正交非零投影，与可分性矛盾。零动量部分由[真格聚簇](reset.md)仅有真空。用 $X^*\Omega,Y\Omega$ 即得 (2) 的真空乘积式。

## 不必先在固定子空间中找能量核心

令 $g\ge0$ 有界且 $\sqrt g$ 的 Lipschitz 常数不超过 $L>0$。对 $a>0,\lambda>0$，[下确界变换](../action/cost.md#一个二次代价)给
$$
     (\lambda g)_a(y)
          =\inf_z\left\{\lambda g(z)+\frac{|y-z|^2}{a}\right\}
          \ge\frac{\lambda g(y)}{1+a\lambda L^2}.
$$
这是将 $\sqrt{g(y)}\le\sqrt{g(z)}+L|y-z|$ 平方后用带权 Cauchy 不等式。由该处的热算子界，对 $\eta\in\ker P_g$ 有
$$
                 \left\|e^{P_g/(aL^2)}e^{-aH}\eta\right\|
                                            \le \|\eta\| .          \tag{3}
$$
先截 $p$ 的有界谱带，使用 $e^{-\lambda P_g}\eta=\eta$ 并令 $\lambda\to\infty$，再放开谱带即可。特别
$$
 \boxed{\qquad
     \lim_{s\to\infty}\|sP_g e^{-H/s}\eta\|=0
                           \qquad(\eta\in\ker P_g).
        \qquad}                                                     \tag{4}
$$
由 (3) 在 $sP_g>K$ 的尾部有一致指数界，在 $0<sP_g\le K$ 的范数至多为 $K\|(e^{-H/s}-1)\eta\|$。当 $g$ 在整个闭区间 $I$ 上为零，(4) 对 $\mathcal H_I$ 中的紧向量族一致，因为 (3) 还给出限制到这个子空间的算子范数界。

## 在一段上作真正的横向平移

取实光滑剖面 $f$，一、二阶导数有界。对 $s>0$ 设
$$
     V_s=U_{sf}^*
          \exp\left(i\left(\frac Hs-\frac s4 P_{(f')^2}\right)\right)U_{sf} .
$$
中间算子按 $p$ 的有界带直和定义。由[有界斜率场的楔内移 (3)](drift.md#有界斜率场)，$V_s$ 共轭把 $\mathcal M$ 送入自身且保持真空。前引证明对有界 $f$ 给这一点。一般情形把 $f'$ 乘逐个趋一的光滑紧支截断，原函数保持 $f(0)$ 不变。端点两群由共同谱及有限一阶矩强收敛，中间的扰动在 $p$ 的有界带上一致有界且强收敛，所以相应酉也强收敛。由楔代数强闭性即得。

若在 $I+[0,1]d$ 的某固定宽邻域有 $f(y)=l(y)=c+2dy$，允许 $d$ 任意正负，则
$$
           \boxed{\qquad
                   V_s\eta\ \longrightarrow\ T_y(d)\eta
                              \quad(\eta\in\mathcal H_I).
                   \qquad}                                         \tag{5}
$$
先取 $p$ 在有界谱带。$U_{sf}$ 在 $\eta$ 上可换成 $U_{sl}$，在 $T_y(d)\eta$ 上也可以。后一向量的能量测度支撑在 $I+d$，由横向平移协变得到。于是只需比较
$$
     e^{iD_s}\eta\quad\text{与}\quad T_y(d)\eta,\qquad
     D_s=\frac Hs+dP_y+\frac s4 P_{4d^2-(f')^2}.
$$
确实[零向旋转](../action/convex.md#定义)给
$U_{sl}^* H U_{sl}=H+sdP_y+s^2d^2p$，且 $U_{sl}$ 与全部剖面生成元交换。在固定带上 $|P_y|\le2\sqrt{pH}$，故 $D_s$ 在 $\operatorname{Dom}H$ 自伴。

取有界非负 $g$，在 $I+[0,1]d$ 上为零，$\sqrt g$ 为 Lipschitz 函数且 $g\ge |4d^2-(f')^2|$。可在仿射段的额外宽度内将平方根从零线性增至共同上界。由 (4)，在整段 $0\le t\le1$ 上一致地有
$$
 \begin{aligned}
 &\left\|(D_s-dP_y)T_y(td)e^{-H/s}\eta\right\|\\
 &\hspace{20pt}\le
      \|s^{-1}H e^{-H/s}\eta\|
         +\tfrac14\|sP_g e^{-H/s}T_y(td)\eta\|
                   \longrightarrow0 .
 \end{aligned}
$$
第一项由谱定理，第二项用 $\{T_y(td)\eta:0\le t\le1\}$ 为 $\ker P_g$ 中的紧集。对
$e^{i(1-t)D_s}T_y(td)e^{-H/s}\eta$
在 $[0,1]$ 积分其导数，再撤去 $e^{-H/s}$，即得 (5)。放开 $p$ 带用两份酉一致有界即可。

## 同时搬动和对易

若多个横区的匀速移动范围有正间隙，可在各段的邻域指定 $f'$ 为相应的两倍速度，间隙内光滑插值。这里取任意固定有限族。对 $X\in\mathcal M_I$，(5) 同时用于 $X\Omega$ 与 $X^*\Omega$，故
$$
       V_s X V_s^*\longrightarrow T_y(d)X T_y(-d)
                       \qquad\text{强星收敛}.
$$
的确，全体算子在 $\mathcal M$ 中一致有界，只须在 $\mathcal M'\Omega$ 上检验。这一结论允许任意固定的乘积次序。特别取左区 $I$ 不动，右区 $J$ 向右移动 $d\ge0$，有
$$
           \|[X,Y]\Omega\|
                =\|[X,T_y(d)Y T_y(-d)]\Omega\| .                    \tag{6}
$$

对任意 $X,Y\in\mathcal M$，(6) 右侧在 $d\to\infty$ 时趋零。先把二者在强拓扑用楔内有界区域的局部算子 $X_n,Y_n$ 一致有界地逼近。局部算子的交换子在充分远时恒零。说明逼近误差关于 $d$ 一致。以
$\|(X-X_n)T_y(d)Y\Omega\|$
为例，可预先在 $\mathcal M'$ 取 $Z$ 使 $Z\Omega$ 逼近 $Y\Omega$。因横移保持 $\mathcal M'$，此项至多为
$$
     \|X-X_n\|\,\|(Y-Z)\Omega\|+\|Z\|\,\|(X-X_n)\Omega\| .
$$
另一顺序中右侧为 $X\Omega$ 时同理。具体先在两乘积中用原有的 $X,Y$ 控制左乘误差，右乘因子的误差只须用真空向量和共同范数界。故 (6) 给 $[X,Y]\Omega=0$，由分离性得 (2)。

这只证明各固定代数的关系。尚未证明若干横区分割整个横轴后，它们的固定代数就生成完整楔代数。
