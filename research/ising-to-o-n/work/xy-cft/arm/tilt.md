# 平面上的平方可和各向异性场与远磁矩

**原格推导，待复核。** 三维最近邻自由 XY，$\beta_\chi$。写 $z_x=s_x^1+\mathrm i s_x^2$，
$$
       G(x)=E[z_x\bar z_0],\qquad a_R=R^{-3}\sum_{Q_R}G,\qquad
       W=\sum_{i\in I} t_i\cos(2\theta_i)
        =2\sum_{i\in I}t_i((s_i^1)^2-1/2).
$$
$Q_R$ 为最大范数盒，$I$ 是同一坐标面上任意有限集，$t_i\in\mathbb R$，$\sum_i t_i^2\le K^2$。无小系数要求。本文的目的在于处理[整面异号改强](sheet.md)时保留下真正的普通磁端。

## 两个估计

对任意固定 $K$，
$$
                        E e^{|W|}\le C_K .                          \tag{1}
$$
令 $H$ 为 $j$ 条磁腿的乘积。每腿用 $z$ 或 $\bar z$，要求正负号数目不等。位置离 $I$ 所在面至少 $cR$。每条腿允许如下两种取法之一。

* 盒半径至多 $C R$，权模逐点至多 $C R^{-3}a_R^{-1/2}$ 的磁窗。
* 乘 $a_R^{-1/2}$ 的一个固定格点。

若全是窗，置 $L=1$。有点腿时，要求不同点腿彼此距离至少 $R/L$，$L\ge1$。则
$$
                   \boxed{\quad |E[H e^W]|
                      \le C_{K,j,c,C}\, L^{3j} R a_R .\quad}       \tag{2}
$$
也可把 $H$ 换成固定个这类词的有界线性组合，例如取共同内部转角 $\pi/2$ 的负一投影。只有总荷非零时才自动要求有腿从大端通到平面。

## 划走少数大系数

记 $w_i=|t_i|$。由[严格普通磁幂](../../large-charge/magneticpower.md)，$G$ 限制于二维格面后有
$$
                          B=\sum_{v\in\mathbb Z^2}G(0,v)^2<\infty .
$$
将 $I$ 分成 $D=\{w_i>\lambda\}$ 和 $S=I\setminus D$。置
$$
 M_{ik}=\sqrt{w_i w_k}\,G(i-k)\,\mathbf1_{\{i,k\}\not\subset D},
           \qquad d_i=\sqrt{w_i}\mathbf1_{i\in D}.
$$
可取依赖表的 $\lambda>0$，使
$$
      \|M\|\le1/4,\qquad \|M\|_{\rm HS}^2\le B K^2,\qquad
      \|d\|^2=\sum_{i\in D}w_i\le C_K .                             \tag{3}
$$
第二项只用 $\sum_i w_i w_{i+v}\le K^2$，在表外补零。对 $S\times S$，远距部分的平方和按同一估计可使范数至多 $1/16$，再取 $\lambda\le\lambda_0(K)$ 使剩余近距行和至多 $1/16$。而 $D\times S$ 的平方和至多 $B\lambda\sum_D w_i$，且
$$
               \int_0^{\lambda_0}\lambda\sum_{w_i>\lambda}w_i
                         \frac{d\lambda}{\lambda}\le K^2 .
$$
故在只依赖 $K$ 和模型的固定正区间 $[\lambda_0 e^{-C_K},\lambda_0]$ 内可令此平方和至多 $1/64$，取大一些的 $C_K$ 即可。交叉块连同转置的范数至多 $1/8$。末项用 $\sum_D w_i\le K^2/\lambda$。

## 只追踪小系数和外腿的配对

以 $f_\ell$ 表每个磁窗的绝对权，点腿也按其单点表计。置
$$
         b_{\ell,i}=\sqrt{w_i}\sum_x f_\ell(x) G(x-i),\qquad
         Q_{\ell m}=\sum_{x,y} f_\ell(x)f_m(y)G(x-y)\quad(\ell\ne m),
         \qquad Q_{\ell\ell}=0 .
$$
有
$$
              Q_{\ell m}\lesssim L^3,\qquad
              \|b_\ell\|^2\lesssim K R a_R .                      \tag{4}
$$
至少有一枚窗时第一式由任意平移盒内的行和上盖 $C X_R=C R^3 a_R$ 得到，两枚点时用 $G(x-y)\lesssim L^3 a_R$。第二式中，平面上的 $\sum_x f_\ell(x)G(x-i)$ 至多
$C\sqrt{a_R}\min(1,R/(1+|i-y|_\infty))$，其中 $y$ 是窗心或点腿。确实近处用法向间隙，远处用[滑动红外及轴向比较](../../infrared/scale.md)。在平面上四次方求和至多 $C R^2 a_R^2$，再用 Cauchy 即得。

逐次展开 $e^W$，将每次选到的位置作为一个带两枚同号标签的顶点，$\cos(2\theta_i)$ 是两种选号的平均。固定各号后，普通有向流的配对中同一个顶点的两标签不能相配。只保留与大端标签或 $S$ 中顶点相接的所有配对，$D$ 中未保留的标签各自留作自由端。按[指定少数配对](scatter.md#只指定少数配对)用这些保留边的 $G$ 乘积上界；未读的字矩只用一。这样无需枚举 $D$ 中自由端的相互配对。之后放开符号要求，若有 $H$，仍保留至少两枚大端标签接到平面顶点这一必要条件。确实总荷非零，且 $j$ 为奇数时原期望为零。

用形式变量 $x_\ell$ 标出大端标签。所有保留表在对平面顶点求和、除以展开阶乘后，由下式的 $x_1\cdots x_j$ 系数上盖：
$$
 \exp\left\{
    \sum_{k\ge2}\frac{2^{k-1}}k\operatorname{tr} M^k
       +\frac12\sum_{\ell,m} Q_{\ell m}x_\ell x_m
       +\left(d+\sum_\ell b_\ell x_\ell\right)^{\mathsf t}
              (I-2M)^{-1}
         \left(d+\sum_\ell b_\ell x_\ell\right)
      \right\}.                                                     \tag{5}
$$
有 $H$ 时只计至少两次从 $b_\ell x_\ell$ 取标签的项。这里矩阵中的 $I$ 表恒等算子。为核对 (5)，把每个平面顶点的 $w_i$ 平分为两份 $\sqrt{w_i}$。顶点度数为二，分量只有以下三类。

* 长度 $k\ge2$ 的圈上，给每点两枚标签排前后，有 $2^k$ 种选法，再除去 $k$ 个起点和两个方向，得到迹项。长度二的双边也给系数一。
* 每条含 $k\ge1$ 个平面顶点的链有两端，各自为大端标签或 $D$ 的自由端。给定有序顶点后，$2^k$ 种标签方向除以二，链内有 $k-1$ 个 $M$ 因子。求和正是 (5) 的逆矩阵项。
* 两枚大端直接相配给中间的二次式。

不同分量的无序组合给指数，这是按有编号顶点分组后除去总阶乘。位置重合时所有标签和顶点仍分开编号，因而同样计算。上述量均逐项非负，矩阵不需要半正定。

由 (3)，迹和由 $C\|M\|_{\rm HS}^2$ 控制，无大腿时 (5) 至多 $C_K$，对 $W,-W$ 各用一次得 (1)。对 (2)，每个 $b_\ell$ 的二阶范数至多为 $C_K\sqrt{R a_R}$，且 $R a_R$ 有界，故保留两枚即可。所有指数已在固定有限表上作绝对上界，再取任意有限 $I$ 仍用相同常数。
