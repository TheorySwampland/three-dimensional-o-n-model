# Q1　零场宏观闭环的 Poisson–Dirichlet 分拆

固定有限 $N\ge3$，三维最近邻零场单位球面铁磁，取边长 $n$ 的偶环面，体积 $V=n^3$，允许 $\beta_n\to\beta>0$。用[闭环图](loop.md)的普通球面配对，$\ell_L$ 计闭环 $L$ 所用的格边副本数，$K=\sum_L\ell_L$。令
$$
 m=m_*(\beta),\quad c=3\beta\,\nu(Y_0Y_{e_1}),\quad
 d=3\beta\,\nu(X_0X_{e_1}-Y_0Y_{e_1}),\quad
 \kappa=Nc+d,\quad \theta=N/2 .
$$
$\nu$ 为沿 $X$ 轴的最大磁化纯态，$Y$ 为横轴。无磁化时取唯一平移不变态。以下是研究证明，尚待独立复核。

## 一　定理

将 $\ell_L/V$ 依降序排列，不足补零，取逐坐标拓扑。有
$$
       \boxed{\qquad (\ell_{(i)}/V)_{i\ge1}
                    \ \Longrightarrow\ d\,{\rm PD}(0,\theta).\qquad}       \tag{1}
$$
这里 $\mathrm{PD}(0,\theta)$ 定义为把
$$
                B_i\prod_{j<i}(1-B_j),\qquad
       B_i\ \text{独立同分布，密度为 }\theta(1-x)^{\theta-1}
                      \ \ (0<x<1)
$$
降序排列后的分布。特别，极限总质量几乎必然等于 $d$，恰好耗尽[无限访问密度](infinite.md)。这是逐坐标极限的总质量，原来全部闭环的总质量趋于 $\kappa$。

若 $m=0$，由[闭环二阶矩](loop.md)即知最大项趋零。下设 $m>0$，故 $d>0$，置 $\lambda=d/m^2$。证明同时给出一个删环公式。按长度依次标记固定数目的不同闭环，删去它们，剩余配分在各点按访问数升维。该模型的前 $N$ 维平均自旋向量 $\bar s$ 满足
$$
             \boxed{\quad \lambda|\bar s|^2
                  =d-\sum_{L\ {\rm 已删}}\ell_L/V+o_{L^2}(1).\quad}       \tag{2}
$$
所用的标记测度在下一节明确。这个等式把剩余磁化和已经删除的真实长度联系起来，不要求先知道分拆律。

## 二　删环与另一轴的全部观测

对于非负整数表 $v$，令 $Z_v$ 为各点球面维数 $N+2v_x$、只用前 $N$ 个分量相互作用的配分，球面先验均归一化。期望记为 $\langle\cdot\rangle_v$。以下 $s$ 总是前 $N$ 维投影，$\bar s=V^{-1}\sum_i s_i$。图律记为 $\mathbb P_v$，每次闭合仍给 $N$，单点分母用 $D_{N+2v_x}$。记 $w_x(L)$ 为 $L$ 在 $x$ 的配对访问次数。设
$$
       A_X=\frac{\beta_n}{V}\sum_{\langle i,j\rangle} X_iX_j,\qquad
       A=\sum_{\gamma=1}^N A_\gamma .
$$
$A_\gamma$ 为各轴的同类读数。对任意只用 $Y$ 轴的多项式 $F$，有精确等式
$$
   \boxed{\quad
      \mathbb E_v\sum_L\frac{\ell_L}{V}
                     \langle F\rangle_{v+w(L)}
               = N\langle A_X F\rangle_v .\quad}                           \tag{3}
$$
左侧先在图上选环，再用新的自旋积分。并未假定有带符号自旋与原配对图的正联合律。

证明时先在一条无向边 $ij$ 上选一个副本，按 $i,j$ 的固定次序切开，所得两端放 $X$ 标签。选择数抵消该边阶乘的一层，留下系数 $\beta_n$。两个 $X$ 标签必须彼此相连，因为 $F$ 中其它标签全部沿正交的 $Y$ 轴。将其路径连同所切副本拿走，访问表正是 $w(L)$，原闭环颜色和给 $N$，开成指定颜色的路径给一。若路径多次走同一边，逐次选不同副本，下降阶乘逐项与原分母抵消。在每个点，抽走 $w_x$ 个配对的分母分解为
$$
 D_{N+2v_x}(w_x+j)=D_{N+2v_x}(w_x)\,D_{N+2(v_x+w_x)}(j),
$$
$j$ 包括残图上来自 $F$ 的标签所用的配对。于是指定路径后，原残图配分 $Z_{v+w}$ 被换成同一配分乘 $\langle F\rangle_{v+w}$。反过来接上切边即可恢复指定副本，没有方向因子。对所有边求和除以 $V$ 得 (3)。此证明亦说明，按 $\ell_L/V$ 选环并记录该环的走法后，其余图的条件权恰为 $\mathbb P_{v+w(L)}$，副本标号重新连续编号即可。

对 $j\ge0$ 定义有限测度 $\mu_j$。$\mu_0$ 为 $v=0$ 的单位质量。每步从 $\mathbb P_v$ 取图，以 $\sum_L(\ell_L/V)\delta_L$ 为选取权，记录 $x_{j+1}=\ell_L/V$，把 $v$ 增加 $w(L)$。中间不归一化。由上面的残图分解，对应的长度边缘为
$$
     \int f\,d\mu_j =
       \mathbb E_0\sum_{L_1,\ldots,L_j\ {\rm 两两不同}}
           \prod_{i=1}^j\frac{\ell_{L_i}}V\
                    f(\ell_{L_1}/V,\ldots,\ell_{L_j}/V).                    \tag{4}
$$
而且在左边另取 $\mathbb P_v$ 的残图，可在右边直接用删去所列诸环的残图。$\mu_j$ 的质量由 $\mathbb E_0(K/V)^j$ 控制，这些矩一致有界，因为对固定 $t>0$，把 $\beta_n$ 换成 $\beta_n e^{t/V}$ 给
$\mathbb E_0 e^{tK/V}\le\exp(3\beta_n V(e^{t/V}-1))$。

记 $\mathcal E_j G=\int\langle G\rangle_v\,d\mu_j$，允许 $G$ 也依赖已记录的长度。对有界的旧长度函数 $f$ 和只用 $Y$ 的 $F$，(3) 给
$$
            \mathcal E_{j+1}(f F)=N\mathcal E_j(f A_X F).                   \tag{5}
$$
新长度没有出现在右边的测试中。接下来用总能量恢复它。

## 三　磁化平方记录已删长度

在原模型中，记 $\bar Y$ 为 $\bar s$ 的 $Y$ 分量。有
$$
                  \mathcal E_0(A_Y-c-\lambda\bar Y^2)^2\to0 .              \tag{6}
$$
事实上，由[整盒磁化与经验态的证明](loop.md#局部与整盒的磁化方向)，整盒平均和有限支撑自旋函数的空间平均联合趋于同一个均匀随机方向 $e$ 的纯态均值。这里用到磁化长度固定以及[给定磁化向量的遍历态唯一](../continuity/sphere.md)。对该方向，上面两个读数分别为 $c+d e_Y^2$ 和 $m e_Y$，且有限体积读数一致有界，得 (6)。

把 $F=(A_Y-c-\lambda\bar Y^2)^2$ 代入 (5)，因 $|A_X|\le 3\beta_n$，
$$
                 0\le\mathcal E_{j+1} F\le3N\beta_n\mathcal E_j F .
$$
故 (6) 对每个固定 $j$ 都成立。升维后的模型仍有前 $N$ 轴的正交对称性，于是求和得到
$$
                 \mathcal E_j(A-Nc-\lambda|\bar s|^2)^2\to0 .              \tag{7}
$$
这一步只传递了一个非负的单轴多项式，不需要对给定访问表证明新的有序态分类。

另一方面，$S_j=x_1+\cdots+x_j$，在删后图上以 $K'$ 记剩余副本数。对固定历史和实数 $z$，配分对边强共同缩放的前两阶导数给
$$
       \mathbb E_v(K'/V-z)^2
             =\langle(A-z)^2\rangle_v+V^{-1}\langle A\rangle_v.           \tag{8}
$$
先在 $j=0$ 用 (6) 对各轴求和及 $|\bar s|^2\to m^2$，得 $K/V\to\kappa$ 于均方，亦由指数矩界得全部固定阶收敛。再在 (8) 取 $z=\kappa-S_j$，按 $\mu_j$ 积分。由 (4) 及 $K'/V+S_j=K/V$，左端至多
$\mathbb E_0[(K/V)^j(K/V-\kappa)^2]\to0$。最后一项为非负，故
$$
             \mathcal E_j(A+S_j-\kappa)^2\to0 .
$$
与 (7) 相减，得到 (2)。在 (7)、(8) 中，图和自旋只通过相同的删环历史比较。

## 四　带长度权的递推

令 $R=|\bar s|$，$r_j=d-S_j$。对均匀球面方向 $e$，记 $a_p=\mathbb E e_Y^{2p}>0$。有
$$
      \mathbb E e_X^2 e_Y^{2p}=\frac{a_p}{N+2p}\qquad(p\ge0),
$$
由球面偶矩直接得到。对每一个 $v$，给定 $R$，向量 $\bar s$ 的方向可按均匀球面取。于是在 (5) 中取 $F=\bar Y^{2p}$，并在右边以 $c+\lambda\bar X^2$ 替换 $A_X$，误差由 (6) 的删环版本控制。对任何有界连续的旧长度函数 $f$ 得
$$
 a_p\mathcal E_{j+1}(f R^{2p})=
        N a_p\mathcal E_j\!\left[
          f R^{2p}\Big(c+\frac{\lambda R^2}{N+2p}\Big)\right]+o(1).
$$
乘 $\lambda^p/a_p$，两边分别用各自的 (2)，得到
$$
   \int f r_{j+1}^p\,d\mu_{j+1}
     =\int f\left[Nc\,r_j^p+\frac{\theta}{\theta+p}r_j^{p+1}\right]
                                                  d\mu_j+o(1).              \tag{9}
$$
替换任意固定次幂时用 (4) 后的矩界与 Cauchy–Schwarz。$r_j$ 在有限体积可以为负，(2) 保证所有极限只在 $0\le r_j\le d$。

由 (4) 的紧性、(9) 和紧区间的多项式逼近，$\mu_j$ 的长度边缘逐个 $j$ 收敛。从 $r_0=d$ 开始，给定旧长度后的新长度 $x$ 使用下列**未归一化**的核，随后令 $r\leftarrow r-x$，
$$
           \boxed{\qquad Nc\,\delta_0(dx)+r\,\mathrm{Law}(rB)(dx),
              \qquad B\sim\mathrm{Beta}(1,\theta).\qquad}                  \tag{10}
$$
确实，$r_{j+1}=r_j-x$，而 $\mathbb E(1-B)^p=\theta/(\theta+p)$。$p=0$ 时给出总质量因子 $Nc+r$，其余矩唯一确定给定旧长度的积分。零点质量记录了按副本抽取时可能抽到的非宏观环。

## 五　从 (10) 识别降序分拆

取任一逐坐标分布极限 $(p_i)$，存在性由 $K/V$ 的紧性得到。在所有 $x_i>0$ 的开集上，(10) 的 $j$ 步测度就是
$$
   \mathbb E\sum_{i_1,\ldots,i_j\ {\rm 两两不同}}
      p_{i_1}\cdots p_{i_j}\,\delta_{(p_{i_1},\ldots,p_{i_j})}.             \tag{11}
$$
先取支撑与每一坐标零点分离的紧支连续测试。若 $K/V\le C$，只用前有限项即可，项数由 $C$ 与支撑给定。其余由统一矩界去掉，然后由测度唯一性得到 (11)。

由 (10) 的支撑，任何有限个正项的和几乎必然不超过 $d$，对所有 $j$ 取交集即 $\sum_i p_i\le d$。另一方面在 (11) 取 $j=1$，在正半轴上的质量由 (10) 恰为 $d$，故
$$
                            \sum_i p_i=d\quad\text{几乎必然}.
$$
现在给定分拆，按剩余各项的大小比例无放回抽取。前 $j$ 项全部取得正数的联合次概率律，由 (11) 除以
$$
                  d(d-x_1)\cdots(d-x_1-\cdots-x_{j-1})
$$
得到。此式可先截断倒数再单调取极限。对 (10) 来说，这恰好删掉每一步正半轴上的因子 $r$，剩下依次取 $x_i=r_{i-1}B_i$，$B_i$ 独立且具有第一节的密度。每个有限步数所得质量都为一。剩余量均值为 $d(\theta/(1+\theta))^j$，故降到零。这样抽到的项穷尽全部正质量，降序排列即给 (1)。这也证明了全列收敛。

## 六　对重入问题的含义

令 $\delta>0$，在零场原图上按长度计超过门槛的环。由 (10) 的第一步及 $\delta$ 处无原子，
$$
 H_n(\beta,\delta)=
   \mathbb E_0\sum_L\frac{\ell_L}V\mathbf1_{\{\ell_L\ge\delta V\}}
       \ \longrightarrow\
   \begin{cases}
      d(1-\delta/d)^\theta,&d>\delta,\\
      0,& d\le\delta .
   \end{cases}                                                       \tag{12}
$$
在 $d=0$ 也可由二阶矩直接估计。特别，若 $0<\delta<d$，按 (12) 的权选取单环，残图中的 $\lambda|\bar s|^2$ 收敛到 $(d-\delta)U$，其中 $U$ 的密度为 $\theta u^{\theta-1}$，$0<u<1$。这是由 (2) 和 (10) 条件化得到。

在 $a<b$ 两端均有 $d>\delta$ 时，记 $I_n$ 为普通图平均总副本数减去按 (12) 的权归一化后的平均总副本数，再对 $d\beta/\beta$ 在 $[a,b]$ 积分。对 $H_n$ 取对数导数得到
$$
 \lim_n I_n
       =\log\frac{d_a}{d_b}
           +\theta\log\frac{1-\delta/d_a}{1-\delta/d_b}.                    \tag{13}
$$
若 $d_a>\delta$ 而 $d_b\le\delta$，则 $I_n\to+\infty$。这包括 $d_b=\delta>0$ 的情形。固定门槛就能在仍有序的区间内检测 $d$ 的下降。(1) 给出了给定 $d$ 时分拆的全部分布，(2) 还确定了剩余磁化，但都没有将两温度的 $d$ 排序。要排除重入，仍须控制标记环与总副本数间的负相关。
