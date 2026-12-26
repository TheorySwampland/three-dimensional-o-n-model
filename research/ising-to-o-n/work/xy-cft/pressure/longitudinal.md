# 带号纵向记录的角零点与单个二阶检验

在[真实中面](angle.md)的对称柱中，$X,Y$ 分别为实际端方向及横向坐标，$F=Y_u,G=Y_v$，$H=T^{-1/2}\mathbb E[F\mid J]$。这里只用有限铁磁 XY 图，直到最后才使用[标准柱纪录](strength.md#同一批较短柱)。以下为研究推导，待复核。

## 角度似然的实零点

设 $\mathcal A$ 是真中面 $J$ 的下列任一种记录，允许各点采用不同方式。

* 保留带号的 $X_i$ 真值。
* 给出 $\sqrt{\lambda_i}X_i+N_i$，$0\le\lambda_i<\infty$，噪声独立标准正态。取零包括不观测。

所有观测轴保持不动。两端共同转过 $\alpha$，置 $z=1-\cos\alpha$，记记录边缘相对零角的似然比为 $L(z)$。对每份记录，$L$ 延拓为实整函数，$L(0)=1$，所有零点 $r_j$ 都在 $(-\infty,0)\cup(2,\infty)$。更精确地，有
$$
 \boxed{\begin{gathered}
   L(z)=e^{A z}\prod_j(1-z/r_j)e^{z/r_j},\qquad
    A=\mathbb E[(F+G)^2-X_{u+v}\mid\mathcal A],\\
   \frac{d^2}{dz^2}\log L(z)=-\sum_j\frac1{(z-r_j)^2}
                    \quad(0\le z\le2),\\
   \mathbb E A=0,\qquad
   \mathbb E A^2=\mathbb E\sum_j r_j^{-2}.
 \end{gathered}}                                                     \tag{1}
$$
这里 $A$ 只在零角计算，零点按重数列出。第一段结论及 (1) 对任意顶点表上的同种记录都成立。这里只要求全部外场随角度共同旋转，另允许固定的纵向实场作为记录似然的一部分。

**证明。** 给定记录，剩余配分函数的横向场满足右半平面稳定性。具体取未固定点的变量 $p_i^\pm=k_i\pm\mathrm i l_i$，场项为 $k_iY_i+l_iX_i$。未固定点的普通边和单点因子用[双变量稳定逼近](../../lee/response.md#单点谱表示)。高斯记录只给出额外实纵向场和
$$
              -\lambda_i X_i^2/2=\lambda_i Y_i^2/2-\lambda_i/2.
$$
故除常数以外再作用
$\exp[\lambda_i(\partial_{i+}+\partial_{i-})^2/2]$。分解为偏导两两乘积的指数，系数非负，故保稳定。两个变量相同时也成立，对一阶偏导前后各取一次对数导数即可。

固定 $X_i=x_i$ 的点则只剩 $Y_i=\pm b_i$，$b_i=\sqrt{1-x_i^2}$。删去已固定的纵向项，把它们并入其它点的任意实纵场及常数。该点的单点配分为 $\cosh(b_i k_i)$，用其虚零点乘积截断，在 $\Re k_i>0$ 保稳定。涉及它的边只留下 $Y_iY_j$ 耦合，偏导用 $\partial_{k_i}$ 和 $\partial_{j+}+\partial_{j-}$ 或另一个 $\partial_{k_j}$，系数仍然非负。所有逼近在紧集上一致收敛，可先保留全部场变量，按非负系数在正实多圆盘顶点的和支配，最后再代入常数。因而由 Hurwitz，得到配分在所述开右半平面乘积内无零点。同样的逼近还允许改变一条普通边的纵向耦合到 $B_{ij}$，只须 $|B_{ij}|\le J_{ij}$，两种偏导系数相应为 $J_{ij}\pm B_{ij}$。

取 $h=u+v$。转角输入为
$$
               k_i=h_i\sin\alpha,\qquad
               l_i=h_i\cos\alpha+l_i^0,\qquad l_i^0\in\mathbb R .
$$
若 $0<\Re\alpha<\pi$，则
$$
      \Re p_i^\pm=h_i\sin(\Re\alpha)\exp(\pm\Im\alpha)
$$
两号的次序无关紧要。固定纵向的点也有 $\Re k_i>0$ 当 $h_i>0$。零场点加小正横场再取极限，正实角上的正配分排除恒零。固定纵向的点上可能另有随角变化的实场因子 $e^{h_i x_i\cos\alpha}$，在复平面也不消失。故复角的上述开带无零点。

对横向作总反射，给定记录后的被积式只需保留
$$
       e^{-zX_h}\cosh\!\left(\sqrt{2z-z^2}\,Y_h\right)
$$
在零角条件律下的期望。它是 $z$ 的整函数，增长至多为 $\exp(C_{\rm graph}(1+|z|))$。每个不在两条实外射线上的 $z$ 都有 $z=1-\cos\alpha$ 的开带原像，可令 $\cos\alpha=1-z$ 后从 $\exp(\mathrm i\alpha)$ 的两个互逆根中取上半平面的根。实端点直接用正性。由一阶整函数的 Hadamard 分解得到 (1) 的乘积。一次导数由上面的条件期望算出。零角下 $\mathbb E L(z)=1$，比较一次和二次项即得末行。每份有限图中被积式及各固定阶导数在紧集上一致有界，不依赖记录值。

## 一项检验决定整条局部似然

现在取标准柱的无界曲率纪录 $T\to\infty$。不要求二点幂律。记录只取在真中面，允许记录方式及精度任意随柱改变。置
$$
        V=\mathbb E[H^2\mid\mathcal A],\qquad
        Q_T(h)=\frac{\psi(e^{-\mathrm i h/\sqrt T}J)}{\psi(J)}
$$
为[中面似然平方根](orbit.md)。则
$$
 \boxed{\qquad
       \frac1{T^2}\mathbb E\sum_j r_j^{-2}
                         =16\operatorname{Var}(V)+o(1).
       \qquad}                                                       \tag{2}
$$
下列各项等价。

1. $V\to1$ 依概率。
2. (2) 左侧趋零。
3. 每个固定实数 $h$ 下，$\mathbb E|L(1-\cos(h/\sqrt T))-1|\to0$。
4. 给定 $\mathcal A$，整条 $Q_T$ 的条件律依概率弱收敛到 $h\mapsto e^{h Z-h^2}$ 的律，$Z\sim N(0,1)$，路径用任意固定有限阶的 $C^k_{\rm loc}$ 拓扑。

其中第 1 项仅涉及单个二阶量，允许给**全部**带号纵向中面记录。对纯真值还可写成
$$
     V=\frac1T\mathbb E[FG\mid\mathcal A].
                                                                    \tag{3}
$$
在带独立噪声时也成立。后式由给定真中面两侧独立且镜像同律。横向反射使 $\mathbb E[H\mid\mathcal A]=0$ 恒成立，故只检验一次项无法区分这几种情形。

**证明。** 在零点微分记录似然的条件期望，有
$$
 \frac A T=\mathbb E[2Q_T''(0)+2H^2\mid\mathcal A].
$$
由[正态轨道极限](orbit.md#一随机轨道的自相关)，$Q_T''(0)-(H^2-2)\to0$ 依概率。且
$$
      \mathbb E[Q_T''(0)^2]=3+O(1/T)\to\mathbb E(Z^2-2)^2,
$$
因为这是平均谱的四阶矩，有限角乘积的四阶累积量绝对值为 $O(T)$，再按 $T^2$ 归一。故这些平方一致可积。另由[单侧记录的次高斯估计](visible.md#单侧真记录的角信息)，$H$ 的各阶矩一致有界。这里用到纪录的较短柱比较，不用非零磁极限。因此 $A/T-4(V-1)\to0$ 于 $L^2$，得到 (2) 及前两项等价。

接下来用 (1) 的对数凹性，
$$
              (L(z)-1)_+\le L(z)\,z A_+,\qquad 0\le z\le2 .
$$
对于 $z=1-\cos(h/\sqrt T)$，有 $\mathbb E L(z)^2\le e^{C h^2}$。确实中面零角配分核的对数作为共同角的函数有二阶导数下界 $-C T$，由[任意边界角二阶比较](visible.md#单侧真记录的角信息)对两半柱相加。于是密度 $p_\alpha$ 在真中面满足
$$
                 p_\alpha^2\le p_0 p_{2\alpha}\,e^{C T\alpha^2}.
$$
先积分，再对记录用条件 Jensen 即得。因此
$$
       \mathbb E|L(z)-1|
             \le h^2 e^{C h^2/2}\left(\mathbb E A^2/T^2\right)^{1/2}.
$$
第 2 项推出第 3 项。第 3 项推第 4 项用[高斯指数矩唯一性](orbit.md#三高斯报告不能检出这一模式)，因为 $L(z)=\mathbb E[Q_T(h)^2\mid\mathcal A]$。最后第 4 项对零处导数平方截断再放开，用上述次高斯界得到第 1 项。

式 (1) 不能直接用于仅给无号振幅的记录，固定 $X_i$ 后再次对其符号混合时，实零点性质需要另证。[振幅的一范数上界](folded.md)直接处理这种较弱记录。目前未证 (2) 两侧在整张中面的真纵向资料下趋零。
