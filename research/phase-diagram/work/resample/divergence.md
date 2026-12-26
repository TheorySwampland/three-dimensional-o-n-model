# 两块圆周的散度分配和空向量转动

研究推导，待复核。沿用[两块分量的揭示](../fieldpower/reveal.md)。本页只取四轴版本，即 $N\ge4$。场强 $0<h\le1$，场方向为 $(X+Z)/\sqrt2$，令 $H=h/\sqrt2$，三维齐次偶周期图体积 $V$。记
$$
 z_i=X_i+\mathrm iY_i,\qquad w_i=Z_i+\mathrm iW_i,\qquad
 a_i=|z_i|^2,\quad b_i=|w_i|^2=d_i^2-a_i.
$$
先给定四轴以外的全部分量，故 $d$ 已固定。给定 $a$ 后两块角度独立，耦合为原键 $J_{ij}$ 乘各块的两端半径，场为 $H$ 乘该块半径。记 $\langle\ \rangle_a$ 为此条件期望，
$$
  x_i=\langle z_i\rangle_a,\quad y_i=\langle w_i\rangle_a,\qquad
  f=\sum_i x_i,\quad g=\sum_i y_i,\quad F=f-g,\quad p_i=2x_i y_i .
$$
除非另说，$\mathbb E$ 包括最初给定的全部资料。以下各 $\partial_i$ 都是 $d$ 不动时对 $a_i$ 的导数。

## 实散度的二次型

条件半径密度 $\lambda$ 正比于两张角图的配分之积，先验在各个 $[0,d_i^2]$ 上均匀。取 $[0,1]$ 值光滑表 $\alpha_i(a)$，允许依赖 $d$，写
$$
    D(\alpha)=-\lambda^{-1}\sum_i\partial_i(\lambda p_i\alpha_i).
$$
端点处 $p_i=0$，因而 $\mathbb E[D(\alpha)B]=\mathbb E\sum_i p_i\alpha_i\partial_iB$。特别
$$
 \begin{aligned}
   -\lambda^{-1}\partial_i(\lambda p_i)
     &=H(x_i-y_i)+\sum_j J_{ij}(x_i y_j-y_i x_j),\\
   D(\mathbf1)&=H F .
 \end{aligned}                                                       \tag{1}
$$
这也是下文空向量转动 (7) 的条件均值。记 $M$ 为沿场方向的每点磁化，则
$$
 \boxed{\begin{aligned}
  \frac{Vh}4(M-h M')={}&
     H\mathbb E\sum_i p_i\big[(1-\alpha_i)\partial_i f
                                              -\alpha_i\partial_i g\big]\\
      &-\mathbb E[D(\alpha)D(\mathbf1-\alpha)]
                       -\operatorname{Var}(H f-D(\alpha)).
 \end{aligned}}                                                      \tag{2}
$$
确实左侧是 $H^2\operatorname{Cov}(f,-g)$，见[两个方向的全协方差](../fieldpower/reveal.md#同一处更新的两份读数)。由 (1)，$H f-D(\alpha)=H g+D(\mathbf1-\alpha)$。展开右端方差并对两张散度表分部即证。

还有完全实的对称形式。置
$$
 \begin{aligned}
  R_{ij}&=\partial_jp_i\,\partial_i p_j-p_i p_j\partial_{ij}\log\lambda,\\
  \mathcal E(\alpha)&=\sum_{ij}\left[
     -\tfrac12 R_{ij}(\alpha_i-\alpha_j)^2
     -2p_i\,\partial_i p_j(\alpha_i-\alpha_j)\partial_j\alpha_i
     +p_i p_j\,\partial_j\alpha_i\,\partial_i\alpha_j\right].
 \end{aligned}
$$
则 (2) 右侧等于
$$
   H\mathbb E\sum_i p_i[(1-\alpha_i)^2\partial_i f-\alpha_i^2\partial_i g]
         +\mathbb E\mathcal E(\alpha)-\operatorname{Var}(H f-D(\alpha)).
                                                                         \tag{3}
$$
证明时令 $v_i=p_i\alpha_i,\ u_i=p_i\gamma_i$，两次分部给
$$
  \mathbb E[D(\alpha)D(\gamma)]
      =\mathbb E\sum_{ij}[
            \partial_j v_i\,\partial_i u_j-v_i u_j\partial_{ij}\log\lambda].
$$
第二次分部在 $j$ 的边界也无剩项，因为 $v_j$ 在该边界恒零，故其切向导数也为零。由此
$\mathbb E[D(\alpha)^2-D(\alpha^2)D(\mathbf1)]=\mathbb E\mathcal E(\alpha)$。
代回 (2) 得 (3)。

## 主项可达的幂次

暂在 $i$ 处把第一张角图的半径单独换成一，记此时的一次、二次谐波为 $x_i^*,A_i^*$。在第二张角图作同样操作得 $y_i^*,B_i^*$。两次操作仅定义四个数，未用它们给其它点改权。取
$$
                \alpha_i=\frac{A_i^*}{A_i^*+B_i^*}.
$$
在正场分母严格正。此时 $\partial_i\alpha_i=0$，且
$$
 \boxed{\qquad
      H\mathbb E\sum_i p_i[(1-\alpha_i)\partial_i f-\alpha_i\partial_i g]
                   \le C V M^{10/3}.
       \qquad}                                                        \tag{4}
$$
证明如下。由[圆周局部导数及度数界 (3)–(5)](../disorder/average.md#微分后的路径传播)，
$$
         0\le H\partial_i f\le C A_i^*,\qquad
         0\le -H\partial_i g\le C B_i^* .
$$
例如对 $f$，先得未换半径时的单位角二次谐波除以 $a_i$ 的上界。该谐波的分子在半径幂级数中至少含二次，换至一后配分只变有界倍，给出此式。因而 (4) 每点至多付
$$
 C x_i^* y_i^*\sqrt{A_i^*B_i^*}
       \le C(x_i^*y_i^*)^{1/3}(A_i^*B_i^*)^{2/3}.
$$
末式用了[整数电荷比较](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)给出的 $(x_i^*)^4\le A_i^*$ 及第二块的同式。

写 $c_k$ 为沿场方向加任一正交虚轴的 $k$ 次谐波。两张表的平均满足
$$
      \mathbb E x_i^* y_i^*\le C\mathbb E x_i y_i=C c_2/2,\qquad
      \mathbb E A_i^*B_i^*\le
             C\mathbb E[\langle z_i^2\rangle_a\langle w_i^2\rangle_a]
                                                 =C c_4/4 .          \tag{5}
$$
分别在两张角图将半径从一降低至某固定正区间，给定荷一或荷二的分子均至少保留固定比例，见[固定余荷的边占用矩](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)。给定其它点全部长度资料，$a_i,b_i$ 同时在 $[1/4,1/2]$ 的概率有统一正下界，这里包括对 $i$ 处最初给定的额外分量的再平均。确实两颗星号读数都不含该点任何原长度，且单点相互作用有界。这就给出 (5) 的比较。等式用全自旋中 $z,w$ 各自为零模方的复线性型，二者的双线性内积也为零。因此在场方向以外作旋转平均，$z_i w_i,z_i^2 w_i^2$ 的全均值分别为 $c_2/2,c_4/4$。也可直接用场腿配对，每枚外腿必须走到场，投影各给 $1/\sqrt2$。由 [同号比值 (3)](../anisotropy/harmonic.md#改变场强的两个界) 有 $c_k\le M^k$，故 Hölder 得 (4)。这个步骤未要求四轴之外的半径律有格条件。

## 空向量转动

令
$$
 L_i=z_i(\partial_{Z_i}+\mathrm i\partial_{W_i})
                 -w_i(\partial_{X_i}+\mathrm i\partial_{Y_i}).
$$
它是实转动的复线性组合，球面先验下无散度，且 $L_i z_j=L_i w_j=0$，$L_i a_j=-2\mathbf1_{i=j}z_i w_i$。记 $\mathscr H$ 为含场原指数，
$$
 \begin{aligned}
   T(\alpha)&=\sum_i[\alpha_i L_i\mathscr H+L_i\alpha_i]
            =H\sum_i\alpha_i(z_i-w_i)+z^\mathsf T B w,\\
   B_{ij}&=J_{ij}(\alpha_i-\alpha_j)
                           -2\mathbf1_{i=j}\partial_i\alpha_i,\\
   U_{ij}&=\langle z_i z_j\rangle_a,\quad
   V_{ij}^\circ=\langle w_i w_j\rangle_a,\quad
   K=xx^\mathsf T-U,\quad K'=yy^\mathsf T-V^\circ .
 \end{aligned}                                                       \tag{6}
$$
这里的所有乘积都不取复共轭。分部给 $\mathbb E[T(\alpha)G]=-\mathbb E\sum_i\alpha_i L_iG$，只对半径测试就有
$$
                       \langle T(\alpha)\rangle_a=D(\alpha).        \tag{7}
$$
因 $L_i,L_j$ 对易且 $L_iL_j\mathscr H=0$，再对每处用一次分部得
$$
   \mathbb E[T(\alpha)T(\gamma)]
      =\mathbb E\sum_{ij}(L_j\alpha_i)(L_i\gamma_j)
      =4\mathbb E\sum_{ij} U_{ij}V^\circ_{ij}
                                  \partial_j\alpha_i\partial_i\gamma_j .
$$
令
$$
       \delta_i=H(1-\alpha_i)-(By)_i,\qquad
       \epsilon_i=H\alpha_i-(B^\mathsf T x)_i .
$$
有精确分解
$$
 \boxed{\begin{aligned}
  \mathbb E[D(\alpha)D(\mathbf1-\alpha)]
     ={}&-4\mathbb E\sum_{ij} U_{ij} V^\circ_{ij}
                                     \partial_j\alpha_i\partial_i\alpha_j\\
        &+\mathbb E[(H\mathbf1-\delta)^\mathsf T K\delta
                     +\epsilon^\mathsf T K'(H\mathbf1-\epsilon)]\\
        &+\mathbb E\operatorname{Tr}(B^\mathsf T K B K').
 \end{aligned}}                                                     \tag{8}
$$
确实 $T(\alpha)-D(\alpha)$ 是三个条件中心项的和，
$$
 (H\mathbf1-\delta)^\mathsf T(z-x)
           -\epsilon^\mathsf T(w-y)+(z-x)^\mathsf T B(w-y).
$$
$T(\mathbf1-\alpha)-D(\mathbf1-\alpha)$ 相应三项把两个线性系数换为 $\delta,-(H\mathbf1-\epsilon)$，矩阵换为 $-B$。由条件独立，乘积只保留同一类的贡献，代入即得 (8)。

两矩阵 $K,K'$ 均逐项非负且半正定。第一点用圆周同号比较。第二点用[两荷源的齐次稳定逼近](../anisotropy/harmonic.md#改变场强的两个界)，固定反号源，$K$ 是对正荷源所取对数配分的负 Hessian，再乘回各半径。对每个齐次实稳定逼近多项式 $P$，在严格正向量 $x$ 处取任意实方向 $v$。$P(v+t x)$ 只有实零点，反向多项式给 $P(x+t v)$ 也只有实零点，故 $\log P$ 的该方向二阶导非正。取极限，再用连续性即可允许零半径。故 (8) 末行非负。中间一行若能保证 $0\le\delta_i,\epsilon_i\le H$，也非负，但此条件未从 (4) 的选择推出。

## 保留一枚外腿

任一固定 $j$ 还有
$$
 \boxed{\begin{aligned}
  \mathbb E\sum_i\delta_i K_{ij}
       &=\mathbb E\sum_i p_i(1-\alpha_i)\partial_i x_j ,\\
  \mathbb E\sum_i\epsilon_i K'_{ij}
       &=-\mathbb E\sum_i p_i\alpha_i\partial_i y_j .
 \end{aligned}}                                                       \tag{9}
$$
例如 $\mathbb E[T(\mathbf1-\alpha)z_j]=0$，因为 $L_i z_j=0$。按 (7) 和条件中心项展开后，等于 $\mathbb E[D(\mathbf1-\alpha)x_j-\sum_i\delta_i K_{ij}]$，再分部即得第一行。对 $T(\alpha)w_j$ 同理。于是 (8) 中含单个 $\delta$ 或 $\epsilon$ 的项按 $j$ 求和后正好抵消 (2) 的主项。余下的两个正平方 $\delta^\mathsf T K\delta$ 和 $\epsilon^\mathsf T K'\epsilon$ 因此需要单独控制，不能把 (9) 当作其上界。

## 缺口

对 (4) 的选择，如果 (8) 首行绝对值和第二行负部均为 $O(V M^{10/3})$，则 (2) 给 $h(M-h M')\le C M^{10/3}$，按[场强二分](../disorder/charge.md#从周期磁化率到下界)可在 $\beta\in\mathcal D_N$ 得 $M_\infty(h)\ge c h^{3/7}$。也可由 (3) 只估 $\mathbb E\mathcal E(\alpha)$ 的上侧。上述两个充分条件均未证明。空向量转动中双线性方差本身没有实平方的符号，(8) 保留了恢复条件实均值时的全部项。
