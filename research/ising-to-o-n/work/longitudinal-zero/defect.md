# 一处奇度的局域散度和端场问题

## 坐标和权

取任意有限图，$N\ge4$，把单位球面自旋写为
$$
  s_i=(t_i,z_i),\qquad t_i\in\mathbb R^3,\qquad
 r_i=|t_i|=\sqrt{1-|z_i|^2},\quad T_i=t_{i1},\quad Y_i=z_{i1}.
$$
取非负点积耦合 $J_{ij}$，$T$ 方向的非负场 $h=L+R$ 支撑不交，允许 $z$ 中除 $Y$ 外的坐标有任意实场。令 $U(z)$ 为只在 $z$ 坐标上的作用，含边和场。记原配分为 $Z$，$\mathbb E T_i=m_i$，$K_{ij}=\mathbb E Y_iY_j$。先验在 $z_i$ 上的密度为 $c_N r_i$。记 $g(d)$ 为 $S^2$ 上均匀概率的三坐标矩，$e_1=(1,0,0)$。

把三根 $t$ 轴上的每条边分别展开，重数为 $n_{ij,\alpha}$；场腿重数为 $k_i$。统称计数表为 $n$，权为
$$
 W(n)=\prod_{\{i,j\},\alpha}\frac{J_{ij}^{n_{ij,\alpha}}}{n_{ij,\alpha}!}
                           \prod_i\frac{h_i^{k_i}}{k_i!}.
$$
记每点含场腿的三种度数为 $d_i=(d_{i1},d_{i2},d_{i3})$，$D_i=|d_i|_1$，$\epsilon_i=d_{i1}\pmod 2$。只取每点 $d_{i2},d_{i3}$ 为偶的表。对第一种奇偶暂不作限制，定义 Hilbert 空间用的权
$$
 \rho_n(z)=\frac{W(n)}{Z}e^{U(z)}
       \prod_i c_N g(d_i+\epsilon_i e_1)\,
                            r_i^{D_i+1+\epsilon_i}.
                                                                    \tag{1}
$$
用 $dz$ 表示所有开球的乘积 Lebesgue 测度，零权表略去，内积按 $\sum_n\int\rho_n\,dz$ 计算。令 $E$ 指全部 $\epsilon_i=0$ 的扇区，$O_i$ 指仅 $\epsilon_i=1$ 的扇区，则
$$
 \sum_{n\in E}\int \rho_n F(z)\,dz=\mathbb E F(z),\qquad
 \sum_{n\in O_i}\int\rho_n F(z)\,dz=\mathbb E[T_i F(z)] .              \tag{2}
$$
第二式即在原积分中多一枚 $T_i$。特别 $O_i$ 总质量为 $m_i$。

## 单个点的局域算子

以 $a_{ij}$ 表示第一轴的 $ij$ 边次数单位表，以 $a_i^0$ 表示本点场腿次数单位表。对每个 $\epsilon_i=1$ 的表取
$$
   (d^{\rm loc}_i\varphi)_n
       =\partial_{Y_i}\varphi_n+
          \sum_{j:\epsilon_j=0} J_{ij}Y_j
                         (\varphi_n-\varphi_{n+a_{ij}}).
                                                                    \tag{3}
$$
其余表上取零。另在场点设
$$
           (d_i^{\rm end}\varphi)_n
                   =\varphi_{n-a_i^0}-\varphi_n
           \quad(\epsilon_i=1,\ k_i>0),                               \tag{4}
$$
其余取零。

(3) 的零空间可在各开球内部按分布理解。这是闭子空间，因为每个固定正权表上 $L^2$ 收敛蕴含开球内局部 $L^1$ 收敛。等价地，取一切有限表、内部紧支光滑函数的形式伴随像的闭线性张成的正交补。

该核的正交投影局域。固定 $i$ 的邻点所有接向外部的边重数，以及闭邻域外的全部变量，只在闭邻域内的变量及内部边重数上操作。(3) 只改本点入射次数，邻点第一轴奇偶只用到其入射次数。(1) 的所有相应密度比只需要这些计数和至多再外一层的 $z$。由逐外部变量的条件内积可作核投影，等价性可用可数个内部紧支测试验证。因此充分远的两个此类投影对易。这一步允许在全部扇区上操作，实际要用的伴随向量只需支在 $O_i$。

## 只走第一轴的迹

对 $n\in O_i$ 及 $l=L,R,h$，定义 $b_i^l(n)$ 为从 $i$ 出发只沿第一轴边逐次抽取，最后一条场腿落入 $l$ 的概率。每一步均在当前位置全部未用的第一轴半边和场腿中均匀取一枚，沿普通边移动后删去所用副本，抽到场腿即停。每一次所在点都是唯一奇点，故过程有限且必停。于是 $0\le b_i^l\le1$，且
$$
     d_{i1} b_i^l(n)=k_i\lambda_i^l+
                  \sum_j n_{ij,1} b_j^l(n-a_{ij}),\qquad
                   \lambda_i^l=\mathbf1_{\{l_i>0\}}.                 \tag{5}
$$
次数为零的项省略。定义 $v_i^l$ 在 $O_i$ 上为 $b_i^l(n)$，其余为零。令
$$
             X_i^l=(d_i^{\rm loc})^*v_i^l .
$$
这里取对内部测试的形式伴随，下文也说明它属于相应投影核的正交补。逐项有
$$
 \boxed{\qquad
 (X_i^l)_n=
 \begin{cases}
   \displaystyle (D_i+2)b_i^l(n)Y_i/r_i^2, & n\in O_i,\\[1mm]
   \displaystyle -n_{ij,1}\frac{D_j+2}{d_{j1}}\,
                   b_i^l(n-a_{ij})Y_j/r_j^2,
                        & n\in O_j,\ j\sim i,\\[1mm]
    0,& \text{其余}.
 \end{cases} \qquad}                                                 \tag{6}
$$
确实对 $O_i$ 上的导数作分部，打在 $e^U$ 的导数与 (3) 的对角乘法相消。打在本点幂次上给第一行。第二行用
$$
   J_{ij}\frac{\rho_{n-a_{ij}}}{\rho_n}
        =n_{ij,1}\frac{D_j+2}{d_{j1}r_j^2},\qquad n\in O_j.
$$
这是因为 $i$ 点的球面积分幂次未变，而 $j$ 点有
$g(d_j-e_1)/g(d_j+e_1)=(D_j+2)/d_{j1}$。按 (5)，
$$
      \sum_i X_i^l=
       \sum_j\mathbf1_{O_j}\frac{(D_j+2)k_j\lambda_j^l}{d_{j1}}\,
                              Y_j/r_j^2 .                             \tag{7}
$$
故散度和只在相应端的单奇扇区。

## 二次代价

在耦合度和普通度数有统一上界且场为零或一致有界的带内，有
$$
   \sum_{n\in O_i}\int \rho_n (D_i+2)^2r_i^{-4}\,dz
                 \le C\left(m_i+\sum_{j\sim i}m_j\right).            \tag{8}
$$
先固定表及其余坐标。单点 $e^U$ 的上下界比有固定上界。$O_i$ 上的本点密度含 $r_i^{D_i+2}$，且 $D_i\ge1$，所以 $r_i^{-4}$ 的平均一致有界。用 $r_i$ 作变量时，零端有一枚额外的 $r_i\,dr_i$，最坏幂次是 $3-4+1=0$；用单调性只需看 $D_i=1$。这是取三根隐藏轴的用处。

再用 $(D_i+2)^2\le C2^{D_i}$。右侧在 (2) 对应将接触 $i$ 的三根隐藏轴作用再加一次，含本点 $T$ 场。写这个附加因子为 $G_i$，则要估的量至多为 $C\mathbb E(T_i G_i)$。该局部测试关于全体 $T$ 反射为奇，各点弦长 Lipschitz 常数统一有界；由[单次反射](../continuity/mirror.md#单次翻转)即得 (8)。固定图在端点也有有限上界，只是常数允许依赖该图的场。

因此 $X_i^l$ 确实在 $L^2$，因 $n_{ij,1}\le d_{j1}$。它是紧支测试的伴随像在 $L^2$ 的极限。可先截断计数表，(6) 的每一输出只有固定有限个输入，上界 (8) 及支配收敛仍适用。对固定表再在球边界处截断。只在第 $i$ 点有微分，令截断从 $r_i=\varepsilon$ 到 $2\varepsilon$ 过渡，导数至多 $C/r_i^2$，其平方在该带上的积分由 (8) 趋零。其余点只需有界截断。故 $X_i^l$ 垂直于 (3) 的核。

距离超过二时，$X_i^l,X_j^{l'}$ 由 (6) 的扇区支撑正交。在分层最近邻图的内带，逐层把 $X_i^l$ 合并，层向量的模方和于是至多为带及其两步邻域内一阶磁化之和的常数倍。

## 全偶源和端点

若在 (4) 中以 $O_i$ 上的
$Y_i(D_i+2)k_i\lambda_i^l/(d_{i1}r_i^2)$ 作速度，伴随像恰好在 $O_i$ 消去 (7)，在 $E$ 留下 $l_iY_i$。这是 (6) 所用密度比的场腿版本。各端的全偶源
$$
       F_L=\mathbf1_E (L\cdot Y),\qquad F_R=\mathbf1_E (R\cdot Y)
$$
故均有精确散度分解，且由 (2) 有 $\langle F_L,F_R\rangle=L^{\mathsf T} K R$。

然而对于左端的 $i$，(4) 作用在 $F_R$ 上，在 $O_i$ 的 $k_i>0$ 处留下 $R\cdot Y$，通常非零。另一端同样如此。若只用 (3)，则 (7) 所得两组源分别支在不交的单奇扇区，交量为零。因此上述内点界与两个代数分解尚不能直接给出全偶源在[局域投影](../continuity/local-projection.md)下所需的远处不变性。
