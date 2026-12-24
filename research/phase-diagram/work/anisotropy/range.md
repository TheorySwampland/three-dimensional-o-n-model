# 随强度选择作用范围的阈值

**研究推导，待复核。** 原模型仍是三维最近邻，$N\ge2$。下文证明一个**改变相互作用核**的结论，允许加在单轴，也允许保持全部 $O(N)$ 对称。它没有把增加的作用换成原最近邻增键或只在一点上的势。

记 $P$ 为前 $d$ 根轴的正交投影，$1\le d\le N$，$X_i=P s_i$。取 $R\ge1$，在指数中增加
$$
      \frac{t}{2}\sum_{i,j}K_R(i-j)X_i\cdot X_j,\qquad
      \widehat K_R(k)=\prod_{\alpha=1}^3
                  (1+2R^2(1-\cos k_\alpha))^{-1},\qquad t>0 .
                                                                    \tag{1}
$$
这里含对角，$d=N$ 时对角只给常数。$K_R$ 是三个独立的一维双侧几何分布的积，$R$ 是衰减尺度，支撑无限。它非负、和为一。偶环面用周期化核。记 $m_R(t)$ 为新模型中所有平移不变 Gibbs 态的 $\|\mathbb E X_0\|$ 上确界。

原最近邻模型的齐次实场增压写为 $H(b)$，场沿第一轴。设
$$
    M(b)=H'(b)\ (b>0),\qquad
    a=\lim_{b\downarrow0}M(b)/b,\qquad
    \Gamma(t)=\max_{b\ge0}\{H(b)-b^2/(2t)\}.
$$
$a=+\infty$ 时取 $a^{-1}=0$。定义 $m_{\rm mf}(t)$ 为 $m=M(tm)$ 的严格正解，有解时它唯一，无解时定义为零。

## 结论

有
$$
 \boxed{\qquad
    \lim_{R\to\infty}m_R(t)=m_{\rm mf}(t),\qquad
                m_{\rm mf}(t)>0\ \Longleftrightarrow\ t>a^{-1}.
       \qquad}                                                       \tag{2}
$$
当 $\beta\notin\mathcal D_N$ 时 $a=\lim_L\chi_L(\beta)/N<\infty$。当 $\beta\in\mathcal D_N$ 时 $a=+\infty$，且对 $0<t\le1$ 有
$$
 \boxed{\qquad
       R\ge C t^{-8/9}\quad\Longrightarrow\quad
                    m_R(t)\ge c\,t^{5/6}.
        \qquad}                                                      \tag{3}
$$
常数可依赖 $N$ 及 $\beta$ 所在的正紧区间。特别地，$\mathcal D_N$ 正是所有充分小的正 $t$ 都满足 $\liminf_{R\to\infty}m_R(t)>0$ 的最近邻参数集。这里没有预设 $\mathcal D_N$ 是区间。

## 原模型与变分值

有限偶环面上的 $H_L(b)$ 是常数场每点增压。Lee–Yang 乘积使 $H_L'(b)/b$ 在正半轴不增，见[有限图上的乘积](../../../ising-to-o-n/work/phase-diagram/first.md#一所有温度使用同一支)中的场变换。体压强在正场实解析，见[正场极限](../../../ising-to-o-n/work/continuity/face.md)，所以 $M(b)/b$ 也不增。由于 $0\le M\le1$ 且 $H$ 非常数，这个比严格递减到零。非常数也可由全空间各自旋第一坐标都大于 $1/2$ 的事件给 $H(b)\ge b/2-C_\beta$ 看出。正场根的唯一性、(2) 右侧的等价以及最大化点为 $t m_{\rm mf}(t)$ 因而成立。最大化点总在 $[0,t]$ 中，取两端割线即得 $\Gamma$ 在 $t>0$ 可微，且
$$
                          2\Gamma'(t)=m_{\rm mf}(t)^2.               \tag{4}
$$
在 $\mathcal D_N$ 外，由[可和区复场稳定](../disorder/stable.md)在原模型零场附近的局部一致解析性，有限体积的二阶导数也收敛。在 $\mathcal D_N$ 内，由[任意分量弱场下界](../disorder/average.md)有 $M(b)\ge c b^{5/11}$ 于 $0<b\le1$。故 $a=+\infty$，并且取 $b=c_0 t^{11/6}$，$c_0$ 充分小，可得
$$
                       \Gamma(t)\ge c_1 t^{8/3},\qquad 0<t\le1 .     \tag{5}
$$

## 增压与一个行列式

记相对于原模型的每点增压为 $F_R(t)$。对固定 $R$，周期极限、自由极限一致，因为跨越边界的键总强度为面积阶。这对另加齐次场也成立。证明
$$
             \Gamma(t)\le F_R(t)\le \Gamma(t)+C d R^{-3}.           \tag{6}
$$
下界只用 $\widehat K_R(0)=1$ 及其它频率非负。常量分量的二次项逐构型至少为 $b\sum_i s_i^1-V b^2/(2t)$，$V$ 为点数。送到体极限再最大化。

上界先在偶环面上取中心高斯表 $\psi_i\in\mathbb R^d$，各列独立，协方差 $tK_R$。将 (1) 写为 $\exp\sum_i\psi_i\cdot X_i$ 的高斯平均。原最近邻零场环面有
$$
          \left\langle\exp\sum_i\psi_i\cdot X_i\right\rangle_0
                   \le\exp\sum_i H_L(|\psi_i|).                     \tag{7}
$$
这是单点棋盘估计，参照[铺满后的压强](../thermal/entropy.md#任意有限表的指数矩)。具体地，固定场表中出现的有限种向量。左侧对数减去右侧对数对任意一对平行的半盒反射至多是两侧复制后的平均，因越界因子为对应坐标的正指数内积核。取这个差的最大表并最小化相邻点取不同值的边数。若还有不同相邻值，沿该边中垂面反射，两个副本的不同值边数平均严格减少，矛盾。常表时两边相等，由零场旋转不变性即得 (7)。

取 $t'>t$，用 $H_L(r)\le\Gamma_L(t')+r^2/(2t')$，$\Gamma_L$ 用 $H_L$ 定义。于是
$$
   F_{R,L}(t)\le \Gamma_L(t')
       +\frac{d}{2V}\sum_k-\log(1-(t/t')\widehat K_R(k)).
$$
$H_L$ 一致 Lipschitz，变分点在 $[0,t']$ 内，故 $\Gamma_L(t')\to\Gamma(t')$。先让 $L\to\infty$ 再 $t'\downarrow t$。以下积分均用 $[-\pi,\pi]^3$ 上的归一化 Lebesgue 测度。所需积分及后文的另一个积分满足
$$
  \int-\log(1-\widehat K_R)\le
  \int\frac{\widehat K_R}{1-\widehat K_R}\le C R^{-3}.              \tag{8}
$$
以 $q=R k$ 换元后，$|q|\le1$ 用 $C|q|^{-2}$，$|q|\ge1$ 用 $C\prod_{\alpha=1}^3(1+cq_\alpha^2)^{-1}$。这说明选乘积核的作用，给出了 (6)。

## 非零模

写环面自旋的 Fourier 变换为 $\widehat X(k)=V^{-1/2}\sum_j X_j e^{\mathrm i k\cdot j}$。对 $k\ne0$，
$$
        \mathbb E_t|\widehat X(k)|^2
                \le \frac{d}{t(1-\widehat K_R(k))}.                \tag{9}
$$
下面说明这个核的反射与高斯支配，不用额外的有限程假设。写一维因子为 $g_R(a)=c_R r^{|a|}$，其中 $0<r<1$ 满足 $r+r^{-1}=2+R^{-2}$，$c_R$ 由归一化确定。半环指标 $a,b=1,\ldots,L/2$ 关于 $1/2$ 反射，越界矩阵为
$$
                      \frac{c_R}{1-r^L}
              \big(r^{a+b-1}+r^{L-(a+b-1)}\big),
$$
是两个正半定秩一矩阵的和。其余两维的周期卷积由非负 Fourier 系数也正半定。张量积即得 $K_R$ 的越界反射正性。

在 (1) 中将作用改写成
$$
      \frac t2\sum_i |X_i|^2
              -\frac t4\sum_{i,j} K_R(i-j) |X_i-X_j|^2 .
$$
只在末项的差中将 $X_i$ 改为 $X_i-v_i$。沿每个半盒反射，配分至多是两份复制表配分的几何平均。确实展开越界平方后，分离的平方项可放回各自一侧，交叉项是刚证的正半定核在 $X_i-v_i$ 上的内积，指数保持正定。未改动的最近邻耦合照常反射。照 (7) 的极大表论证，配分由常表控制，等于由 $v=0$ 控制。对 $v$ 在零二次微分，作用在任一活动轴上得到
$$
             \operatorname{Var}\left(\sum_i [(I-K_R)v]_i X_i^a\right)
                       \le t^{-1} v^{\mathsf T}(I-K_R)v .
$$
取实虚 Fourier 模，再对 $a$ 求和即得 (9)。由 (8)、(9)，
$$
     \limsup_{L\to\infty}\frac1V
        \sum_{k\ne0}\widehat K_R(k)\mathbb E_t|\widehat X(k)|^2
                      \le \frac{C d}{tR^3}.                         \tag{10}
$$
固定 $R$ 时，去零点的 Riemann 和在小球内由 $C_R |k|^{-2}$ 的壳和控制。

## 取出磁化

不用 $F_R$ 在 $t$ 的可微性。对于 $0<t_-<t<t_+$，有
$$
 2\frac{F_R(t)-F_R(t_-)}{t-t_-}-\frac{C d}{tR^3}
      \le m_R(t)^2
      \le 2\frac{F_R(t_+)-F_R(t)}{t_+-t}.                           \tag{11}
$$
左式也允许 $t_-=0$。在环面上，$2F_{R,L}'(t)$ 正是 (10) 的和再加 $\mathbb E_t|\bar X|^2$，$\bar X=V^{-1}\sum_i X_i$。后者的上极限至多为 $m_R(t)^2$。为见此，齐次场压强的单侧斜率是最大平移不变投影磁化。用任意平移不变 Gibbs 态在一大盒内条件化，对场增压用 Jensen 并付出面积阶的边界项，得到斜率下界。上界在趋零的正场取环面热力学极限，由绝对可和性及紧性，随后任一子列极限为零场平移不变 Gibbs 态，割线给出所需上界。旋转不变性允许任意单位方向。故在有限环面上每个固定方向超过 $m_R(t)+\epsilon$ 的概率由小正场压强估计指数小，再用有限方向网即可。左式从有限体积后向割线和 (10) 得出。

对右式，任取 $t$ 下平移不变 Gibbs 态。给定盒外，在盒内从 $t$ 增到 $t_+$，增压由 Jensen 下界。把新增二次项周期化只付面积阶边界损失。保留常量模，再以 Jensen 取其平方均值，得下界 $(t_+-t)\|\mathbb E X_0\|^2/2$。取上确界即得。

固定 $t_\pm$，先在 (11) 送 $R\to\infty$ 后用 (6)，再让 $t_\pm\to t$ 并用 (4) 即得 (2)。直接取 $t_-=0$，得
$$
                        m_R(t)^2\ge \frac{2\Gamma(t)-Cd/R^3}{t}.
$$
与 (5) 合并给出 (3)。

## 还差的局部比较

对 $d=1$，单点易轴 $\frac t2\sum_i (s_i^1)^2$ 与 (1) 的差是非负的平方梯度。这个逐构型的次序只比较未归一配分。加上平方梯度后，相同零场基准上的纵场增压未得到下界。对 $d=N$，单点项甚至是常数。因此 (2) 与 (3) 证明的是允许远距弱耦合时的阈值与量级，既未证明原模型的阈值重合，也未给出任意 $N$ 在弱单点易轴下的有序。
