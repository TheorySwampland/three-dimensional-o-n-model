# 擦圈后的相位二阶矩与额外的一次接触

研究推导，待复核。对[普通开迹的擦圈](../inequality/erase.md)，把无源和有源净流二阶矩的变化直接按普通真空闭迹计数。与[仅用原开迹接触](../interface/winding.md)相比，擦圈后的平方项只用自避路，真空损耗中须再**减去**一项接触，且这项可按同一路面积分计算。以下等式未使用温度假设。

## 有限图与公式

取有限连通零场铁磁 XY 图，$x\ne y$，普通真空配分和点积为 $Z,G=G(x,y)>0$。在每条边选方向，以 $w$ 为反对称的实边函数。路径读数 $I_\gamma$ 是按遍历方向累加 $w$，含重复步。$n$ 记物理净流，令
$$
    D(w)=\mathbb E_{x-y}(w\cdot n)^2-\mathbb E_0(w\cdot n)^2 .
$$
按普通入出配对取一份开迹，作顺次擦圈，余下的自避路记为 $\sigma$。对每点半径 $r$，$G^r$ 表示将各边乘上两端半径后仍对单位自旋算的点积，$\sigma^r$ 是该图的一份擦圈自避路。

另取普通真空有向闭迹表 $\mathcal L$，每点将各次访问和一个余量作参数全一的 Dirichlet 分割。现在对一条闭迹 $\gamma$，**只扣除这一条圈**用去的时间，令 $r_v^2=1-\ell_v(\gamma)$，并写
$$
      T_\gamma=\frac{r_x r_y G^r(x,y)}{G},\qquad
      h_\gamma=\Pr_r(\sigma^r\cap\gamma\ne\varnothing).
$$
这里 $\Pr_r$ 在给定这条圈和时间后另抽样，$T_\gamma,h_\gamma$ 都在 $[0,1]$。则有
$$
   \boxed{\quad
       D(w)=\mathbb E I_\sigma^2
        -\mathbb E_0\sum_{\gamma\in\mathcal L}
                   \big[1-T_\gamma(1+h_\gamma)\big] I_\gamma^2 .
         \quad}                                                      \tag{1}
$$
只取一条边上的 $w$ 即得净数平方的版本。还有总箭数的同型公式，$|\gamma|$ 是步数，
$$
   \boxed{\quad
    \left.\partial_t\log G_{e^t J}(x,y)\right|_{t=0}
       =\mathbb E|\sigma|-\mathbb E_0\sum_{\gamma\in\mathcal L}
                      \big[1-T_\gamma(1+h_\gamma)\big]|\gamma| .
       \quad}                                                        \tag{2}
$$
$\sigma$ 的分布只需给定经过的点集后计算余图接触的部分，不必将任一擦去的子路同真空圈匹配。这里没有在逐圈意义下断言方括号非负。

## 带相位的 Laplace 变换

给点 $i$ 取可变的平方半径 $a_i>0$，键强变成 $J_{ij}\sqrt{a_i a_j}$。为取二阶矩，在每一有向步 $ij$ 上乘 $e^{\mathrm i u w_{ij}}$。置
$$
  B_{ij}=(J_{ij}/2)e^{\mathrm i u w_{ij}},\qquad
  M=\operatorname{diag}(t)-B,\quad F=(\det M)^{-1},\quad R=M^{-1}.
$$
$t$ 是对 $a$ 的 Laplace 变量，取实部充分大。对所有 $a_i$ 作变换，带相位真空配分给 $F$，带 $x-y$ 源的未归一配分再乘 $\sqrt{a_xa_y}$ 给 $F R_{xy}$。这从复高斯积分得到，也可以在两式中将所有有向边强看作独立变量逐项计数。若源的约定给 $R_{yx}$，只需整体反转方向，所用二阶矩均不变。

按[顺次擦圈](../inequality/erase.md#完整路与擦圈)展开，经过给定自避路 $\sigma$ 的项为
$$
      \left(\prod_{ij\in\sigma} B_{ij}\right)
                       F\Delta_A,\qquad
       A=V(\sigma),\qquad \Delta_A=\det R_{A,A}.
$$
确实在依次离开各点前，所有被擦去的部分各是一条回路，只允许回避较早已离开的点，全部回路生成函数的乘积是这个主子式。论证按每一步保留方向，故带相位仍成立。现在
$$
        F\Delta_A=F^2\det M_{A^c,A^c}.
$$
把行列式的对数按闭路展开。带根有向闭路 $\gamma$ 长 $n\ge1$，$v_n=v_0$，记
$$
       b_\gamma(t)=\frac1n
               \prod_{k=0}^{n-1}\frac{J_{v_k v_{k+1}}}{2t_{v_k}} .
$$
在 $u=0$，$F\Delta_A$ 的一阶相位导数为零，因为每条闭路与其反向相消。负二阶导数为
$$
       F\Delta_A\sum_{\gamma}
                b_\gamma(t) I_\gamma^2
                    (1+\mathbf1_{\{V(\gamma)\cap A\ne\varnothing\}}).
                                                                    \tag{3}
$$
一份来自对数 $F$，另一份仅留接触 $A$ 的圈，因为 $\det M_{A^c,A^c}$ 正好扣去全部不接触者。对所有耦合乘 $e^t$ 的对数导数同样成立，只将 $I_\gamma^2$ 换成 $|\gamma|$，此处微分参数与 Laplace 变量分开。

## 还原一条真空闭迹

对任一函数 $f$，其 Laplace 变换乘 $\prod_{k=0}^{n-1}t_{v_k}^{-1}$，对应给每一步一份 Lebesgue 时间 $\tau_k\ge0$，在各点时间总和 $\ell_i<a_i$ 上将 $f(a)$ 改成 $f(a-\ell)$ 再积分。在 $a_i=1$，一条普通真空闭迹的期望计数对带根步列与这些时间的权为
$$
        \frac1n\left(\prod_{k=0}^{n-1}\frac{J_{v_k v_{k+1}}}{2}\right)
               \frac{Z(r)}{Z(\mathbf1)}\,\prod_k d\tau_k ,
                  \qquad r_i=\sqrt{1-\ell_i}.
$$
这是[指定闭迹的权](../../../ising-to-o-n/work/infrared/excursion.md#开迹和闭迹的计重)，指定一次出现再按全部 $n$ 个根平均，即使有周期重复也仍计 $n$ 个有标号位置。故对 (3) 先将其余 $F\Delta_A$ 及自避路的步权还原，相对于这条真空圈，剩余的量恰为
$$
       r_x r_y G^r(x,y)\,
               \Pr_r(\sigma^r=\sigma)
                  (1+\mathbf1_{\{\gamma\cap\sigma\ne\varnothing\}}).
$$
对 $\sigma$ 求和再除原来的 $G$ 即得 $T_\gamma(1+h_\gamma)$。此外，直接对自避路步权求导还要加上 $I_\sigma^2$ 或 $|\sigma|$，于是与真空项相减得到 (1)、(2)。各项可先逐阶计数再求和，原有限图的总箭数有任意阶指数矩，且 $T_\gamma(1+h_\gamma)\le2$，所以各式绝对收敛。

## 两种精确的损耗

在 (1) 右端可以将 $I_\sigma^2$ 换成没有擦圈的 $I_\eta^2$，同时将 $1-T_\gamma(1+h_\gamma)$ 换成 $1-T_\gamma$。这是因为普通路展开中剩余因子是 $F$，没有额外的主子式。用 (2) 也可作同样替换。因此得到
$$
 \begin{aligned}
     \mathbb E I_\eta^2-\mathbb E I_\sigma^2
               &=\mathbb E_0\sum_{\gamma\in\mathcal L}
                                     T_\gamma h_\gamma I_\gamma^2,\\
     \mathbb E|\eta|-\mathbb E|\sigma|
               &=\mathbb E_0\sum_{\gamma\in\mathcal L}
                                     T_\gamma h_\gamma |\gamma|.
 \end{aligned}                                                       \tag{4}
$$
特别擦去部分的总步数或带号净量平方损失不需要按接触的次数增加费用。由同一路在弱图的显式半径因子，$1-T_\gamma$ 至多为原图路径碰到该圈的概率，参照[逐路径比较](encounter.md#独立占用律之间的相遇)。式 (4) 给出从这份未擦圈损耗中还可以精确扣去的一项。目前还不能把扣剩的平方损耗按严格小于一的倍数控制在自避路的平方读数以内。
