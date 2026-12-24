# 对角行列式在磁极点处必须有正的对数二阶导数

**研究推导，待复核。** [加两维的平均行列式](wedge.md)只沿真对角权的正方向，在零点右边一处就足以检验 W。这里给出极点公式及推导。尚未证明一般图上排除这些极限所需的凹性。

## 两份多项式

在三维最近邻、[周期磁化率端点](../../continuity/endpoint.md)、任意固定有限 $N\ge3$ 采用 W 和[可积二荷牛顿纪录](../plateau/selector.md)。用[磁极点](polemode.md#固定增边参数)的普通磁窗 $f$、张量窗 $h$、磁系数 $\ell$、$c_h$，写
$$
     \kappa=N/2,\quad \tau=1-\delta,\quad F=\sqrt\delta\,\ell,
        \quad v_i=\frac{h(i/R)}{R^3 b_R},\quad H_i=\delta v_i/c_h .
$$
未增边图为 $J$，增边图 $J'=J+\tau\ell\ell^{\mathsf T}$。包含对角常数无碍，下文配分函数也包含该常数。用前页的 $\mathcal P$，记
$$
 \begin{aligned}
          \mathcal P_{J'}(t\operatorname{diag}H+u FF^{\mathsf T})
                &=P(t)+u B(t),\\
          T&=\sum_i H_i/N .
 \end{aligned}
$$
当 $J'$ 含有对角项时，取去掉对角后的图计算 $\mathcal P_{J'}$。位于 Laplace 变换内的 $J'$ 则可保留对角项，将变换变量逐个平移即可。$P(0)=1,\ P'(0)=T$。以下先固定 $\delta>0$，取偶周期热力学与格距极限，最后令 $\delta\downarrow0$。如内层极限不唯一，指所有聚点给同一末极限。

对 $t>0$，有
$$
 \boxed{\begin{aligned}
       e^{-Tt} P(t)&\longrightarrow
               \frac{1+(1+1/\kappa)t}{(1+t/\kappa)^{\kappa+1}},\\
       e^{-Tt} B(t)&\longrightarrow
                         (1+t/\kappa)^{-\kappa-1}.
 \end{aligned}}                                                     \tag{1}
$$
收敛包括任意固定次导数，在正半轴的紧区间上一致。因此
$$
   \begin{aligned}
       (\log P)''(t)&\longrightarrow
           \frac{\kappa+1}{(\kappa+t)^2}
                    -\frac{(1+1/\kappa)^2}{(1+(1+1/\kappa)t)^2},\\
       (\log B)''(t)&\longrightarrow\frac{\kappa+1}{(\kappa+t)^2}.
   \end{aligned}                                                      \tag{2}
$$
第一行在 $t>\kappa/\sqrt{\kappa+1}$ 时严格正。故只要在这些图上排除某一处这样的正下界，就能排除该分支的 W。注意逐点剂量 $\|tH\|_\infty\to0$，但这里不用 $tT$ 小。第二行已有一枚标记，在整个正半轴都可检验。

## 有限图的正表示

用[行列式变换](wedge.md#全阶的恒等式)，把 Laplace 矩阵记成 $L=\operatorname{diag}(m_i)-J$，变换核为 $e^{-m\cdot q/2}$，$q$ 是平方半径表。令
$$
        W_t=\det(L+t\operatorname{diag}H)\det L^{-\kappa-1},
              \qquad
        K_t=\ell^{\mathsf T}(L+t\operatorname{diag}H)^{-1}\ell .
$$
以下等式在所有 $m_i$ 充分大时计算。由秩一行列式公式，$P,B$ 分别将
$$
       W_t(1-\tau K_t)(1-\tau K_0)^{-\kappa-1},\qquad
       W_t\delta K_t(1-\tau K_0)^{-\kappa-1}                          \tag{3}
$$
作逆变换，取 $q=\mathbf1$ 后除以增边图的径向配分。展开第一项以前先写
$$
       1-\tau K_t=(1-\tau K_0)+\tau(K_0-K_t).
$$
这使下文的所有开桥项在 $t\ge0$ 时都非负。

为说明 $W_t$，取原图的[裸圈测度](../driven/loop.md#指定圈)，在半径表 $q$ 的真空上按每条圈的时间 $T^\gamma$ 取权
$$
            1+\frac{1-e^{-tH\cdot T^\gamma/2}}{\kappa}.
$$
其乘积的未归一积分恰给 $W_t$ 的逆变换。确实原真空强度为 $\kappa$，相对 $\det L^{-\kappa}$，这份修改给出裸圈的 $1-e^{-tH\cdot T^\gamma/2}$ 的积分再取指数。按裸圈迹公式，这个指数是 $\det(L+t\operatorname{diag}H)/\det L$。因所引页的 Laplace 变量是 $m/2$，其裸路径逆阵正是 $2L^{-1}$。本页一枚 $K_0$ 表示一条普通桥，以实际单位自旋的一根实轴作端点，故裸路径带因子 $1/2$。$K_t$ 在此基础上再乘 $e^{-tH\cdot T^1/2}$。这些约定也可逐次在 $t=0$ 用迹公式核对。

在原图上先开 $j$ 条有编号的同窗 $\ell,\ell$ 桥，使用指定配对的未归一积分 $\Pi_j$，无桥项为一。以 $q'=\mathbf1-\sum_{a=1}^j T^a$ 为剩余半径平方，再按 $q'$ 的真空抽圈。写
$$
       L_a=\frac{v\cdot T^a}{2c_h},\qquad S_j=\sum_{a=1}^j L_a,\qquad
       L_\gamma=\frac{v\cdot T^\gamma}{2c_h},\qquad
       w(z)=\left(1+\frac{1-e^{-z}}{\kappa}\right)e^{-z/\kappa}.
$$
在乘上 $e^{-Tt}$ 以后，共同读数为
$$
      D_j(t)=e^{-t\delta S_j/\kappa}
                             \prod_\gamma w(t\delta L_\gamma).
$$
这里首项不能略去，因为剩余圈的总时间只等于 $q'$。对实 $t\ge0$ 有 $0<D_j(t)\le1$。零步圈也计入，乘积收敛由点数有限且总时间固定即得。

以 $Z'=\langle e^{\tau|\sum_i\ell_i s_i|^2/2}\rangle_J$ 表增边配分比，$(a)_m$ 为上升阶乘。则 (3) 等价于
$$
 \begin{aligned}
   Z' e^{-Tt}P(t)
     &=\sum_{m\ge0}\frac{(\kappa)_m}{m!}\tau^m
                                     \Pi_m[D_m(t)]\\
     &\quad+\sum_{m\ge0}\frac{(\kappa+1)_m}{m!}\tau^{m+1}
               \Pi_{m+1}[(1-e^{-t\delta L_1})D_{m+1}(t)],\\
   Z' e^{-Tt}B(t)
     &=\sum_{m\ge0}\frac{(\kappa+1)_m}{m!}\delta\tau^m
               \Pi_{m+1}[e^{-t\delta L_1}D_{m+1}(t)] .
 \end{aligned}                                                      \tag{4}
$$
每个 $\Pi_j$ 已除以原图真空配分。上述变换在平方半径的正正交域内可逐项使用。具体地，在固定图上先取实 $t\ge0$。把额外圈因子展开成指定圈，按 $1-e^{-x}\le x$ 放大，每枚指定圈的时间分母都可消去，任意紧盒上由全部时间的指数控制。固定圈数及桥数的积分用[单纯形上的裸路径](../twoplane/tilt.md#负二次势和两条路)作一致收敛及连续性。桥数级数在有限图固定半径紧盒上也由有界磁窗的指数级数及其导数控制。故变换等式可以在 $q=\mathbf1$ 取值。

## 只用原图三个实色

这里给出取限所需的估计。对每个固定 $m\ge0$，
$$
 \begin{aligned}
           &\|\Pi_m\|\to1,\qquad Z'\to\delta^{-\kappa},\\
           &\limsup_R\Pi_m\Big[\sum_\gamma L_\gamma^2\Big]\le C,\\
           &\limsup_R\Pi_m[(S_m-m)^2]\le C(m+1),\\
           &\Pi_{m+1}[L_1]\to1,\qquad
                        \limsup_R\Pi_{m+1}[L_1^2]\le C .
 \end{aligned}                                                      \tag{5}
$$
所有 $C$ 都不依赖 $m$，这里不用先有给定旧表的联合 Poisson 极限。

确实，写 $M_a=\sum_i\ell_i s_i^a$，任取三根不同轴 $X,Y,Z$。指定同窗配对的总质量等于 $\mathbb E M_X^{2m}/(2m-1)!!$，由 W 得首项。$Z'$ 用[实磁窗高斯支配](polemode.md#固定增边参数)。对固定 $\tau<1$，(4) 的级数尾一致消失。可用稍大的 $\tau'<1$ 比较正级数 $\sum(\kappa)_m(\tau')^m\|\Pi_m\|/m!$，所多的多项式因子由 $(\tau/\tau')^m$ 吸收。

引入两个实轴的差
$$
               D_{YZ}=\frac1{2c_h}\sum_i v_i
                                     ((s_i^Y)^2-(s_i^Z)^2).
$$
以 $M_X^{2m}/(2m-1)!!$ 插入原图。真空圈按颜色独立均匀着色后，$D_{YZ}$ 的条件均值为零，二阶矩为 $\kappa^{-1}\sum_\gamma L_\gamma^2$。还原到原图相应插入即 $\mathbb E[M_X^{2m} D_{YZ}^2]/(2m-1)!!$，见[分块卷积](../traceaxis/color.md#一份公共的底层测度)。由[纯张量联合矩](../frequency/residual.md#等式)，极限中的 $D_{YZ}$ 只用 $Y,Z$ 的高斯场，与 $M_X$ 独立，故得第二行。

换用 $D_{XY}$，每条已开桥都给其自身的 $L_a$，余圈仍条件均值零。于是
$$
        \Pi_m[(S_m-m)^2]\le
             \frac{\mathbb E[M_X^{2m}(D_{XY}-m)^2]}{(2m-1)!!}.
$$
在极限的 $X$ 高斯场中分出 $p_f M_X$，其余场与 $M_X$ 独立。$D_{XY}$ 的纯 $M_X$ 部分正是 $(M_X^2-1)/2$，余下是 $M_X$ 乘一个独立的中心线性读数，加一个独立于 $M_X$ 的中心二次读数。用 $M_X^{2m}$ 偏置后，$M_X^2$ 的均值为 $2m+1$，方差为 $4m+2$，故得到 (5) 第三行。

在 $m+1$ 条桥中，第一条染 $Y$，其余染 $X$。此时 $D_{YZ}$ 的条件均值恰为 $L_1$。一、二阶矩分别用 $\mathbb E[M_X^{2m}M_Y^2 D_{YZ}^j]/(2m-1)!!$ 确定或上控。仍用 $X$ 的独立性及 $D_{YZ}$ 中 $(M_Y^2-1)/2$ 的系数，得到最后一行。

## 级数求和

可在扇形 $\operatorname{Re}t>0,\ |\operatorname{Im}t|<\operatorname{Re}t/\sqrt{\kappa+1}$ 处理。此时 $|w(t)|\le1$。事实上置 $x=\operatorname{Re}t,\ y=\operatorname{Im}t$，有
$$
 |\kappa+1-e^{-t}|^2\le(\kappa+1-e^{-x})^2+(\kappa+1)y^2 .
$$
而 $\kappa^2 e^{2x/\kappa}-(\kappa+1-e^{-x})^2$ 在零处为零，导数至少为 $2x$，由 $e^{2x/\kappa}\ge1+2x/\kappa$ 及 $1-e^{-x}\le x$ 得出。因此 (4) 经解析延拓仍成立，在每个固定紧区内有
$$
    \left|D_j(t)-e^{-t\delta S_j/\kappa}\right|
                   \le C\delta^2\sum_\gamma L_\gamma^2 .
$$
这里只用了 $\left|1-w(z)\right|\le C |z|^2$ 和乘积望远镜求差。由 (5) 每个 $j$ 的积分上极限误差均为 $O(\delta^2)$。三行级数除以 $Z'$ 后，这项的合计至多为 $O(\delta)$，因为最大一份归一权和为 $O(\delta^{-1})$。

在 (4) 第二行，把 $1-e^{-t\delta L_1}$ 换成 $t\delta L_1$，第三行把 $e^{-t\delta L_1}$ 换成一。由 (5) 归一后总误差仍为 $O(\delta)$。在第二行用同窗桥的交换对称性将 $L_1$ 换成 $S_{m+1}/(m+1)$，再换成一。每项在格距上极限的相对积分误差至多 $C/\sqrt{m+1}$，此时权和已一致有界，且任意有限个 $m$ 的权都趋零。

最后每个 $e^{-t\delta S_j/\kappa}$ 换成 $e^{-t\delta j/\kappa}$，积分误差的上极限至多 $C\delta\sqrt{j+1}$。在概率权
$$
                 \delta^\gamma\frac{(\gamma)_m}{m!}\tau^m,
                     \qquad \gamma=\kappa,\ \kappa+1
$$
下，$m$ 的均值是 $\gamma\tau/\delta$，故该误差合计为 $O(\sqrt\delta)$。以上替换的求和均先固定 $\delta$ 截尾再取格距极限，对替换后的确定上界作无穷求和即可。剩余的三项只需用
$$
       \sum_{m\ge0}\delta^\gamma\frac{(\gamma)_m}{m!}
                \tau^m e^{-t\delta m/\kappa}
          =\left(\frac{\delta}{1-\tau e^{-t\delta/\kappa}}\right)^\gamma
                        \longrightarrow (1+t/\kappa)^{-\gamma}.
$$
第一行给 $\gamma=\kappa$，第二行给 $t$ 乘 $\gamma=\kappa+1$ 的极限，第三行给 $\gamma=\kappa+1$。相加即为 (1)。估计在扇形紧集上一致，按 Cauchy 积分公式可对任意固定次导数取限，故有 (2)。
