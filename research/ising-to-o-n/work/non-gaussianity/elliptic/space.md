# 真实横坐标上的精确平方分解

**研究推导，待复核。** 任意有限连通零场球面铁磁图，$N\ge3$，三个实色 $X,Y,Z$ 都带 $\sqrt2$。自旋记作 $\sigma=\sqrt2\,s$，故作用写成
$$
   \sum_{i<j}K_{ij}\sigma_i\cdot\sigma_j,\qquad K_{ij}=J_{ij}/2 .
$$
非负非零磁窗 $f$，$M=X_f$，$P=Z_f$，
$V_0=\langle M^2\rangle$，$\delta=V_0^2-\langle M^4\rangle/3$。
与[带噪声的椭圆测试](test.md)不同，这里直接给出**全图一个实色** $Y$。帽号是此条件下的均值，记
$$
  V=\widehat{M^2},\qquad r_i=\widehat{X_iM},\qquad
   Q_{ij}=\widehat{X_i M Z_j P},\qquad C=rr^\top-Q.
$$
给定 $Y$ 后是半径依位置变化的零场 $O(N-1)$ 图。因此 $r_i,Q_{ij}$ 逐项非负，$Q$ 对称，$C\succeq0$，见[同号两腿](../spur/mixed.md#同号两腿的双线性型)。在任何点集 $D$ 上取一个只读 $Y_D$ 的光滑实向量场 $c$，在 $D$ 外各分量恒零。下标 $i$ 既指格点也指 $Y_i$ 导数方向，$\partial_i=\partial/\partial Y_i$。

## 恒等式

定义
$$
 \begin{aligned}
   \ell_i&= f_i+\partial_i c_i+
                    \sum_j K_{ij}(c_i-c_j)Y_j,\qquad
    B=\sum_i f_i c_i Y_i,\qquad m=r^\top\ell-B,\\
   \mathcal E(c)&=\sum_i f_i r_i c_i^2+
                    \sum_{i<j}K_{ij}Q_{ij}(c_i-c_j)^2 .
 \end{aligned}
$$
有 $\mathbb E m=V_0$ 及
$$
    \boxed{\quad
       \delta+\mathbb E(m-V_0)^2 =
           \mathbb E\left[
               \ell^\top C\ell+\mathcal E(c)
                  +\sum_{ij}Q_{ij}(\partial_i c_j)(\partial_j c_i)
                      \right].
          \quad}                                                     \tag{1}
$$
取 $D$ 为全图时，可在光滑**梯度场** $c$ 中使 $m\to V_0$ 于二阶均方。此时右端三项都非负。若只在 $D$ 上取梯度场，则可使 $\mathbb E[m\mid Y_D]\to V_0$。这后一情形还需处理 $m$ 本身的条件方差。

$\mathcal E$ 是位置指标上的二次型。给定 $Y$，取[绝对时间](../traceaxis/active.md#普通链的绝对时间)的 $f,f$ 桥 $\gamma$，不归一。第一项为起点上的 $c^2$ 积分。第二项是沿所有步的 $c$ 增量平方和积分的**一半**。确实标记一次 $i\to j$ 的步后拆开成两条路径，余量按步的两侧共同扣除，质量正是 $K_{ij}Q_{ij}$。用 $X,Z$ 两种颜色固定两条连接即可确认，反向还有同一质量。

## 两个独立的旋转参数

把 $c$ 看成全体坐标的光滑函数，在立方体 $[-\sqrt2,\sqrt2]^{\rm graph}$ 外作紧支光滑延拓。先取多项式或定义在开邻域上的光滑函数。令 $A_i(y)=f_i+\partial_i c_i(y)$，取两个标量 $u,v$。用
$$
  \int dy\;\mathbb E\!\left[
      M P \exp(u X_{A(y)}+v Z_{A(y)})
      \prod_i\delta_0\!\left(y_i-Y_i+c_i(y)(u X_i+v Z_i)\right)
                    \right]                                           \tag{2}
$$
的 $uv$ 系数作比较。$\delta_0$ 是一维单位点质量。以下可先将它换成支撑趋于零的光滑近似单位，只计算零点处偏导，再取极限。所有 $y$ 都在固定紧集，导数移到 $y$ 上的系数后逐项极限成立。

在原式直接微分，将点质量的导数按 $y$ 分部积分。指标 $i,j$ 给 $X_i Z_j$ 乘
$$
       A_i A_j-\partial_i(c_i A_j)-\partial_j(c_j A_i)
                   +\partial_{ij}(c_i c_j)
          =f_i f_j+(\partial_i c_j)(\partial_j c_i).
$$
所以 (2) 的混合导数为
$$
          V_0^2-\delta+
                     \mathbb E\sum_{ij} Q_{ij}(\partial_i c_j)(\partial_j c_i).
                                                                    \tag{3}
$$
因为 $M,P$ 是同一磁窗的两个正交分量，$\mathbb E M^2P^2=\mathbb E M^4/3$。

另一种计算在每个固定 $y$ 作旋转，使点质量的自旋项成为
$\sqrt{1+c_i(y)^2(u^2+v^2)}\,Y_i$，没有一次及混合项。具体地将旧 $Y$ 轴的读数换成
$$
      (Y_i+c_i(u X_i+v Z_i))/\sqrt{1+c_i^2(u^2+v^2)}
$$
并在 $Y,uX+vZ$ 平面作相应正交变换。旧 $X_i$ 成为
$X_i-u c_i Y_i-\tfrac12 c_i^2(u^2 X_i+uv Z_i)$ 加三阶余项，旧 $Z_i$ 有交换 $X,u$ 与 $Z,v$ 的式子。

* 原作用加上两个源的一次系数为 $X_\ell,Z_\ell$。$uv$ 系数只有
  $-\tfrac12\sum_{i<j}K_{ij}(c_i-c_j)^2(X_iZ_j+X_j Z_i)$。
* 旧 $MP$ 的一次系数为 $-B P,-B M$，$uv$ 系数为
  $B^2-(M X_{fc^2}+P Z_{fc^2})/2$，其中 $fc^2$ 是逐点乘积。

先给定 $Y$，所有系数中的 $y$ 均代入真实 $Y$。故同一系数是
$$
   \mathbb E\big[\ell^\top Q\ell-\mathcal E(c)-2 B r^\top\ell+B^2\big]
                      =\mathbb E[m^2-\ell^\top C\ell-\mathcal E(c)] .
$$
与 (3) 比较即得 (1) 的二阶部分。将 (2) 的 $M P$ 换成 $M$，只取 $u$ 的一次项，原坐标的 $A_i-\partial_i c_i=f_i$，转后给 $m$。若再乘任意光滑 $H(y)$，分部积分还给
$$
   \boxed{\qquad
        \mathbb E[H(m-V_0)]=\operatorname{Cov}(H,M^2)
                   -\mathbb E\sum_i r_i c_i\,\partial_i H .
           \qquad}                                                   \tag{4}
$$
这也可以逐点用 $X,Y$ 的无穷小旋转分部积分。取 $H=1$ 得所需的均值。

## 逼近常数

在 $D$ 上，令 $p$ 为 $Y_D$ 的密度，$\bar r_i=\mathbb E[r_i\mid Y_D]$。若 $c_i=\partial_i\phi$，由 (4) 有
$$
      \mathbb E[m\mid Y_D]=\mathbb E[V\mid Y_D]
          +p^{-1}\sum_{i\in D}\partial_i(p\bar r_i\partial_i\phi).
                                                                    \tag{5}
$$
说明最后的算子在闭立方体上以光滑函数作测试时，值域在 $L^2(p)$ 的均值零部分稠密。边缘密度相对于独立球面的 $Y_D$ 投影密度有光滑严格正的比 $p_*$，而
$$
                          \bar r_i=(2-Y_i^2)a_i(Y_D)
$$
中的 $a_i$ 也光滑。确实可以先给定 $Y_D$ 再展开所有横向作用。各点 $D$ 的剩余坐标带半径 $\sqrt{2-Y_i^2}$，只留偶次幂。在 $X_i M$ 中至少出现一对该点的剩余坐标。相应级数在紧集上连同任意固定阶导数绝对收敛。等价地在全图先给定 $Y$，再用独立球面投影在 $D$ 外积分未归一系数。在开立方体上 $a_i>0$，因各点沿正边可达一枚正磁端，所有半径在内部都正。

回到 $D$ 上半径 $\sqrt2$ 的独立球面之积，以 $p_*$ 作密度，取各球面方向上的系数 $2a_i$。对应散度型算子限制到只看 $Y_D$ 的光滑函数恰是 (5) 的算子，因为球面梯度满足 $|\nabla_iY_i|^2=1-Y_i^2/2$。若一份只看 $Y_D$ 的 $L^2$ 函数与值域正交，它与全流形上的光滑测试所得值域也正交。的确可以在各点绕 $Y$ 轴平均，这与算子交换。平均后的光滑测试是 $Y_D$ 的光滑函数，在两极用横坐标作任意阶 Taylor 展开，奇次消失、偶次只余半径平方的幂。

## 允许部分磁端权为零

把上面的流形算子乘 $p_*$ 并换负号，记作 $L$，它关于未加权体积对称、非负。所述正交函数 $h$ 满足 $Lh=0$ 的分布等式。可写 $L=-\sum_b D_b k_b D_b$，其中 $D_b$ 为每一球面上各坐标平面的旋转导数，$k_b\ge0$ 光滑。因为所有旋转方向的梯度平方和是球面梯度平方的两倍。取自伴光滑化 $S_\eta$，核为各球上弦距小于 $\eta$ 的非负光滑径向近似单位的积。它保持常数且与各 $D_b$ 对易。于是
$$
       2\langle S_\eta h,L S_\eta h\rangle
          =\langle h,[S_\eta,[L,S_\eta]]h\rangle\longrightarrow0 .
                                                                    \tag{6}
$$
说明末步。双对易子是 $-\sum_b D_b [S_\eta,[k_b,S_\eta]]D_b$。在总维数 $d$ 的流形上，中间算子的核为
$$
  \int S_\eta(x,z)S_\eta(z,y)
                        [2k_b(z)-k_b(x)-k_b(y)]\,dz .
$$
作每球面上交换 $x,y$ 的正交对合 $z\mapsto z'$，即取关于 $x+y$ 所在直线的镜像，保持其它规则相同。两核乘积不变。将 $2k_b(z)$ 替为 $k_b(z)+k_b(z')$，方括号遂为 $O(\eta^2)$。确实逐球有 $z+z'-x-y=O(\eta^2)$，由同半径及距离至多 $O(\eta)$ 得到。该括号对 $x,y$ 的一阶导数为 $O(\eta)$，二阶为 $O(1)$，由光滑性以及在 $x=y=z$ 时一阶也消失。后一点可将 $z'$ 在重合处的切向微分写成 $dx+dy-dz$。核的 $l\le2$ 阶导数至多 $C\eta^{-d-l}$，积分体积 $O(\eta^d)$。故两端旋转导数移到中间核后至多 $C\eta^{-d}$，支撑在距离 $O(\eta)$ 内，两边行和一致有界。于是双对易子在二阶空间一致有界。在光滑函数上 $S_\eta$ 连同任意阶旋转导数趋于恒等，故双对易子强趋零，稠密性即证 (6)。

旋转导数的加权平方和趋零，且 $S_\eta h\to h$。在不含各球极点的任意紧内区权有正下界，因此 $h$ 在内区为常数。$N\ge3$ 保证删去两极后连通。极点为零测集，故 (5) 的值域稠密性成立。这完成 (1) 所有逼近断言。
