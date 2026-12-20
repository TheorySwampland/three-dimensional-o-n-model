# 低温协方差与转移电流路径平方和

固定整数 $N=d+1\ge2$，取无割点的有限连通图 $(V,E)$，至少三个顶点，正电导 $J=(J_g)_{g\in E}$。各点独立均匀单位球面先验，零场，作用为
$$
                 t^{-1}\sum_{g=ij\in E} J_g C_g,\qquad C_g=s_i\cdot s_j .
$$
以下的边可以只是测量点对，不一定在 $E$。称 $E$ 中的边为实际边。给每条边任取方向，同一字母 $e=pq$ 也表示向量 $\mathbf e_p-\mathbf e_q$。写 $\mathcal L=\sum_{g\in E}J_g gg^{\mathsf T}$，令
$$
                   T^0(e,f)=e^{\mathsf T}\mathcal L^+ f .
$$
这是未乘电导的转移电流，即在 $e$ 两端通单位电流时 $f$ 的电势差。上标 $+$ 在常数的正交补上取逆，在常数上置零。

## 定理

对任意两条非自环测量边 $e,f$，令
$$
 \mathcal P_t(e,f)
   =\sum_{e=g_0,\ldots,g_{m+1}=f}
        t^m \prod_{i=0}^m T^0(g_i,g_{i+1})^2 .                        \tag{1}
$$
其中中间的 $m$ 条边互异，全部取自 $E$，且不同于首末边。包括 $m=0$ 的直接项。若 $e=f$，只用直接项。

任取正电导空间内的紧集 $\mathcal K$，存在 $c,C,t_0>0$，使得对所有 $J\in\mathcal K$、所有 $0<t<t_0$ 及上述全部点对，
$$
 \boxed{\quad c\,t^2 \mathcal P_t(e,f)
       \le \operatorname{Cov}(C_e,C_f)
       \le C\,t^2 \mathcal P_t(e,f).\quad}                            \tag{2}
$$
常数可依赖图、$\mathcal K$ 和 $N$。特别是无论正电导以何种方式接近多重电流抵消，两键协方差在这个温区都严格为正。对一般有限图的两条**实际边**，沿割点分块后，分属不同块者恒独立，同一非平凡块者适用 (2)，单独的桥边方差也有直接项的量级。

固定 $J$ 时，(2) 的首个幂次可由[等势区递推](cold-step.md#首个幂次恰为转移电流图距离加一)得到。[前三个距离的统一界](cold-uniform.md)只需显式计算三阶修正。这里不预设任何距离限制，证明也不用更高阶展开的逐项符号。核心是对二点取对数后作两点差，再给所有实际电导增加量级 $\sqrt t$ 的形式扰动。这样一阶导数至多损失半个 $t$ 的幂次，还可识别恰好有此损失时的系数。

## 精确差分方程

记 $g_{ij}=\langle C_{ij}\rangle$，暂取任意根点 $a$，设
$$
       A_{ij}=\frac1{dt}\log\frac{g_{ij}}{g_{ia}g_{ja}},\quad
       T(e,l)=e^{\mathsf T}A l,\quad
       V_f(e,l)=-\partial_f T(e,l),\qquad \partial_f=\partial_{J_f}.
$$
若 $f$ 不在图内，用额外耦合在零处求导。对零和列使用双线性延拓，$T,V_f$ 与根点无关。因 $g_{ii}=1$，
$$
     g_e=\exp[-dt T(e,e)/2],\qquad
      \operatorname{Cov}(C_e,C_f)=\frac{d t^2}2\, g_e V_f(e,e).         \tag{3}
$$
二点严格正，这可直接沿正边路径作幂级数展开看到。

在点 $i$ 用球面梯度 $\nabla_i C_{ij}=s_j-C_{ij}s_i$ 作分部，先取 $i\ne j$。由 $\Delta_i C_{ij}=-d C_{ij}$，有
$$
       dt\, g_{ij}=\sum_{k}J_{ik}
                      (g_{kj}-\langle C_{ik} C_{ij}\rangle).
$$
若 $i=j$，右边恒零。除以 $dt\,g_{ij}$，并以 $g=i-k$ 简记有向边 $\mathbf e_i-\mathbf e_k$，得到
$$
 \mathbf1_{i\ne j}=
       \sum_{g=i-k} J_g
          \left[g_{ik}\,\frac{\exp(dt T(g,i-j))-1}{dt}
                            -\frac t2 V_g(i-j,i-j)\right].           \tag{4}
$$
确实 $g_{kj}/g_{ij}=g_{ik}\exp(dt T(g,i-j))$，协方差余项按 (3) 代入。

令 $l=r-s$。以 $\bar l=(\mathbf e_r+\mathbf e_s)/2$ 表示中点列，$\bar g$ 同理。顶点单独写在向量位置时表示单位列。置
$$
 \begin{aligned}
 B(g,l)&=\frac1t
   \left[e^{dt T(g,\bar g-\bar l)}
     \operatorname{sinhc}\left(\tfrac{dt}2 T(g,l)\right)-1\right],
                     &\operatorname{sinhc}x&=\sinh(x)/x,\\
 R(i,g,l)&=V_g(i-\bar l,l)-B(g,l)T(g,l).
 \end{aligned}
$$
零点按连续延拓。$B$ 依赖 $g$ 的方向。取 (4) 的 $j=s$ 式减去 $j=r$ 式，左边为 $l_i$，右边为
$$
                \sum_{g=i-k}J_g\left[T(g,l)-t R(i,g,l)\right].
$$
这里用了 $T(g,i-\bar l)-T(g,g)/2=T(g,\bar g-\bar l)$。给任意 $e$ 取电势 $h$ 满足 $\mathcal L h=e$，按 $h_i$ 加权后求和，得到
$$
                 T(e,l)=T^0(e,l)+t\sum_{g=i-k}^{\to}
                                     J_g h_i R(i,g,l).                \tag{5}
$$
箭头表示每条实际边计两个方向。等式允许任意加法常数，下文在不同用途分别选取这个常数。

在 (5) 对 $J_f$ 作负导数。取根点 $a$，令 $h_i=T^0(e,i-a)$。因
$\partial_f h_i=-T^0(e,f)T^0(f,i-a)$，且 $\partial_f V_g=\partial_g V_f$，再用 (5) 合并两项，得到
$$
 \begin{aligned}
 V_f(e,l)={}&T^0(e,f)T(f,l)
         -t\sum_{g=\pm f}^{\to}h_i R(i,g,l)\\
     &+t\sum_{g=i-k}^{\to}J_g h_i
         \left[-\partial_g V_f(i-\bar l,l)
           +(\partial_f B(g,l))T(g,l)-B(g,l)V_f(g,l)\right].
 \end{aligned}                                                        \tag{6}
$$
首行的和只取 $f$ 两个方向，$i$ 是相应起点，$f$ 原来不在图上时也保留此项。最后一行只需对实际边作导数 $\partial_g$。还要用到
$$
   \partial_f B(g,l)
       =-(d+O(t))V_f(g,\bar g-\bar l)+O(t)V_f(g,l),                  \tag{7}
$$
其中两处系数由直接微分 $B$ 得到。

低温时各式可作关于 $t$ 的展开，系数为电导的有理函数，零阶 $T=T^0$。具体地，固定一点为北极，用[北极高斯展开](cold-step.md#坐标和条件展开)。各阶系数为固定点后的高斯多项式矩的组合，故为有理函数。零阶高斯给 $1-g_e=dt T^0(e,e)/2+O(t^2)$。所有有限阶余项在正电导紧集上一致，也允许先对任何有限个耦合取有限次导数。后者可把导数移到积分内，按需要多展开若干阶，或直接对缩放后的光滑振幅求导。对额外边在零处求导也一样，因为原正边连通，充分小的附加实扰动不破坏固定一点后的非退化极小点及远处能隙。

## 阶的约定

为处理电导与温度一起变化，任取序列 $\epsilon=\sqrt t\downarrow0$，$J\in\mathcal K$，先取子列使电导收敛。下文只须沿更小子列证明 (2) 有正的有限比较常数。这样已经足够，因为若 (2) 不成立，可先选定一对 $e,f$ 及比值趋于零、负值或无穷的反例列。

再取子列，使 $\epsilon,J$ 的每个有理系数多项式要么恒零，要么最终非零，且任意两条最终非零的这种数列的绝对值之比在扩充半轴有极限。只需可数次抽取及对角化。对其有理函数使用加法记号的阶 $\nu$，即
$$
 \nu X\ge\nu Y\ \Longleftrightarrow\ |X|=O(|Y|),\qquad
 \nu X>\nu Y\ \Longleftrightarrow\ |X|=o(|Y|)\quad(Y\ne0).
$$
$\nu 0=\infty$，非零常数阶为 $0$，$\nu\epsilon$ 记作 $1$。阶按乘法相加，求和时至少为各项的最小值。这些规则就是按绝对值之比有正有限极限作等价类，再把乘法写成加法。无需假设所有阶都是实幂。对 $X,Y$ 写
$X\equiv_\lambda Y$ 表示 $\nu(X-Y)>\lambda$。

给每条实际边加一个独立形式变量 $z_g$，将各个有理函数中的电导换成
$$
                            \widehat J_g=J_g+\epsilon z_g .
$$
对 $z$ 的多项式，阶定义为系数阶的最小值，对商取阶之差。此定义与乘法相容。事实上把每个多项式除以一个阶最小的系数，沿子列令所有归一系数收敛，所得非零多项式的乘积仍非零。取子列时可一开始就要求所有有理函数之比的符号也有极限。因而对实际边有
$$
                   \nu(\partial_g X)\ge \nu X-1,                       \tag{8}
$$
因为在代入后 $\partial_g=\epsilon^{-1}\partial_{z_g}$。后文以 $T^0,T,V,B,h$ 表示代入后的量，省去电导上的帽号。低温级数只须逐个保留至 $t^{2|E|+6}$，因而全是这里允许的有理函数。等式 (5)–(7) 在后面所用的全部阶均成立。各次系数的分母只用非零常数及接地 Laplace 行列式，其在 $z=0$ 的阶为零，故最后把形式变量置零不会降低阶。

## 路径的阶和电势的阶

以下只在定义路径权时用未扰动电导，记
$$
       b(e,l)=\nu T^0(e,l)\big|_{\text{未扰动}},\qquad
       \delta(e,l)=\min_{(1)\text{ 中的路径}}
              \left[m+\sum_{i=0}^m b(g_i,g_{i+1})\right].
$$
对零列约定相应的 $\delta=\infty$。其余边对都有 $0\le\delta(e,l)\le |E|$。事实上，任何有共同端点的两个非零点对，其极限转移电流均非零。通电点对的两端为电势唯一最大和唯一最小点，因为去掉任一端仍连通，可用调和最大值原理。沿原图中连接两条测量边的相邻边链即得有界代价。最短路径讨论中允许先使用重复边，每去掉一次重复会严格降低代价。因此对实际边 $g$ 总有
$$
                 \delta(e,l)\le\delta(e,g)+1+\delta(g,l).           \tag{9}
$$

**扰动恰好实现这个阶。** 对任意两条边有
$$
                         \nu T^0(e,l)=\delta(e,l).                    \tag{10}
$$
将接地逆矩阵按 $\epsilon z_g$ 作 Neumann 展开，取一串中间边 $g_1,\ldots,g_m$ 的贡献为
$$
         (-\epsilon)^m z_{g_1}\cdots z_{g_m}
                         \prod_{i=0}^m T^0_{\rm 未扰动}(g_i,g_{i+1}).
$$
只展开至 $m=|E|$，余项阶至少为 $|E|+1$。每串代价至少为 $\delta(e,l)$。同一组中间边不可能有两种次序同时达到最小值。把每一跳代价改写为 $1+b$，只比原代价多一。最短路径的各前缀也是最短的，因可用更短前缀替换并去掉重复。于是在最短路径上，每条中间边距起点的代价严格递增，次序唯一。因此任一最短路径给出的单项式有唯一最低阶贡献，不能相消，证得 (10)。若 $e=l$，直接项已有阶零。由 (10) 和双线性，固定 $f$ 时记 $\delta_e=\delta(e,f)$，则
$$
                 \delta_{i-j}\ge\min(\delta_{i-k},\delta_{k-j}).      \tag{11}
$$

**电势比较。** 固定 $e=p-q,\ f=a-b$，取
$h_i=T^0(e,i-a)$，$\gamma_i=\nu h_i$。对任意实际边 $g=i-k$ 有
$$
       \gamma_i+\delta_g\ge\delta_e-1,\qquad
       \gamma_i+\delta_{i-p}\ge\delta_e-1,\qquad
       \gamma_i+\delta_{k-p}\ge\delta_e-1 .                            \tag{12}
$$
可把 $p$ 换成 $q$。

取 $u_i=T^0(f,i-p)$。由离散乘积公式，
$$
  \mathcal L(hu)_i=h_i f_i+u_i e_i
                    -\sum_{g=i-k}J_g(h_i-h_k)(u_i-u_k).
$$
前两项的阶至少为 $\delta_e$，因为 $h_a=u_p=0$，另两个源端值等于正负 $T^0(e,f)$。最后各项由 (9)、(10) 有阶至少 $\delta_e-1$。又 $(hu)_p=0$，用接地逆矩阵得 $\nu(h_i u_i)\ge\delta_e-1$。若 (12) 第一式不成立，由
$\nu(h_i-h_k)=\delta(e,g)\ge\delta_e-1-\delta_g$ 得
$\gamma_i=\gamma_k<\delta_e-1-\delta_g$。因而 $u_i,u_k$ 的阶都严格大于 $\delta_g$，与 $\nu(u_i-u_k)=\delta_g$ 矛盾。

为证第二式，取 $\gamma_i<\infty$。可以将 $z$ 固定为一组一般位置的有界实数，使有限个用到的电势和转移电流的阶保持不变。只须避开相应归一首项多项式的零集。扰动后的电导仍为正。从 $i$ 沿 $|h|$ 不减的路径走到 $p$ 或 $q$。这样的路径存在，因为在区内的等势平台可走到一个严格更高绝对值的邻点，除非平台已含源点，这由调和性得出。路径可以简单化，取子列后固定。其上每条边的 $\delta_g$ 由已证的第一式至少为 $\delta_e-1-\gamma_i$。连续用 (11)，必要时再接上 $e$，得到第二式。第三式由前两式与 (11) 立即得到。

特别地，令
$$
     \eta_g(p)=\min\{\delta_g,\delta_{i-p},\delta_{k-p}\}.
$$
则
$$
                    \delta(e,g)+\eta_g(p)\ge\delta_e-1               \tag{13}
$$
对所有以 $p$ 为端点的 $e$ 成立，因为
$\delta(e,g)\ge\min(\gamma_i,\gamma_k)$。这些估计对任意指定的 $f$ 同时使用。

## 主项和导数规则

下列四组比较同时成立。$e,l,f$ 为任意点对，$\delta_e,\delta_l$ 总以 $f$ 为目标，$g$ 为实际边。

* 转移量的误差满足
$$
                 \nu(T(e,l)-T^0(e,l))\ge\delta(e,l)+1 .              \tag{14}
$$
* 对任意两条边，先有
$$
      \nu V_f(e,l)\ge\max(\delta_e,\delta_l).
      \quad\text{若两边有公共端点，则}\quad
      \nu V_f(e,l)\ge\delta_e+\delta_l .                              \tag{15}
$$
* 在有公共端点 $p$ 时，写
$$
 W_g(p)=V_f(g,g)+(d-1)
          \big[V_f(i-p,i-p)+V_f(k-p,k-p)\big],\qquad g=i-k .
$$
则有主项公式
$$
 \boxed{\quad V_f(e,l)\equiv_{\delta_e+\delta_l}
         T^0(e,f)T^0(l,f)
        +\frac t2\sum_{g\in E}J_g T^0(e,g)T^0(l,g)\,W_g(p) .\quad}     \tag{16}
$$
和中无向边只计一次。在 $e=l$ 时，$p$ 可取两端中任何一个。
* 仍取 $e,l$ 有公共端点。实际边微分有规则
$$
 \begin{aligned}
  \partial_g V_f(e,l)&\equiv_{\delta_e+\delta_l-1}0
                   &&(\delta_g\ge\max(\delta_e,\delta_l)),\\
  \partial_g V_f(e,l)&\equiv_{\delta_e+\delta_l-1}
                             -T^0(l,g)V_f(e,g)
                   &&(\delta_g\ge\delta_e,\ g\text{ 与 }e\text{ 共端点}).
 \end{aligned}                                                       \tag{17}
$$

以下按精度归纳。假设 (14)–(16) 在允许加上阶至少为 $m$ 的误差时成立，(17) 在允许加上阶至少为 $m-1$ 的误差时成立。$m=0$ 显然，因为所有量均有界。下一步先证 (14)，再证 (15)、(16)，最后微分 (16) 得到 (17)。每步提高一个单位。为简洁，以下按各式所标的阶作比较，同时跟踪额外误差。凡 (5)、(6) 右边乘有 $t$ 的项，使用上一步的式子至多损失一次微分，即至多一个单位，故传入的额外误差均有阶至少 $m+1$。微分本步的 (16) 得到的额外误差有阶至少 $m$。再用旧的 (17) 时只在乘有 $t$ 的项中使用。如此迭代到 $m=2|E|+4$ 即超过所有需要的阶。下文中的零列项均按零直接略去。

### 转移量和响应的阶

在 (5) 取 $h$ 在 $l$ 的一端为零。由 (14)、(15) 的归纳假设，
$R(i,g,l)$ 的阶至少为 $\delta(g,l)$，因为第一项的目标边是 $g$。把 (12) 的目标边换成 $l$，得每项
$$
        \nu(t h_i R(i,g,l))\ge 2+\gamma_i+\delta(g,l)
                                                 \ge1+\delta(e,l).
$$
这证明新的 (14)。

在 (6) 取 $h_a=0$，$a$ 为 $f$ 的一端。由对称性可取
$\delta_e\le\delta_l$。首行第一项由刚证的 (14) 等于 $T^0(e,f)T^0(f,l)$ 加阶至少为 $\delta_e+\delta_l+1$ 的量。首行第二项中 $h_i$ 在 $f$ 端点的阶至少为 $\delta_e$，而 $R(i,g,l)$ 在 $g=\pm f$ 时有阶至少 $\delta_l$。故这一项的阶至少为 $\delta_e+\delta_l+2$。

对末行，按旧的 (15) 及 (8)，中括号内首项有阶至少 $\delta_l-1$，末项至少 $\delta_l$。中间一项据 (7) 有阶至少
$\delta_g+\delta(g,l)\ge\delta_l-1$。因此无论 $e,l$ 是否有公共端点，得到新 (15) 首个比较。

现假定它们有公共端点 $p$。固定末行起点为 $i$ 的一项 $g=i-k$，令
$$
                           \lambda=\delta_e-1-\gamma_i .
$$
若 $h_i=0$，跳过此项。由 (12)，有 $\delta_g,\delta_{i-p},\delta_{k-p}\ge\lambda$。由 (11)，把 $p$ 换成 $l$ 的另一端也成立。于是
$$
 \begin{aligned}
   \nu V_f(i-\bar l,l)&\ge\lambda+\delta_l,\\
   \nu V_f(g,l)&\ge\lambda+\delta_l,\\
   \nu V_f(g,\bar g-\bar l)&\ge\lambda+\delta_g .
 \end{aligned}                                                       \tag{18}
$$
第一行把 $i-\bar l$ 写成 $i$ 到 $l$ 两端的两条边的平均，分别用共端点比较。第二行把 $g$ 写成 $(i-p)-(k-p)$。第三行把 $\bar g-\bar l$ 写成 $g$ 的两端到 $l$ 的两端的四条边的平均。由此结合 (7)–(9)，末行每项的阶至少为
$$
                        2+\gamma_i+\lambda+\delta_l-1
                                         =\delta_e+\delta_l.
$$
这证明新 (15) 的后一个比较。

### 主项的离散分部

继续用同一取向和 $\lambda$。首项里的导数满足
$$
  -\partial_g V_f(i-\bar l,l)\equiv_{\lambda+\delta_l-1}
                                T^0(l,g)V_f(i-\bar l,g).              \tag{19}
$$
确实取 $r$ 为 $l$ 任一端点，记 $u=i-r$。若 $\delta_u=\lambda$，则 $\delta_g\ge\delta_u$ 且 $g$ 与 $u$ 共点 $i$，按旧 (17) 第二行即得相应比较。若 $\delta_u>\lambda$，则两侧均有严格更高的阶，左侧用 (8)、(15)，右侧用
$\delta(l,g)+\delta_g+\delta_u\ge\delta_l-1+\delta_u$。取两端平均得到 (19)。

由 (18)、(19)、(7)，(6) 末行中括号在阶 $\lambda+\delta_l-1$ 上仅须保留
$$
 T^0(l,g)
        \left[V_f(i-\bar l,g)-d\,V_f(g,\bar g-\bar l)\right].
$$
记 $U_i=V_f(i-\bar l,i-\bar l)$。合并 $g=i-k$ 两种方向，并用
$V_f(g,\bar g-\bar l)=(U_i-U_k)/2$，(6) 末行在当前所求阶上等于
$$
 \frac t2\sum_{g\in E} J_g T^0(l,g)
   \left[(h_i-h_k)V_f(g,g)-(d-1)(h_i+h_k)(U_i-U_k)\right].           \tag{20}
$$
现在使用
$$
       (h_i+h_k)(U_i-U_k)=
                2(h_iU_i-h_kU_k)-(h_i-h_k)(U_i+U_k)
$$
和电势的分部公式
$$
  \sum_{g\in E}J_g T^0(l,g)(h_iU_i-h_kU_k)
      =\sum_i l_i h_i U_i
      =\tfrac14 T^0(e,l) V_f(l,l).
$$
最后一步用 $U_i=V_f(l,l)/4$ 在 $l$ 两端成立。此项乘 $t$ 后阶至少为 $2+2\delta_l$，严格超出所求阶。故 (20) 只留下
$$
       \frac t2\sum_{g\in E}J_g T^0(l,g)T^0(e,g)
                         [V_f(g,g)+(d-1)(U_i+U_k)].
$$
最后可将 $U_i$ 换成 $V_f(i-p,i-p)$，两者之差的阶至少为
$\min(\delta_{i-p}+\delta_l,2\delta_l)$。对第一项用
$\delta(e,g)+\delta_{i-p}\ge\delta_e-1$，对第二项用 $\delta_l\ge\delta_e$，再乘上 $t T^0(l,g)T^0(e,g)$ 后都严格超阶。$k$ 项同理。合并 (6) 首行即得 (16)。

### 对实际边微分

证明 (17)。此节实际微分边为 $g$，将 (16) 的求和边另记作 $b=i-k$。仍设 $e,l$ 共点 $p$，现不再要求 $\delta_e,\delta_l$ 的次序。先说明何时微分不会损失一个单位。

若 $\delta_g\ge\delta_e$，则
$$
           \delta(e,g)+\delta(g,b)+\eta_b(p)\ge\delta_e-1.            \tag{21}
$$
对 $\eta_b(p)$ 中的 $\delta_b$ 用 (9)。对 $\delta_{i-p}$，取 $g$ 的任一端点 $x$，由 (13) 有
$$
   \delta_{x-p}\ge\delta_e-1-\delta(e,g),\qquad
   \delta_{i-x}\ge\delta_g-1-\delta(g,b).
$$
用 (11) 便得到 (21)，$k$ 同理。因此 (16) 中的 $T^0(e,b)$ 换成其导数
$-T^0(e,g)T^0(g,b)$ 后，该求和项仍有阶至少 $\delta_e+\delta_l$，因为
$$
    2+\delta(e,g)+\delta(g,b)+\delta(l,b)+2\eta_b(p)
                                              \ge\delta_e+\delta_l
$$
由 (21) 及 (13) 得到。导数落在 $T^0(e,f)$ 时也不损失一个单位，因为 $\delta_g\ge\delta_e$。落在 $J_b$ 上同样无损失。

考虑导数落在 $W_b(p)$ 上。它由若干 $V_f(v,v)$ 的项相加，$v$ 取 $b,i-p,k-p$。由 (13)，未微分的每项的阶至少为
$$
             2+\delta(e,b)+\delta(l,b)+2\delta_v
                                              \ge\delta_e+\delta_l .
$$
若上式严格，(8) 就保证导数后仍严格高于 $\delta_e+\delta_l-1$。若等号成立，则 $\delta_v=\delta_e-1-\delta(e,b)<\delta_e$，故旧 (17) 第一行给出 $\nu(\partial_g V_f(v,v))>2\delta_v-1$，结果仍然严格高于所求阶。

若 $\delta_g\ge\max(\delta_e,\delta_l)$，上述证明也适用于 $l$，所以 (16) 微分后得到新 (17) 第一行。以下只须设 $\delta_g\ge\delta_e$ 且 $g,e$ 共点 $p'$。微分 $l$ 所在的两处 $T^0$ 得
$$
 -T^0(l,g)
   \left[T^0(e,f)T^0(g,f)+
       \frac t2\sum_{b\in E}J_b T^0(e,b)T^0(g,b)W_b(p)\right] .        \tag{22}
$$
为用 (16) 还需把 $p$ 换成 $p'$，两者可能是 $e$ 的不同端点。

事实上 $V_f(i-p,i-p)-V_f(i-p',i-p')$ 等于
$V_f(p'-p,i-p)+V_f(p'-p,i-p')$。两项分别有阶至少
$\delta_e+\delta_{i-p}$ 和 $\delta_e+\delta_{i-p'}$。对第一项用
$$
      \delta(l,g)+\delta(g,b)+\delta_{i-p}
          \ge \delta(l,b)-1+\delta_{i-p}\ge\delta_l-2 ,
$$
对第二项用
$$
      \delta(l,g)+\delta(g,b)+\delta_{i-p'}
          \ge\delta(l,g)+\delta_g-1\ge\delta_l-2 .
$$
这是 (9)、(13) 的两次使用。因还有 $t$，(22) 中这种替换的总误差有阶至少 $\delta_e+\delta_l$，$k$ 也是一样。于是可将 (22) 中括号换成 $V_f(e,g)$，因为
$\delta(l,g)+\delta_e+\delta_g\ge\delta_e+\delta_l-1$。用本步刚证的 (16) 时，额外误差至少有阶 $m+1$，在此足够。这样得到新 (17) 第二行，完成精度归纳。

## 正首项与统一常数

把形式变量 $z$ 全部置零。由 (15)，$V_f(e,e)$ 的阶至少为 $2\delta_e$。断言恰为此阶且沿所取子列最终为正。按 $\delta_e$ 从小到大归纳，用 (16) 的 $l=e$ 公式
$$
 \begin{aligned}
 V_f(e,e)\equiv_{2\delta_e}{}&T^0(e,f)^2\\
 &+\frac t2\sum_{g=i-k\in E} J_g T^0(e,g)^2
          \left[V_f(g,g)+(d-1)\big(V_f(i-p,i-p)+V_f(k-p,k-p)\big)\right].
 \end{aligned}                                                       \tag{23}
$$
能够贡献的每个 $V_f(v,v)$ 必满足 $\delta_v\le\delta_e-1$。由归纳假设及 $d\ge1$，全部这种贡献非负。若直接项恰有阶 $2\delta_e$，已经严格为正。否则，取一条达到 (1) 最小代价的路径，它的首个中间边 $g$ 满足
$$
                       1+b(e,g)+\delta_g=\delta_e .
$$
这样 $V_f(g,g)$ 项便有严格正的首项。这证明断言。截断外的余项一致为更高阶，故原协方差按 (3) 为正，且与 (1) 右边乘 $t^2$ 有同一阶。所有结论都是沿任意序列抽取子列所得，遂证 (2)。

式 (23) 给出沿着接近抵消的序列逐层计算首项的规则。对于 $d=1$ 只剩转移电流本身的平方。更高分量增加的两项也为正方向，但它们涉及一条实际边的端点和测量端点之间的响应，未必能只用相邻实际边预测首项常数。证明使用固定图、正电导紧集上的统一接地逆界及固定阶展开。它没有给出图大小无关的低温范围，也没有处理趋向零或无穷的电导比。
