# 在四分量交替转动三根余轴，严格降低锥壳的四次费用

**研究推导，待复核。** 取[四分量宽纪录避锥](../frame/lamp.md#结论)的三维零场最近邻球面、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录、向外幂和有效尺度旧桥后合格初表 $q$。一起保留[全色分离 Wick 词](../fock/palette.md#结论)、[弱首行](total.md#物理矩)、[实际圈的幂和](../fock/stock.md#结论)、[等高](../fock/height.md#同时控制每枚圈)、[跨区二访](../fock/bicolor.md#要一同记录的二访)的固定检验。先固定壳数和几何，在格距极限的任一联合聚点使用以下估计。

## 结论

沿用[小剂量壳](../frame/ring.md)的 $U=\alpha G$，$\alpha=1/\sqrt2$，合格壳数 $n$，$v=\sum_{j=1}^n w_j$，$K=\sqrt v\,U\sqrt v$。每层用同一固定非负光滑壳函数，各层可各自转动。沿用[弱桥的负轴](../frame/lamp.md)的弱端 $V_q(W,f)=1$、非负终点权 $\chi$、定标终点 $B$ 和时间测度 $L$。记 $\ell=L(v(\cdot-B))$，$\mathbb E_\chi$ 表在联合聚点乘 $\chi(B)$ 的积分。令
$$
         H(x)=\int(\chi f)(z-x)h(z)\,dz ,\qquad
         R_H(-t)=H(0)-\mathbb E_0[H(Z_\tau)\,;\ \tau<\partial]
$$
为从零出发、势核 $U$、以 $tv$ 响铃的参考读数。这里 $h$ 是弱响应极限，$\partial$ 为参考过程寿命。存在与 $n$ 及各壳方向无关的 $c,t_0>0$，对 $0<t<t_0$，
$$
    \boxed{\quad
           \mathbb E_\chi e^{-t\ell}
                  \le R_H(-t)\det(I-(tK)^4)^{-1/2}\,e^{-c n t^4} .
        \quad}                                                      \tag{1}
$$
相对未转动时的上界，节省的是与真空对数费用同阶的正量。没有消去全部真空费用，也未将小剂量的区间扩大到任意正剂量。

## 两个方向和一枚有序圈

矩阵在首轴上都取 $-1$。在其余三轴上取
$$
           S_0=\begin{pmatrix}1&0&0\\0&0&\mathrm i\\0&\mathrm i&0\end{pmatrix},
        \qquad S_1=R_\theta S_0 R_\theta^\top,
        \qquad T_j=(-1)\oplus S_j\quad (j=0,1),
$$
其中 $R_\theta$ 仅转动该三维块中的前两轴。两枚 $T$ 都是复对称无迹阵，谱为四次单位根。相似变换所用的对角阵为 $\operatorname{diag}(1,1,\mathrm i)$，它使两份 $S$ 同时变成实矩阵，未转动的后两轴变成直角旋转。以下迹均为实数。写 $\delta=1-\cos\theta$，有
$$
     \operatorname{tr}(T_0T_1)=\delta^2,\qquad
     \operatorname{tr}(T_0^2 T_1)
           =\operatorname{tr}(T_1^2 T_0)=-2\sin^2\theta .           \tag{2}
$$
确实两次的结果是 $1+\cos^2\theta-2\cos\theta$，三次可用 $S_0^2=2E_{11}-I_3$。同色的二、三次迹都为零。

一枚真空圈按行走顺序用两种矩阵，取非负的分段剂量 $\Delta_l$，总量 $X=\sum_l\Delta_l$，其中两种各为 $x,y$。写
$$
     B_\theta=\frac14\operatorname{tr}\prod_l e^{\Delta_l T_{\epsilon_l}},
              \quad \epsilon_l\in\{0,1\},\qquad
           B_0=(\cosh X+\cos X)/2 .
$$
存在绝对的 $\theta_0,c_0>0$，使任意分段数、任意顺序及 $|\theta|\le\theta_0$ 时
$$
                         B_\theta\ge B_0^{-c_0}.                    \tag{3}
$$

先取 $X$ 小。在二、三次项中顺序不影响迹，由 (2) 两项合为
$$
            \tfrac14 xy(\delta^2-X\sin^2\theta)
                  \ge -\tfrac14 xy X^2\ge-X^4/16 .
$$
因为 $\delta^2-X\sin^2\theta=(1+X)\delta^2-2X\delta$。四次起各阶按模至多 $X^j/j!$，由矩阵的算子范数为一。于是 $B_\theta\ge1-C X^4$，而 $B_0\ge1+X^4/24$，充分小的区间已有 (3)。

若 $X\ge4$，在上述实坐标里分段解 $u'=S_{\epsilon}u$，写 $u=(a,b)\in\mathbb R\oplus\mathbb R^2$，可把区段顺序反过来以得到指定乘积。与 $\operatorname{diag}(1,J)$ 的算子范数差至多 $2|\theta|$，$J$ 为直角旋转。故在 $|b|\le a/2$ 内，$a'\ge(1-3|\theta|)a$，$|b|$ 的上右导数至多 $3|\theta|a$。取 $3\theta_0<1/8$，该锥保持不变，首坐标至少增长 $e^{7X/8}$ 倍。乘积投影回截面 $a=1$ 是闭圆盘的连续自映射，由不动点得到一根实特征值至少 $e^{7X/8}$。每份 $e^{\Delta S_\epsilon}$ 的奇异值为 $e^\Delta,1,1$，故总乘积的二次外幂范数至多 $e^X$，另两根的模分别至多 $e^{X/8}$。因此余下三轴的迹至少 $e^{7X/8}-2e^{X/8}>4$。中间的紧区间内，逐段替换到 $S_0$ 的总误差至多 $2|\theta| X e^X$，再缩小 $\theta_0$ 即得 $B_\theta\ge1/2$。这一区间 $B_0$ 有严格大于一的下界，故可统一 $c_0$。

## 固定两块势后的极限

先把势分成两份 $v_0+v_1=v$，支撑有正空间间距。下节将先删去一条窄隙再恢复，此节的 $v$ 也允许是删去窄隙后的和。位移到 $B$ 后分别给两份势用 $T_0,T_1$，写 $\varepsilon(x)$ 表相对坐标上的编号。取小的固定 $t>0$，沿联合子列有正的随机乘子 $C_\theta(t)$，满足
$$
   \begin{aligned}
          C_\theta(t)&\ge C_0(t)^{-c_0},\qquad
          C_0(t)=\prod_\gamma B_0(t L_\gamma(v(\cdot-B))),\\
     \mathbb E_\chi[e^{-t\ell} C_\theta(t)]
              &= R_H(-t)\exp\mathcal D_\theta(t),\\
     \mathcal D_\theta(t)&=\frac12\sum_{j\ge2}\frac{t^j}{j}
       \int\operatorname{tr}\Big(\prod_{a=1}^j T_{\varepsilon(x_a)}\Big)
                 \prod_{a=1}^j K(x_a,x_{a+1})\,d\mathbf x,
                         \qquad x_{j+1}=x_1 .
   \end{aligned}                                                    \tag{4}
$$
$K(x,y)=\sqrt{v(x)}U(x-y)\sqrt{v(y)}$。尽管矩阵在不同区不交换，(4) 的开链总是同一个 $R_H$，因为每一次在第一轴上都取 $-1$。说明余下的逐圈传递和绝对收敛。

在格上保留实际终点、弱桥及全部无色圈。对每枚圈，按每次经过的实际时间乘 $t v(\cdot-B)$ 作 $\Delta$，得到上节有序迹。按[有序切口](../blocktilt/ordered.md#不同位置的矩阵次序)，乘积给出每个固定系数，余下磁路恰乘 $e^{-t\ell}$。同一停留的多枚标记按连续时间排列，给对应阶乘。也可在固定阶直接依据迹的展开定义这个路径读数，在所有标记高度互异处只用[无迹矩阵切口](../tensor/cut.md#原格点恒等式)。

记一圈对两份位移势的占时为 $x_\gamma,y_\gamma$，总量 $l_\gamma=x_\gamma+y_\gamma$。单圈无一次项，二次为 $\delta^2 t^2 x_\gamma y_\gamma/4$，其余第 $j$ 项按模至多 $(t l_\gamma)^j/j!$。固定两区正间距时可按[跨区二访](../fock/bicolor.md#要一同记录的二访)保留
$$
                D=\lim_s\sum_\gamma x_{\gamma,s}y_{\gamma,s}
                                 -\sum_\gamma x_\gamma y_\gamma\ge0 .
$$
这里及以下取联合聚点读极限。因两区都随终点平移，可先将终点支撑分成有限块，使每块内两份势分别落在有正间距的两座固定紧集内，取有限批跨区测度。势可先取连续，所需分片边界用体积零界面。对位置与终点的有界连续乘子可用乘积逼近，二访的正强度由[共轭两区式 (3)](../fock/bicolor.md#混合的逐阶公式)涵盖，包含终点的均值测度绝对连续，故允许这些边界。终点权支撑外可将测试设为零。

另对所有按大小编号的圈同时保留 $B_{\theta,\gamma}$ 作为 $t$ 的整函数。固定编号用紧集上界 $e^{|t|l_\gamma}$，总占时紧性用[实际圈的幂和](../fock/stock.md#结论)。无穷尾在取各固定系数时，三次起由 $\sum_\gamma l_\gamma^\beta$ 控制，取允许的 $\beta<3$。具体地，对小圈的形式对数第 $j\ge3$ 项用 $C_j l_\gamma^j$，故和的尾在各固定阶矩中消失。于是
$$
       C_\theta(t)=e^{\delta^2 t^2 D/4}\prod_\gamma B_{\theta,\gamma}(t)
$$
在每个样本的复紧集上收敛，保留了全部系数。由 (3) 及 $D\ge0$ 得第一行不等式。

固定阶的等高部分可去掉。事实上单圈二次只用跨区二访核，三次以上和主路用[非负标记表](../fock/height.md#非负标记表)。与其它编号相乘时先去掉编号互异限制，照[混合的逐阶公式](../fock/bicolor.md#混合的逐阶公式)用各边缘的最大条带质量和总量高矩。故任一固定系数均可在高度互离处计算。用[全部张量的弱首行](total.md#物理矩)及[全色分离 Wick 词](../fock/palette.md#结论)，逐次从真实终点读回主路，闭圈则按[真空行列式的循环计数](../frame/determinant.md#任意对称无迹方向的分离级数)展开，即给 (4) 的系数。真空平移不改变值，因真空词在极限中只读位移。两处及以上的循环均保留对应次序的矩阵迹。

为从系数到实值，单圈的绝对级数在 $t>0$ 时至多
$$
   1+t^2 x_\gamma y_\gamma+\sum_{j\ge3}\frac{(t l_\gamma)^j}{j!}
       \ \le\
      B_4(t x_\gamma,t y_\gamma)
                      \frac{1+3 B_3(4t l_\gamma)}{4},               \tag{5}
$$
其中 $B_4(a,b)$ 是[两区的共轭因子](../fock/bicolor.md#混合的逐阶公式)，含正项 $1+ab$，$B_3(x)=\sum_{j\ge0} x^{3j}/(3j)!$。确实右侧第二因子在 $t l_\gamma\le1$ 时用三次项，在 $t l_\gamma\ge1$ 时用 $B_3(4u)\ge(e^{4u}-2)/3$ 即可。余下的 $D$ 因子用 $e^{t^2D}$ 支付。按 Cauchy 对两份乘积分开取二阶矩，弱路的绝对因子 $e^{t\ell}$ 给任一份即可。两份正级数的平方均逐项不超过参数加倍后的级数。对 $B_4$，两对各自同余的次数相加仍同余，放开拆分限制给两个二项式和。对第二因子，正次数是三的倍数，拆成两份后权 $3/4$ 至多取两次，仍由一份 $3/4$ 上控，亦用二项式和。

第一份于是用[共轭二色开盘](../fock/bicolor.md#有混合-wick-值时)，第二份用对角阵 $\operatorname{diag}(1,\omega,\omega^2,0)$，$\omega^3=1,\omega\ne1$。后者每个非空圈块只留三的倍数且系数 $3/4$，首轴主路系数为一。照[单区开盘](../fock/unity.md#wick-真空下的开盘)逐项使用[弱首行](total.md#物理矩)和全色 Wick，真空对数为 $\frac32\sum_{j\ge1}(8t)^{3j}\operatorname{tr}(K^{3j})/(3j)$。因此只须 $8t\|K\|<1$ 即有足够的绝对收敛。这里取的是极限律中级数的积分，没有在格上交换无穷级数。由[壳算子](../frame/ring.md#壳算子)，所需 $t_0$ 可与壳数无关。证毕 (4)。

## 用两份负轴剂量

取 $\lambda=1/(1+c_0)$。由 (4) 第一行，Hölder 给出
$$
       \mathbb E_\chi e^{-t\ell}\le
        R_H(-t)\,
             \exp\big\{(1-\lambda)\mathcal D_0(t)
                              +\lambda\mathcal D_\theta(t)\big\}.   \tag{6}
$$
这里 $\mathcal D_0(t)=-\frac12\log\det(I-(tK)^4)$。只须在保持首轴不变时使另一份真空对数严格降低。

在每层的定标壳函数上选一张切面，使两边各留一座固定正体积且函数有正底的小球。各层按自己的转动使用。先删去切面在壳单位下的 $\epsilon$ 邻域，小球仍在。两边分别用 $T_0,T_1$。在下式中用 $K$ 表删去以后势的算子，记 $J_j$ 为 $\prod_{a=1}^j K(x_a,x_{a+1})$ 在两种颜色都出现的区域的积分。则
$$
             J_2\le C n,\qquad J_3\ge c_1 n ,                     \tag{7}
$$
常数不依赖小的 $\epsilon$。确实异层的 $J_2$ 用[层间平方和](../frame/ring.md#壳算子)。在第 $i$ 层缩放后，$J_2$ 的被积量至多 $C|x-y|^{-2\sigma}$，其中 $\rho<\sigma<2$ 为合格半径所用的指数。跨面时，距离 $d$ 档的第一点还须在厚度 $O(d)$ 内，故每档至多 $C d^{4-2\sigma}$，可和。对 $J_3$，每层仅取两球间的混合三点，彼此的核值至少 $c U(r_i)$ 且每球的势积分至少 $c/U(r_i)$，得到下界。

(2) 给出
$$
      \mathcal D_\theta(t)-\mathcal D_0(t)
                =\frac14t^2\delta^2 J_2
                        -\frac13 t^3\sin^2\theta\,J_3
                        +O(n t^4|\theta|).                          \tag{8}
$$
四次起只须对迹的乘积逐项替换，差在第 $j$ 次至多 $C j|\theta|$。由 $K$ 的统一算子界及 $\operatorname{tr}(K^3)\lesssim n$ 得出余项，未用任何带符号算子迹的正性。

令 $\delta=\eta t$，$\eta>0$ 充分小固定。因 $\sin^2\theta=2\delta-\delta^2$，缩小 $t_0$ 后 (8) 右侧至多 $-c_2 n t^4$。代入 (6)，先得到留有窄隙的结论。再补回删去的势，左侧只会减小。右侧真空对数按非负的四次倍数项上控为完整势的值。参考项收敛于完整势的 $R_H(-t)$，由[参考首铃公式](../growth/cone.md#常数项与首个时间标记)或按小区间的预解式逐项支配即可。此时已固定 $n$，不要求两区支撑间隙趋零时 (5) 的绝对级数有统一上界。由此证得 (1)。
