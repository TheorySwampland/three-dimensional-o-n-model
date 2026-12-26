# 极点场余图的无色圈表和逐表生成树界

**研究推导，待复核。** 采用[极点实场软命中](incline.md)的三维最近邻球面、固定有限 $N\ge4$、偶周期磁化率端点、该温度的周期热力学极限、W、可积二荷纪录和正主窗。沿子列 $c_R=b_R/g_R\to c>0$，$t\eta$ 在固定正紧区间，先抽全部纵场桥，后抽真空圈。每圈在 $D$ 内用实际占用除以 $R^3 b_R$ 得 $L_{\gamma,R}$。记 $\theta=N/2$。

## 圈表及其着色

可以取联合子列，得到 $D$ 内可数个非零局部有限正测度 $L_\gamma$。在每个紧盒 $I\Subset D$，$\sum_\gamma L_\gamma(I)^2$ 有全部固定矩。每圈独立取 $N$ 色均匀标记 $\xi_\gamma$。对每个沿纵轴为零、总和为零的对角列 $d$，极点场的[横向张量](../harmonic/transverse.md#结论)有联合表示
$$
                D_d(v)=\sum_\gamma d_{\xi_\gamma} L_\gamma(v).
                                                                    \tag{1}
$$
这里仅指对角张量的联合律，不把真实磁场也取为圈表的函数。

给任意非负光滑内支 $u$，写 $\ell_\gamma=L_{\gamma,R}(u)$。先以两横轴之差作 $d$。按[场桥的着色](../traceaxis/color.md#一份公共的底层测度)，给出全部纵场桥后，横轴的真实自旋边缘正是余图上带半径的零场律。按[零场独立染色](../coloring/limit.md#给定颜色)，(1) 在格点精确成立。故
$$
          \mathbb E_t\Big(\sum_\gamma\ell_\gamma^2\Big)^k
                        \le (N/2)^k\,\mathbb E_t D_d(u)^{2k}
                        \lesssim_k 1
$$
由先对颜色作条件 Jensen 和[强场横向高矩](../harmonic/hybrid.md#结论)。再用[软命中 (1)](incline.md#结论)，取 $w=u,\ v=A u$，记 $H=\sqrt uG\sqrt u$。对 $\ell_\gamma\le1/A$ 有 $1-e^{-A c_R\ell_\gamma}\gtrsim_c A\ell_\gamma$。故
$$
        \limsup_R\mathbb E_t\!\!\sum_{\ell_\gamma\le1/A}
                    \ell_\gamma^2
             \lesssim_c\operatorname{tr}\{H^2(I+A H)^{-1}\}
                         \longrightarrow0\qquad(A\to\infty).
$$
这里 $H$ 是非负 Hilbert–Schmidt 算子，逐个特征值用支配收敛。于是[统一编号](../coloring/limit.md#同一份编号)的两个条件都已满足，把整数盒换为 $D$ 内的穷竭盒得上述结论。任何固定批互异编号求和、每圈至少放两枚标记的正测度都可按该文末段取极限，先用连续窗。下文还给这些极限测度在位置变量上的密度界。

## 指定配对

在 $I$ 内放 $k\ge2$ 枚标记，各点两腿，无自配。给定编号配对 $\pi$，把每个点的两腿分别接上图中的开路，去掉各路后保留实场配分。记相应非负标量配对权除以 $b_R^k$ 为 $\rho_{R,\pi}$，腿的收缩用单位自旋坐标。沿进一步子列，这些分片常值函数都有弱极限密度 $\rho_\pi$。对位置 $x_1,\dots,x_k$，令 $G_{ij}=G(x_i-x_j)$，以 $G_{ij}$ 作完全图电导，$r_{ij}$ 为有效电阻。则对几乎所有位置，
$$
            \boxed{\qquad
             \sum_\pi \rho_\pi\prod_{ij\in\pi} r_{ij}\le C^k .
                    \qquad}                                        \tag{2}
$$
允许将每对腿的统一常数换入 $C$，边按重数计。

为证，取三根横轴，以 $z=s^1+\mathrm i s^2$ 和实数 $a_i$ 写
$$
               q_i=z_i+a_i^2\bar z_i+2\mathrm i a_i s_i^3 .
$$
两根这样的腿收缩得 $2(a_i-a_j)^2$，故无自配，$\prod_i q_i^2$ 展开中的各指定配对同号。固定互异角参数，每个 $q_i^2$ 是横向无迹二次型的复线性组合。由[横向高矩 (1)](../harmonic/hybrid.md#结论)，每个 $\rho_{R,\pi}$ 在某个 $L^{1+\gamma}(I^k)$ 一致有界，$\gamma$ 可依赖 $k$。据此取弱极限。

再用[强场分离核的第一次微分 (2)](../duplicate/radius.md#虚边界的第一次微分)，在该页所有次数取二。其多项式的实根性及最高项的算术几何平均界给
$$
          \sum_\pi \rho_\pi\prod_{ij\in\pi} (a_i-a_j)^2
              \le C^k\left(\frac1k\sum_{i<j}G_{ij}(a_i-a_j)^2
                      \right)^k .                                  \tag{3}
$$
具体地，在[保留相邻腿数的多项式](../duplicate/factor.md#每个位置保留相邻的两种腿数)中，常数项的极限为 $\prod_i\alpha p(x_i)^2$，$p=GF$ 在 $I$ 上有正上下界。负的一次项除以常数项为
$4\sum_{i<j}G_{ij}(a_i-a_j)^2/(p(x_i)p(x_j))$。最高次 $k$ 的系数绝对值就是上式左边的 $2^k$ 倍。这里用非负根参数的积不超过平均值的 $k$ 次方。所引上界沿进一步子列逐点几乎处处成立，以刚证的一致可积性传给密度。先取有理参数再用连续性，(3) 对同一满测集上的全部实参数成立。

取 $a_i$ 为[电阻高斯](../nullcone/tree.md#用零向量实现电阻)，固定一根为零，其余的协方差为相应删行列的 Laplace 矩阵的逆。于是 $\mathbb E(a_i-a_j)^2=r_{ij}$，$\sum_{i<j}G_{ij}r_{ij}=k-1$。对 (3) 取对数再平均。右边由 Jensen 至多给 $C' k$。左边由 $u\mapsto\log\sum_\pi e^{u_\pi}$ 凸，以及
$\mathbb E\log(a_i-a_j)^2=\log r_{ij}+\mathbb E\log Z^2$、$Z$ 为标准正态，至少为
$$
         \log\left(\sum_\pi\rho_\pi\prod_{ij\in\pi}r_{ij}\right)-C''k.
$$
若全零则直接成立。这证明 (2)，没有对右边的高斯二次型直接取 $k$ 次矩。

## 两种求和

按[指定一枚圈](../insert/sample.md#真空圈的大小)在余图中展开，再对场桥取平均，每圈标记的循环次序对应上面的编号配对。每圈因子 $\theta$ 及每点腿的单位因子都可收入 $C^k$。这里闭圈变成按标记切开的路之后，其余表先抽纵场桥或先抽指定路给出同一正测度。由 (2) 得到两种上界。

* 固定次数、固定配对时，每条边 $ij$ 可用 $C_k B(|x_i-x_j|)$ 计费，其中 $B$ 是[短距包络](jitter.md)。确实用长度严格小于 $|x_i-x_j|/k$ 的边作连通分解，$i,j$ 在不同分量，按割集有
  $r_{ij}^{-1}\le k^2 G(|x_i-x_j|/k)$。因此固定批圈标记测度受相应圈边积之和上控，无需将各条边所用的 $C_k$ 用于增长次数。
* 对单圈上的全部次序，取任意非负有界内支窗 $f,w$，支在 $I$，有
$$
   \boxed{\qquad
       \mathbb E\sum_\gamma L_\gamma(w)L_\gamma(f)^{p+1}
        \le C^{p+1}p!\,B_w\|f\|_1 A_f^p,\quad
              p\ge0,\quad
       A_f=\sup_x(G*f)(x),\quad B_w=\sup_x(G^2*w)(x).
       \qquad}                                                      \tag{4}
$$
  这里常数与 $p$ 无关。将 (2) 代入[生成树求和 (2)、(3)](../nullcone/tree.md#一份自由窗和一个重复窗)即可。具体对 $w$ 处取根，删它的一条邻边后按生成树上各电阻的积至少为树权总和的倒数，删边另付根电导之和。故所得每项为树加一条根邻边，先积叶子再在根处用平方核，余链逐次用 $A_f$。树和添边的选择共至多 $(p+2)^{p+2}\le C^{p+1}p!$。

最后，[软命中 (1)](incline.md#结论)的左边可换成上述连续圈表的期望，削弱参数换成 $c$。确实每个求和项由常数乘 $L_\gamma(w)L_\gamma(v)$ 支配，前述平方和尾界及高矩足够。阶梯窗的间断平面在二标记时为零测，因 (2) 给绝对连续密度，故用上下连续逼近即可。
