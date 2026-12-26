# 沿横向配对路计费的导数与正场真质量的 Lipschitz 界

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge2$，逆温度在任意正紧区间。取齐次实场 $hX$，$0<h\le1$，$G_{uv}=\langle Y_uY_v\rangle$ 为一根横轴的二点。写 $\tau=\tau(\beta,h)$ 为[真实指数质量](pole.md)，$w=\omega_h(\{\tau\})$ 为最慢层谱的原子质量，均取体极限。

## 结论

有绝对常数以外只依赖于 $N$ 和温区的 $C$ 使
$$
 \boxed{\quad
    h\big(|\partial_h G_{uv}|+|\partial_\beta G_{uv}|\big)
           \le C\left[G (I+\mathsf A)G\right]_{uv},
       \quad \mathsf A_{ij}=\mathbf1_{\{i\sim j\}} .
        \quad}                                                       \tag{1}
$$
可在每个有限周期盒使用，也可取体极限。更一般地，在有限图每点度数有界即可，常数还可依赖度数。允许将两个绝对值导数分别改成所有点场导数绝对值之和、所有单键导数绝对值之和。特别地，$\tau$ 在 $(\beta,h)$ 的正象限局部 Lipschitz，在任一局部 Lipschitz 曲线 $t\mapsto(\beta(t),h(t))$ 上有
$$
   \boxed{\qquad
      \left|\frac d{dt}\tau(\beta(t),h(t))\right|
        \le \frac{C w}{h}\big(|\dot\beta|+|\dot h|\big)
                  \qquad\text{几乎处处}.
        \qquad}                                                       \tag{2}
$$
若所用场强允许超过一，常数可依赖其上界。与[直接用有号三点式的估计](holder.md)相比，这里在固定正场改善了连续性指数，还允许温度同时改变。常数在撤场时会损失 $1/h$，没有因此改善严格零场的温度指数。

## 局部变化的代价

给每点一份参数 $0\le p_i\le1$，把作用里的每个 $s_i$ 都换成 $p_i s_i$。写 $Z(p)$ 为配分，$K^p_{ij}=\langle Y_iY_j\rangle_p$ 仍用单位自旋。对于边、点的局部自旋单项式 $A,B$，各至多为两个不同位置的一次分量之积，有
$$
      |\operatorname{Cov}_p(A,B)|
             \le C_N\sum_{i\in\operatorname{supp}A,\,
                          j\in\operatorname{supp}B}K^p_{ij}.
                                                                    \tag{3}
$$
事实上单点的每个一次分量都可写为 $c_N\int u_a e^{u\cdot s_i}d\sigma(u)$，由旋转对称性及沿 $s_i$ 的严格正分量即得，$d\sigma$ 是单位球面均匀概率。对两组指数的协方差，先看两组外场相应的对数配分混合差。两组场分别从零线性加到给定值，混合导数按[任意实场协方差 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)用带标记路的权控制。每个中间场的附加场范数总和至多四，所以每条标记路及其参数给定后的余配分、原配分均在起值的 $e^{\pm4}$ 倍内，用[实场下的余配分](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)。起值的标记路权恰为 $K^p_{ij}$，因 $Y$ 轴空着。混合差有界，取指数再积分即得 (3)。两组位置允许重叠。

取任意方向
$$
     D=\sum_i b_i\partial_{h_i}+\sum_e a_e\partial_{\beta_e},
              \qquad |a_e|,|b_i|\le1 ,
$$
原图在 $\beta_e=\beta,h_i=h$ 处求导。变 $p_z$ 的读数只涉及 $z$ 和邻点，系数有界。$D$ 的读数在点 $j$ 带 $p_j$，在边 $ij$ 带 $p_i p_j$。故由 (3) 和共同旋转恒等式
$$
         h\sum_j p_j K^p_{ij}=\langle X_i\rangle_p\le1
$$
有 $|D\partial_{p_z}\log Z(p)|\le C/h$，包括对作用直接取混合导数留下的有限项。逐点积分得
$$
        \left|D\log\frac{Z(p)}{Z(\mathbf1)}\right|
                          \le\frac Ch\sum_z (1-p_z^2).
                                                                    \tag{4}
$$
这一步没有比较削弱前后的二点大小。

## 两个指定端点

在未削弱图上，按[带削弱参数的路](../../../ising-to-o-n/work/continuity/noisy-path.md#一条带削弱参数的路)抽从 $u$ 到 $v$ 的横向配对路 $\gamma$。以 $d\mu_{uv}=dw(\gamma) Z(p)/Z(\mathbf1)$ 记其连同削弱参数的权，质量为 $G_{uv}$，路长为 $k(\gamma)$。$W(ui\mid vj)$ 表示四条带标号横腿按指定方式相连的归一配对权。由[有号横向检验 (3)](holder.md#场腿的三角形)对全部 $N\ge2$ 均有
$$
           W(uf\mid vf)\le G(u,f)G(v,f)
$$
其中 $f$ 为任意实点权。因而
$$
 \begin{aligned}
      \int(1-p_i^2)d\mu_{uv}
                  &=2W(ui\mid vi)\le 2G_{ui}G_{vi},\\
      \int k(\gamma)d\mu_{uv}
                  &=\beta\sum_{\{i,j\}}
                         [W(ui\mid vj)+W(uj\mid vi)]\\
                  &\le 2\beta\sum_{\{i,j\}}
                             [G_{ui}G_{vj}+G_{uj}G_{vi}].
 \end{aligned}                                                       \tag{5}
$$
首式同[同点访问标记 (3)](../../../ising-to-o-n/work/xy-cft/arm/pairing.md#一枚访问点)。具体地，在完整配对图的点 $i$ 共有 $n$ 对，指定路经过 $l$ 对。两新腿按指定方式切开其中一对，代价为 $l/(N+2n)$。抽路参数平方的条件均值为
$\prod_{a=0}^{l-1}(N+2n-2a-2)/(N+2n-2a)=(N+2n-2l)/(N+2n)$，故恒等式保留。第二式选路径上一个边副本，移走并按路的方向在其两端放两枚标号，接回恰好恢复所选副本，边阶乘与标号数相消。最后对 $f=t\delta_i+\delta_j,\ t>0$ 应用有号检验，舍去左侧两平方项，除以 $t$ 取最小值，交叉上界中多出的 $2\sqrt{G_{ui}G_{vi}G_{uj}G_{vj}}$ 可由另外两项之和控制。

抽路步权只经各边耦合变动，故 $|D\log dw|\le k(\gamma)/\beta$。结合 (4)、(5) 得 (1)。可先按有限配对图逐项微分，绝对收敛由有限点、有限型的指数级数保证。

## 只用最慢的谱重

固定正参数紧集，[正场指数尾](../../../ising-to-o-n/work/ising-ii/positive.md#加权旋转)和 (3) 保证 (1) 中各局部读数、对真实齐次参数的一阶导数均有体极限，因为按插入点求和有一致的可和尾。记
$$
                 f_l=\sum_y G_{0,(l,y)} .
$$
由 (1)，沿所给曲线对 $l\ge1$ 有
$$
       \frac1l\left|\frac d{dt}\log f_l\right|
       \le \frac{C(|\dot\beta|+|\dot h|)}h
             \sum_{d=-1}^1
                \frac{\sum_{j\in\mathbb Z} f_j f_{l+d-j}}{l f_l}.
                                                                    \tag{6}
$$
固定 $d$，右侧相应分式沿 $l\to\infty$ 趋于 $w e^{-d\tau}$。确实 $e^{|j|\tau} f_j$ 在 $w$ 与 $f_0$ 之间，且当 $|j|\to\infty$ 时趋于 $w$，见[端点原子 (1)](pole.md#结论)。区间 $[0,l+d]$ 内用 Cesàro 平均，区间外有几何尾。这些分式在正参数紧集上一致有界，因为 $w$ 一致离零，$f_0,\tau,1/\tau$ 一致有界。先对线段积分得 $-l^{-1}\log f_l$ 的一致局部 Lipschitz 界，故极限 $\tau$ 也满足。再在任一曲线的任一紧子段上积分，右端用控制收敛，得 (2)。这里 $w$ 为可测函数，逐点取层和极限即得，无须原子谱重连续。
