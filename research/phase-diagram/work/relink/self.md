# 同点半径响应对所有同号荷的严格正性

研究推导，待复核。任意有限各向同性铁磁单位球面图，$N\ge3$，非负纵场沿 $X$，取一根横轴 $Y$，写 $\zeta=X+\mathrm iY$。为避免零分母，先令各场 $h_i>0$。下面将半径响应取在带标签的同一点，不对别处的实际升温作符号假设。

## 各点的一腿及任意阶的平均

给半径 $r_i=\sqrt{2q_i}>0$，普通边系数为 $J_{ij}$，场系数为 $b_i$。在所给半径表，单位自旋上的实际作用系数为
$$
             K_{ij}=r_i r_j J_{ij},\qquad h_i=r_i b_i .
$$
记
$$
   c_{k,i}=\langle \zeta_i^k\rangle,\quad
       M_i=c_{1,i},\quad
   u_{k,i}=c_{k,i}^{1/k}/M_i,\quad
   D_{k,i}=q_i\partial_{q_i}\log(r_i^k c_{k,i}),\qquad k\ge1.
$$
求导保持 $J,b$ 不变。各阶均值严格正，逐个标签接本点场即够。有
$$
   \boxed{\begin{aligned}
       0<D_{1,i}&<1,\qquad
                   D_{1,i}\ge\tfrac12\quad(N=3,4),\\
       \sum_i M_i^2(D_{k,i}-D_{1,i})
           &\ge\frac12\sum_{\{i,j\}}
                     K_{ij}M_iM_j
              \frac{(u_{k,i}-u_{k,j})^2}{u_{k,i}u_{k,j}} .
   \end{aligned}}                                                     \tag{1}
$$
另有逐点界
$$
 \boxed{\quad
       u_{k,i}\le u_{k,j}\text{ 对全部 }j\sim i
             \quad\Longrightarrow\quad D_{k,i}\ge D_{1,i}.
       \quad}                                                        \tag{2}
$$
特别在齐次场的平移不变图和齐次半径上，全部阶数在每一点都适用 (2)。

## 固定带标签的点

给图添加一个共同球面点 $o$，以 $h_i$ 接各点，取无场。记 $K_{io}=h_i$，把 $o$ 一起列入 $i$ 的邻点。为读物理场可将 $s_o$ 固定于 $X$，因而 $M_i=\langle s_i\cdot s_o\rangle$。先由[单点径向分部](../thermal/radial.md#逐点恒等式)得
$$
     2 D_{1,i}=
       \frac1{M_i}\sum_{j\sim i} K_{ij}M_j
        -(N-2)-\sum_{j\sim i} K_{ij}\langle s_i\cdot s_j\rangle ,
                       \qquad M_o=1 .                              \tag{3}
$$
这里每个 $M_j$ 都是未钉 $i$ 的原图读数。

现在改把 $s_i$ 固定为 $X$，余图正纵场是 $K_{ij}$。在这份余图记
$$
                H_{jo}=\operatorname{Cov}(X_j,X_o),\qquad
                T_{jo}=\langle Y_jY_o\rangle .
$$
如[固定原点](../../../ising-to-o-n/work/phase-diagram/window.md#固定原点)的计算，
$$
       M_i=\sum_{j\sim i}K_{ij}T_{jo},\qquad
       M_j=\langle s_i\cdot s_j\rangle M_i+H_{jo}+(N-1)T_{jo}.
$$
第一式是共同转动，第二式包括 $j=o$。代入 (3) 得到
$$
                 2D_{1,i}
                    =1+\frac1{M_i}\sum_{j\sim i} K_{ij}H_{jo}.
                                                                    \tag{4}
$$
由[实协方差支配](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)有 $|H_{jo}|\le T_{jo}$，且 $N=3,4$ 时 $H_{jo}\ge0$，见[两块比较](../disorder/charge.md#两个平面比较)。下界严格，因为 $j=o$ 有正权且纵向方差严格正。上界也严格，因为 $T_{oo}-H_{oo}>0$，这等于 $M_i^2$ 减去在余图的 $o$ 处二次同号荷。该严格性用[单点多项式的论证](arrival.md#系数的正号)即可，有限图同样有有界邻场。

## 混合阶不低于几何平均

对原来有纵场的图及任意两个点 $i,j$，有
$$
       \langle\zeta_i^{k-1}\zeta_j\rangle
                        \ge c_{k,i}^{(k-1)/k}c_{k,j}^{1/k},
            \qquad c_{k,i}\le c_{k-1,i}M_i .                        \tag{5}
$$
为证，把同号源生成函数限在两个非负方向，用[同号偏导后的实稳定逼近](../thermal/dissipation.md#正性与单点等式)。在两点分别作 $a,b$ 次同号偏导，其中 $a+b=k-2$。结果在零点的常数项正，二阶对数导数矩阵非正定，指全部特征值非正。此处可用[同号二元行列式](../center/product.md#二元行列式)，两个方向的半正定系数作任意实线性组合后仍对称，对数的二阶导为负的平方迹。故未取对数的 Hessian 至多有一个正特征值。它的对角和非对角项都非负，二阶子式非正，即
$$
 \langle \zeta_i^{a+1}\zeta_j^{b+1}\rangle^2
    \ge \langle \zeta_i^{a+2}\zeta_j^b\rangle
                              \langle\zeta_i^a\zeta_j^{b+2}\rangle .
$$
沿总次数固定的一列用对数凹即证首式，$k=1$ 直接取等。次式是同号插入后的 Rayleigh 比较。

对 $\zeta_i^k$ 使用同点径向分部，余下 $k-1$ 枚同号腿不会产生接触项，因复方向的双线性平方为零。和 (3) 相减后由 (5) 得
$$
  2(D_{k,i}-D_{1,i})
    \ge \sum_{j\ne o}K_{ij}\frac{M_j}{M_i}
                 \left(\frac{u_{k,j}}{u_{k,i}}-1\right)
       + h_i\left(\frac{c_{k-1,i}}{c_{k,i}}-\frac1{M_i}\right).
$$
末项非负，故有 (2)。乘 $M_i^2$ 后沿每条普通边把两个方向相加，即得 (1)。这里并没有把两点的混合阶对数凹误作任意边的荷响应单调性。

## 真实终时与同点二次荷

另看有限正场、共同 $q$、平移不变图。按[全部通场路的计时](residue.md#无场余图)，$a=c_{2,i}$ 是全部通场路在一点的平均耗时比例。将一条路从任意给定格点 $x$ 跑到场，记 $T_i$ 是它在 $i$ 的实际耗时，$Q=q\mathbf1-T$，$P_i(Q)=\partial_i\log H(Q)$，$h$ 为单位自旋的齐次场。则在**完整终时**，
$$
    \boxed{\quad
       \frac{h M}{2}\,\mathbb E_x
          \sum_i T_i\,[P_i(Q)-P_i(q\mathbf1)]
                        = a D_{2,0}>0 .
       \quad}                                                       \tag{6}
$$
先对每次停留的实际时间分部，$\mathbb E_x[T_i P_i(Q)]=\mathbb E_x n_i$，见[末表的分部 (6)](arrival.md#不对原点时间作截断)。对每条通场路的两个场端分别取作起点，再除体积，正好得到左侧因子 $hM/2$。全部通场路每点的平均接续数为
$$
              d_h=\tfrac12\sum_{j\ne o}K_{0j}
                                      \langle\zeta_0\zeta_j\rangle
                                         +\tfrac12 h M .
$$
普通边上标记一份副本后两端都通场，给第一项；每条路的步数加一才是接续数，无步的路也算一次，故有第二项。左端于是为 $d_h-qP_0(q\mathbf1)a$，恰为二次同号腿的径向分部式 $aD_{2,0}$。

在三维有序点先送体积再撤场，(6) 右端有[真实得分的正系数 (2)](arrival.md#结论)，包括严格性。这里给有限图上的整体终时正号，不只是在[棋盘积分 (2)](chess.md#不作线性化的得分)中平均路径扣量倍数。两者的减项不同，(6) 减初值，棋盘式减各位置的同值表。对尚未加权的固定一处及跨点求和，(1)–(6) 没有给出符号。

## 任意余图仍有不加位置权的终时正号

对二次荷，(6) 实际上可以在每一张非齐次表上继续使用。令 $a_i=c_{2,i}$，取实 Hilbert 空间中向量 $\xi_i$ 满足
$$
            \xi_i\cdot\xi_j
                    =1-\frac{\langle\zeta_i\zeta_j\rangle}{M_i M_j}.
$$
存在性由[同号两路二次型 (4)](../anisotropy/virtual.md#结论)在无记录、辅助表为实际场时给出。于是 $\|\xi_i\|^2=1-a_i/M_i^2$。不再要求平移不变或半径相同，用 $P_i(q)=\partial_{q_i}\log H(q)$。有精确式
$$
 \boxed{\begin{aligned}
    \frac12\sum_x h_x M_x\,\mathbb E_x\!
            \left[\sum_i T_i(P_i(Q)-P_i(q))\right]
        &=\sum_i a_i D_{2,i}\\
        &=\sum_i a_i D_{1,i}
           +\frac12\sum_{\{i,j\}}K_{ij}M_iM_j
                                     \|\xi_i-\xi_j\|^2\\
        &\hspace{8mm}+\frac12\sum_i h_i M_i\|\xi_i\|^2>0 .
 \end{aligned}}                                                     \tag{7}
$$
普通边仍然只计一次。第一行逐点作 (6) 的时间分部，再按每条场端所在位置汇总。总场路在 $i$ 的平均耗时为 $q_i a_i$。每次接续有两个端口，普通入射端口的均数为 $\sum_j K_{ij}\langle\zeta_i\zeta_j\rangle$，场端口均数 $h_i M_i$，故接续均数是二者之和除以二。第二行直接把两份径向分部相减。对普通边，配对两方向后有
$$
       2\langle\zeta_i\zeta_j\rangle
                 -a_i M_j/M_i-a_j M_i/M_j
                        =M_i M_j\|\xi_i-\xi_j\|^2 ,
$$
对场端只需 $M_i-a_i/M_i=M_i\|\xi_i\|^2$。这一步用二次荷自身的 Gram 阵，去掉了 (1) 对二次荷原有的 $M_i^2$ 测试权。

因而可以逐步取当前表，按 $h_x M_x$ 在各点抽取起点，按[单腿时钟](stop.md#在正场跑一条路)走到场后真实扣量，再在新图重复。每一步当前的 $h_x$ 都是 $b_x\sqrt{2q_x}$。给定过去时，刚用去的时间与得分变化的内积有严格正条件均值，恰为 (7) 的右端除以 $\sum h_x M_x/2$。这是一种逐步重新按场端改权的过程，没有把它等同于对一份预先抽好的配对图逐条均匀取路。此正号没有去掉耗时内积，不能单独用于推出给定远处首达后的某个未访问顶点有非负得分差。

## 原图的任意删路比例与局部正测试

另取原来的普通配对图，给每条通场路独立标记，以概率 $t\in[0,1]$ 删除，$T_i^{[t]}$ 是已删除的全部时间，$Q^{[t]}=q-T^{[t]}$。取
$$
          P_i^{[t]}=\partial_i\log H_{\sqrt{1-t}\,b}(Q^{[t]}).
$$
这里下标是乘实际长度的场系数。则每点均有
$$
      \boxed{\quad
          \mathbb E\,T_i^{[t]}(P_i^{[t]}-P_i(q))=t a_iD_{2,i}.
       \quad}                                                       \tag{8}
$$
按[全部耗时卷积 (1)](residue.md#无场余图)，拆成两类路后改为
$$
           H_b(q)=\int H_{\sqrt{1-t}\,b}(q-T)\,dW_{\sqrt t\,b}(T).
$$
测度 $W$ 不依赖初始预算。故已删除时间的均值 $t q_i a_i$ 对初始 $q_i$ 求偏导就得到 (8)，积分端点因 $N>2$ 不产生额外项。特别取 $t=1$ 即为完整无场余图得分。$P_i^{[t]}$ 也可换成 $P_i^{[1]}$，再对未删路用同一卷积取条件均值即可。这次不需逐步选择起点。

置 $c_{ij}=K_{ij}M_iM_j$，$(\mathcal L_c f)_i=\sum_j c_{ij}(f_i-f_j)$。令 $\phi\ge0$ 为任意确定表，若
$$
              \omega_i=(\mathcal L_c\phi)_i+2h_iM_i\phi_i\ge0
                          \qquad\text{逐点},
$$
则
$$
 \boxed{\begin{aligned}
   \sum_i\phi_i\,\mathbb E[T_i^{[t]}(P_i^{[1]}-P_i(q))]
        &=t\sum_i \phi_i a_i D_{1,i}
          +\frac t4\sum_i\omega_i\|\xi_i\|^2\\
        &\quad+\frac t4\sum_{\{i,j\}}c_{ij}(\phi_i+\phi_j)
                                    \|\xi_i-\xi_j\|^2 .
 \end{aligned}}                                                     \tag{9}
$$
只需把 (7) 的边贡献在两端相加以前用
$2\xi_i\cdot(\xi_i-\xi_j)=\|\xi_i-\xi_j\|^2+\|\xi_i\|^2-\|\xi_j\|^2$，再沿边分部。给定任意一点 $v$ 可解 $\omega=\delta_v$，因场严格正，算子正定，解由最小值原理非负。这样在真实非齐次图上还保有局部下界 $t\|\xi_v\|^2/4$。单条路按 (7) 左端求和并再给各位置乘权 $\phi_i$，也有 (9) 在 $t=1$ 的右端。二者均保留位置 $i$ 自己的时间因子，尚未将其换成另一点的首达。

## 退序迫使非对角真得分付出的对数

在三维偶周期同值图上取 $q=\beta/2$，普通步权一，$b_i=\epsilon>0$，所以单位自旋场随逆温取 $h=\epsilon\sqrt\beta$。记 $a=c_{2,0}$，定义真实余图得分的非对角和
$$
      B_{\epsilon,V}(\beta)
           =\frac1a\sum_{i\ne0}
                   \mathbb E[T_0^{[1]}(P_i^{[1]}-P_i(q))].
$$
若 $\beta_0<\beta_1$，$m_*(\beta_0)>0=m_*(\beta_1)$，则
$$
 \boxed{\quad
   \liminf_{\epsilon\downarrow0}\,\liminf_{V\to\infty}
       \frac1{\log(1/\epsilon)}\int_{\beta_0}^{\beta_1}
                          (B_{\epsilon,V})_-\,\frac{d\beta}{\beta}
                             \ge\frac{14}{71} .
    \quad}                                                          \tag{10}
$$
确实把 (8) 的卷积求导改成任意一处 $q_i$，右端在 $t=1$ 就是 $\partial_i(q_0a)$。故在有限图有
$$
             B_{\epsilon,V}+D_{2,0}
                          =\beta\,\frac d{d\beta}\log(\beta a).
$$
这里场系数 $b_i$ 不变，故不需要另作场修正。$D_{2,0}$ 非负，先积分再送体积。起点 $a$ 的撤场极限严格正，终点由[两种记录 (2)](../anisotropy/combine.md)得 $a\lesssim_d\epsilon^{4/(d+1)}$，任意 $d>135/7$。令 $d\downarrow135/7$ 即得 (10)。若能让非对角负部只付严格较小的对数，就可排除退序。这里全部路径时间都读自普通样本，只有同点项使用 (2) 的正性。
