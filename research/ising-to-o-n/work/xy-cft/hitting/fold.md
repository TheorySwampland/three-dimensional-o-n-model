# 反对称磁点对与对折平板的访问量

**条件推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。用[非零全格距磁极限 W](../normalization.md)，先不假设[标准柱曲率界 H](../../os/vector/twist.md)。本页给出 H 的一个等价检验。与[中面的一层时间](../column/middle.md)相比，下文把原图的横向路换成对折后的实色路，在离中面较远的一层计数，其自然单位为 $s^2 g_s$，$g_s=a_s^2$ 是全格轴向复二点。这些路的抽样律在对折图上，不能当作原图实际横向路。

## 同一对标签的转角

有限 XY 图，纵场 $h=u+v$，$u,v\ge0$。将两组场方向分别取为 $\varphi/2,-\varphi/2$，记
$$
    D(x,y)=\left.\frac d{d\varphi}
                  \langle\sin(\theta_x-\theta_y)\rangle_\varphi
                \right|_{\varphi=0},\qquad
    m_x=\langle X_x\rangle_h,\quad X_x+\mathrm iY_x=e^{\mathrm i\theta_x}.
$$
用[指定配偶](../arm/pairing.md#一次有号的横场检验) $W(xu\mid yv)$，表示四枚横向腿中 $x$ 接 $u$、$y$ 接 $v$ 的实际质量，保留全部场。则
$$
 \boxed{\quad
   D(x,y)=W(xu\mid yv)-W(xv\mid yu),\qquad |D(x,y)|\le m_x m_y .
       \quad}                                                       \tag{1}
$$
确实 $2D=\langle (Y_xX_y-X_xY_y)Y_{u-v}\rangle_h$。两枚横向腿须互配，另一枚 $X$ 腿接 $h$，指定这条配偶后与同样端点的横向路权相同，见[横向路](../arm/vacuum.md#记号与抽路)。展开 $h$ 后同组项抵消，即得等式。绝对值至多 $W(xh\mid yh)$，用[配偶上界 (1)](../arm/pairing.md#一次有号的横场检验)及 Ward 即得。还用到
$$
 \begin{aligned}
 W(xh\mid yh)
    &=\langle X_x X_y\rangle_h-\langle Y_x Y_y\rangle_h\\
    &\ge m_x m_y-G_0(x,y)/2 ,                                     \tag{2}
 \end{aligned}
$$
$G_0$ 为原图撤场的复二点。等式扣掉直配，末步用[纵向正关联与横向压低](../../lee/response.md)。

## 一张对折配对表

取横截面 $B=[-4r,4r]^2$，层号 $-R,\ldots,R$，侧壁自由，$R\ge1$。$u,v$ 是 $R,-R$ 两层的常量 $\beta_\chi$，即由再各外一层固定端产生。令 $\mathcal T_{R,r}$ 为相对角曲率，$\mathcal T_R=\mathcal T_{R,R}$。$x=(b,t)$ 表正半点，$\bar x=(b,-t)$，$1\le t\le R$。令
$$
  \theta_x=\alpha_x+\delta_x,\qquad
  \theta_{\bar x}=\alpha_x-\delta_x,
$$
中面角记作 $\xi_b$。此变换将积 Haar 概率推到积 Haar 概率。除中面内边不动外，其余作用是以下诸项之和，$\beta=\beta_\chi$，
$$
 \begin{array}{ll}
    2\beta\cos(\alpha_x-\alpha_y)\cos(\delta_x-\delta_y)
                                   & x,y\text{ 为正半内邻点},\\
    2\beta\cos(\alpha_x-\xi_b)\cos\delta_x
                                   & x=(b,1),\\
    2\beta\cos\alpha_x\cos(\delta_x-\varphi/2)
                                   & x=(b,R).
 \end{array}                                                       \tag{3}
$$
把各项指数按次数展开。给定所有次数先积分 $\alpha,\xi$，所得因子由 Fourier 正展开非负。余下是 $\delta$ 自旋点积的幂、第一层上接零角的腿和第 $R$ 层上接 $\varphi/2$ 的腿，以下分别称为墙腿、远腿。边和腿的每个副本各自编号。在 $\delta$ 图上作普通实色配对，每个 $2n_x$ 半边的点每种配对付 $1/(2^{n_x}n_x!)$，奇度项消失。收缩后圈付二，开路付所接两枚腿的单位向量内积。在零角用此正展开除以配分得到一张概率表，记其期望为 $E$。展开及下文的求导只在有限图上做，绝对可和由指数级数给出。

记 $M$ 是一端接墙腿、另一端接远腿的路数。在 $x$ 数这样的路经过的配对数 $M_x$，另数两端都接远腿的路经过的配对数 $F_x$，可反复计入同一路。则
$$
 \boxed{\qquad
        E M=4\mathcal T_{R,r},\qquad
        D(x,\bar x)= E\frac{M_x+2F_x}{2(n_x+1)}\ge0 .
        \qquad}                                                     \tag{4}
$$
第一式因为相对角配分比正是 $E[\cos(\varphi/2)^M]$。第二式插入 $\sin(2\delta_x)=2\sin\delta_x\cos\delta_x$。两枚新腿互配得零，其余配对可唯一由剪开原来的一对、用两种次序接上两枚新腿产生。该处权比为 $1/[2(n_x+1)]$。剪圈得零。若剪到两端方向角为 $a,b$ 的开路，两种次序连同插入系数二给 $2\sin(a+b)$。它在零点的导数就是两端中远腿的个数。其它开路在零角的权均为一，插入本身在零角为零。故得第二式。

允许另加任意镜面对称非负纵场而不转动它。中面上的额外场只作用于 $\xi$，上下成对的额外场在 (3) 中增加 $2h'_x\cos\alpha_x\cos\delta_x$。它们给 $\delta$ 图增加不转动的墙腿。若转动的远腿场改为任意上下对称的非负权 $w$，(4) 仍成立，$\mathcal T$ 按两组 $w$ 反向半角转动、其余场不动定义。特别可以只在一对镜点 $z,\bar z$ 各取一份权 $w_z$。由反射，
$$
   w_z\langle \sin(\theta_x-\theta_{\bar x})Y_z\rangle_h
                           = E\frac{M_x+2F_x}{2(n_x+1)} .
                                                                    \tag{5}
$$
这里 $h$ 包括所选权在内，$z$ 在正半。各个 $z$ 可分别求和。此推广只用于 (4)–(5)，下文取原来两硬端。

## 与真角流的比较

记
$$
       D_{R,r}(t)=|B|^{-1}\sum_{b\in B}D((b,t),(b,-t)),\qquad
       d_{R,r}=|B|^{-1}\sum_{b\in B}D((b,1),(b,0)).
$$
则
$$
         \beta_\chi d_{R,r}=\mathcal T_{R,r}/|B| .                 \tag{6}
$$
将正半角全部转动等量，跨过 $1,0$ 的格边是唯一对中面的边。角积分的一次分部给
$\beta_\chi\sum_b\langle\sin(\theta_{b,1}-\theta_{b,0})\rangle_\varphi
 =-\partial_\varphi\log Z(\varphi)$。右边用两组场方向的导数之和为零。再求一次导数即证 (6)。

令 $T_R^*=\max(1,\max_{l\le R}\mathcal T_l)$，
$J=(T_R^*)^{1/3}$，$s=\lfloor R/J\rfloor$。由裸梯度 $T_R^*\lesssim R$，以下只取 $R$ 大到 $s\ge1$。任取固定 $0<\epsilon<1/2$，有
$$
  \boxed{\quad
      \limsup_{r\to\infty}
          \max_{1\le t\le(1-\epsilon)R}
             \frac{D_{R,r}(t)}
                  {s^2 g_s\,\beta_\chi d_{R,r}}
      \ \le\ C_\epsilon J^{-1}
      \quad\text{若}\quad T_R^*=\mathcal T_R\ge1 .
         \quad}                                                     \tag{7}
$$
事实上，按[硬端时间上界 (1) 的一荷估计](../column/clock.md#硬端之间的时间上界)，用[齐次磁化的尺度选择](../surplus/selection.md)及[有限场改善单臂](../column/projection.md#用有限场改善单臂)，距场至少 $\epsilon R$ 的 $m_x\le C_\epsilon a_s$。由 (1) 得分子至多 $C_\epsilon g_s$。又由[平板曲率密度](../column/middle.md#两个方向)，$\tau_R=\lim_{r\to\infty}\mathcal T_{R,r}/|B|\ge \mathcal T_R/(8R+1)^2$。结合 $s\asymp R/J$ 即得 (7)。

在 W 下，H 等价于存在固定 $\epsilon\in(0,1/2)$ 使
$$
    \boxed{\qquad
       \liminf_{R\to\infty}\liminf_{r\to\infty}
           \max_{1\le t\le(1-\epsilon)R}
                \frac{D_{R,r}(t)}
                     {s^2 g_s\,\beta_\chi d_{R,r}}>0 .
        \qquad}                                                     \tag{8}
$$
按 (4)，被取最大值的量亦为
$$
       \frac{2}{s^2g_s\, E M}
              E\sum_{x=(b,t),\,b\in B}
                             \frac{M_x+2F_x}{n_x+1}.
$$
若只对 $M_x$ 证明同一下界，亦足以推出 H，但这里未证明 H 给出这种较强形式。

(8) 推 H 只用 (7) 取无界纪录。反过来，设 H 成立，则 $s\asymp R$，$\tau_R\lesssim R^{-2}$。取 $t=R-\lceil\epsilon R\rceil$，$x=(b,t)$，$y=\bar x$。由[全正一臂](../crown.md)及[横向核随场递减](../../lee/response.md)，
$$
  K_h(x,v)\le m_v(x)\le C a_R,\qquad G_0(x,y)\le C g_R,
$$
常数一致于 $\epsilon<1/4$。按反射 $m_x=m_y$。从 (2) 去掉 $x$ 配到 $v$ 或 $y$ 配到 $u$ 的质量，用[配偶上界 (1)](../arm/pairing.md#一次有号的横场检验)逐项给 $K_h(x,v)m_y$ 和 $K_h(y,u)m_x$。反向项在这两次扣除中已计两次，故
$$
                 D(x,y)\ge m_x^2-C g_R-2 C a_R m_x .               \tag{9}
$$
对每个固定 $R$，横宽趋于无穷时，除了比例趋零的侧壁附近位置，$m_x\ge c a_{\lceil\epsilon R\rceil}$。确实在完整全格只钉正两端整层等效于无限宽平板。取上端层的一条长 $\lceil\epsilon R\rceil$ 的线段，离 $x$ 距离同阶，按[线场的逐点下界 (4)](../channel/filament.md#比磁维数更分散的点权)放总强度 $1/a_{\lceil\epsilon R\rceil}$ 的均匀纵场，再用 Ginibre 补强。也可取一足够大的有限全格盒先放这段场，再钉正两端层并限制于中间；给定端角后外图消去。包含这个固定有限宽度的截面位置即有同一下界。$c$ 可固定于 $\epsilon$ 之前。

由正规变化，先把 $\epsilon$ 固定得足够小，后取 $R$ 大，(9) 在这些点给出 $D(x,y)\ge c' g_R$。结合 (4) 在其余点的非负性得 (8)。

本页没有从 W 单独证明 (8)。单条墙腿到远腿的路虽必到达每一层，但仅计这项穿越尚未给出 $s^2g_s$ 倍的平均访问量。
