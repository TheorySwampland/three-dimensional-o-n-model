# 局部正质量区中的条件均值和磁通方差

**研究推导，待复核。** 用[移动质量下端的守卫](telescope.md)及[带孔的真实角二次型](../current/patch.md)。这里正质量域外允许有一段相同比例的负物理质量平方。观测的物理直径可以趋零，故特意不把 $e^{-c L}$ 与格距的任意幂相比较。

## 局部结论

在[任意慢增长的热参数](tempo.md#结论)中先取
$$
                 \epsilon=o(r^2),\qquad L\to\infty .
$$
固定 $\gamma>0$。设 $O$ 是宏观坐标 $y=\epsilon x/(Lr)$ 中的有界开集。存在 $\delta>0$ 只依赖固定模型和 $\gamma$，若原 GG 在各站的物理质量平方增量满足
$$
              t_x\ge\gamma/r^2\quad (y\in O),\qquad
              t_x\ge-\delta/r^2\quad(\text{全格}),                  \tag{1}
$$
则对 $f\in C_c^\infty(O;\mathbb R^3)$，$k=\operatorname{curl} f$，
$$
       \boxed{\qquad
          E_{t_x} \left(X/\sqrt c,\,
                       B(k)/\sqrt{\mu L^3}\right)^2
                           \longrightarrow\int |k|^2\,dy .
         \qquad}                                                     \tag{2}
$$
$\mu=\epsilon/r,\ c=e^2\epsilon/(4\pi^2)$，$B(k)$ 是[原格逐面通量](boil.md#实热源和磁源)，取内积后平方。每层先送共同容许偶周期，亦允许先取冻结中心并在 (1) 中预留小量。无外单极。实指数的相应结论见本文末。$O$ 不必连通。

## 两个格距和盒长

只须证 $f=f_0 e_j$。因为协方差的亏损是半正定型，各分量的饱和推出其和的饱和。可用[逐站质量序](../gauge/order.md#有限环面)把 $O$ 内的质量都降到 $\gamma/r^2$，外部降到 $-\delta/r^2$。取足够大的 $B_0$，定 $h$ 使
$$
 \begin{gathered}
      a=a_h,\quad g=g_h=e\sqrt a,\quad \ell=\ell_h,\quad
      B=\gamma a/(2e^2 r^2)\in[B_0,5B_0],\qquad s=5^{N-h},\\
        \lambda=\sqrt{1+\delta/(4\kappa r^2)},\qquad
         i=\lceil\log_5\lambda\rceil,\qquad n_0=5^{h-i},\\
         m=\sqrt B\,g,\qquad u=a/(Lr),\qquad V=u^{-3}.
 \end{gathered}
$$
$\delta$ 取足够小使 $\lambda\sqrt a/e\le1$，则 $h-2i=O(1)$。$B_0$ 可先取，因[块阈值及矩界](telescope.md#结论)不依赖此后固定的 $h-2i$ 常数。$g$ 只在以下粗格计算中指 $g_h$。粗格盒物理边长 $a_i$，$n_0=a_i/a$。故
$$
     N>h,\qquad g\asymp m\asymp r,\qquad
       n_0\asymp 1/g,\qquad m n_0\asymp1,\qquad u/m=O(1/L).
                                                                    \tag{3}
$$
所有比较常数此处可依赖 $B_0,\delta,\gamma$。一份固定的宏观余量最终容纳任意固定多个这样的盒。

## 固定外部和稀疏分量

取开集 $O_1$ 使 $\operatorname{supp} f\Subset O_1\Subset O$，可用有限个开立方的并。先将粗盒中不完全包含于 $O_1$ 的全部选为永久种子。按[真活动积分的正分解](../guard/hole.md#先在实际历史上选区域)在其余区域照常选种子、扩大、重放。此处有三点差别。

1. 用原 GG 的 $\gamma/r^2$ 齐次质量计算活动积分，因而 $t_h=2B e^2/a$ 的[高层轨道和局部类](../convex/action.md#任意固定的质量增量与锐窗)完全不变。外部的负质量改变只读永久种子深处的最细标量。其因子留在保留标签上，支持在冻结侧，做内区角及标量变化时恒定。全套铺分仍按原高度 $h$ 使用，保留区从一圈以外增加的宽度 $O(a(1+\ell))=o(a_i)$。永久种子不要求实际失效，重放时从已指定表开始，其余推理同[只在保留侧检查](../guard/hole.md#只在保留处继续查)。对由终点面主角与真实面产生的差额仍可[按原标记冻结](../guard/hole.md#面整数与主值)。
2. 在其余区域作[额外的两类块标记](../current/patch.md#非负分解与另外两枚标记)，$\lceil\ell^4\rceil$ 量级的五进边长仍整除 $n_0$。永久表以外的随机坏盒集合 $S$ 对任意指定的不同盒表 $E$ 仍有
$$
                \Pr(E\subset S)\le e^{-c\ell^3|E|},               \tag{4}
$$
因为每个新加入者都有自身固定扩大内的失败见证，用[移动下端的多盒估计 (3)](telescope.md#结论)即得。真实面高斯上界不要求质量正。$S$ 可连向固定外部。
3. 照[冻结的标量与可变键](../current/patch.md#冻结的标量与可变的键)分别选 $\Lambda,\mathcal I$，$|\Lambda|\le C V$。把所有接触永久表的分量都与永久表合为一团，保持该团的相位**固定**。其余分量 $C$ 才作[同步相位积分](../convex/phase.md#同步相位与正测度)。固定外部对 $U$ 导数和自由团的相位导数的表示没有贡献。自由团都是 $S$ 中的分量。

对试探 $w^0=\sqrt u\, f_0(u\,\cdot)e_j$，用
$\lambda_0(x)=x_j\zeta(ux)$，$\zeta$ 在 $\operatorname{supp} f_0$ 附近为一且支撑紧含于 $O_1$。以[压平梯度](../current/mask.md#两个格子)在各自由团邻域取常数，外部团邻域取零，所得 $\chi'=D\lambda_1,\ w=\sqrt u\, f_0(u\,\cdot)\chi'$。则 $\chi'$ 在可变键上，梯度 Ward 恒等式仍精确，因为外部团处站相位恒为一。特别[角二次差 (5)](../current/patch.md#角二次型中的抵消)原样成立，对自由团角取协方差。

[梯度压平的点界及和界](../current/mask.md#逐点和全空间误差)仍成立。确实若位置接触永久表，$\lambda_0$ 在其固定邻域已为零。若由 $S$ 内大小 $k$ 的连通表与永久表连接到某处，则从该处到 $\lambda_0$ 为零的一个点至多 $C n_0(1+k)$ 格步，可据此上控压平差。选定一点附近的此类表仍至多 $C^{k+1}$ 个，使用 (4)。若需总和，改动非零时同一路须穿过 $D\lambda_0$ 的支撑。这里 $n_0$ 只需是 $g^{-1}$ 的多项式。[相位协方差的路径和](../current/mixing.md#几何和假设)也不变，因为只对自由分量求和，而 $e^{-c m\,d_{\rm lat}}$ 转为盒距离的指数尾只须 $\inf m n_0>0$。因此相位协方差项、[两份角乘子的误差](../current/patch.md#两种角乘子)和压平测试本身仍仅付小于 $g$ 任意幂的量，常数可依赖所取测试。支撑站数为 $O(V)$，用到的测试差分界为 $C u$ 及 $C u^2$，满足 $u\le m$。

## 用同步耦合控制条件均值

以下固定全部外围数据、粗键和团角，内标量条件律为[圆盘积上的实际密度](../convex/phase.md#固定相位的导数) $\pi(dZ)\propto e^{-S(Z)}dZ$，$\|Z_x\|\le\ell^3$。取实际积分的局部导数精度 $J=12$。记
$$
     M=\partial_Z^2 S,\qquad
      H=\partial_Z^2 V^{\rm f}(0,U)|_{\Lambda\times\Lambda},
                 \qquad \bar Z=E_\pi Z .
$$
$H$ 在零标量的折叠作用上取，$M$ 在真实含惩罚的作用上取。二者满足[强凸性与行和 (1)](../convex/inverse.md#场概率与记号)，$m$ 对应该处的 $\mu$。下文 $\mathbb E$ 再对外围按真实律取平均。取 $D_0$ 为 $\operatorname{supp}\zeta$ 在 $O_1$ 内的一个固定宏观扩大。将区域名也用于相应的格站集合。有
$$
        \frac1V\mathbb E\sum_{x\in D_0\cap\Lambda}|\bar Z_x|^2
                       \le C[(u/m)^2+g^{2J}m^{-4}]+o(1)=o(1).
                                                                    \tag{5}
$$
这里不使用要求 $m n_0$ 至少为格距负幂的[逐个内点估计](../convex/trace.md#线性源与三维迹)。

给出同步耦合的细节。设 $S^-(Z)=S(-Z)$。对 $0\le\theta\le1$ 的确定实站表，下式的 $\theta$ 表示逐站乘法。在固定有限系统中可取 $Z$ 与 $Z'$ 的耦合，边缘分别为 $\pi$ 和其整体反号，使 $D_Z=Z-Z'$ 满足
$$
      E\langle\theta^2 D_Z,\nabla S(Z)-\nabla S^-(Z')\rangle\le0 .
                                                                    \tag{6}
$$
确实先把 $S,S^-$ 在圆盘积外延成有界、梯度 Lipschitz 的函数，保持反号关系，原作用在闭圆盘的邻域有余量。再同时加上 $n$ 倍逐站凸惩罚，例如到各圆盘的距离平方之和。在全实空间取对应的两个平衡 Langevin 过程，共用一份标准 Brownian 噪声，各自从平衡密度出发。漂移是负梯度，噪声系数 $\sqrt2$，平衡性由分部积分。固定 $n$ 漂移 Lipschitz，亦可先平滑距离平方再取极限。两解差的动力学没有噪声增量，$\|\theta D_Z\|^2$ 的导数中凸惩罚项逐站非正。对时间区间 $[0,T]$ 平均，相应内积均值至多初始加权平方的期望除 $2T$。先送 $T$ 再送 $n$ 抽取耦合极限，因边缘有共同二阶以上矩且惩罚逼近圆盘指示，得到 (6)。

取 $\theta$ 为 $D_0$ 上等于一、支撑紧含于 $O_1$ 的宏观光滑截断，格差分至多 $C u$。在 $\nabla S(Z)-\nabla S(Z')$ 中沿线段平均 $M$，记为 $\bar M$。由对称性及距离二阶绝对行和，
$$
 \begin{aligned}
     \langle\theta^2 D_Z,\bar M D_Z\rangle
        &\ge c m^2\|\theta D_Z\|_2^2-C u^2\|D_Z\|_2^2 .
 \end{aligned}
$$
把 $\nabla S(Z')-\nabla S^-(Z')$ 记为 $b$。在折叠部分对全部内外标量同时反号不改能量，惩罚也是偶的。由[实际角与标量的一阶误差](../gauge/smooth.md#结论)及折叠标量 Hessian 的逐站尾，逐配置有
$$
                |b_x|\le C\ell^3 e^{-c d(x,\Lambda^c)}+C_B g^J .
$$
在 $\operatorname{supp}\theta$ 到外部冻结带的距离至少 $c/u$，除非附近有随机坏盒。严格说，在格半径 $n_0$ 内有冻结站的任一内点，要么邻近永久盒，要么邻近 $S$。前者在此支撑为空，后者按 (4) 有小于任意幂的概率。故
$\mathbb E\|\theta b\|_2^2\le C_B Vg^{2J}+o_{\rm pow}(1)V$，
其中还用了 $e^{-c n_0}$。将此式代入 (6) 并以 $c m^2$ 的一半吸收交叉项。两边缘有相同模长，故
$E\|D_Z\|_2^2\le4 E_\pi\|Z\|_2^2$，
对外围取平均后至多 $C V$，由[真实点矩](telescope.md#结论)。另一端用 Jensen 及 $E D_Z=2\bar Z$。在每一份固定外部下先得到仅涉及边缘矩及确定上界的不等式，无需选择依赖外部的可测最优耦合。于是 (5) 成立。

## 角二次差的迹估计

用[角响应的三维迹证明](../convex/trace.md#线性源与三维迹)的 $\chi_0=D\lambda_0,\ \chi=\mathbf1_{\mathcal I}\chi_0$ 及 $F_x=f_0(ux)$。这一节的 $G_j,Q_j,Q$ 沿用该页记号，$G=G_0$。要证
$$
       \mathbb E|K_\alpha(F\chi',F\chi')-K_\alpha(\chi',F^2\chi')|
                           =o(u^2 V/m^2),                          \tag{7}
$$
$K_\alpha$ 是固定相位时扣掉纯角的 Hessian。压平梯度换为 $\chi$ 同[该页去掉稀疏改动](../convex/trace.md#先去掉梯度的稀疏改动)，直接二次项的 $C(1+\ell^6)u^2 V$ 也足够。对条件协方差项使用全 $\Lambda$ 的 $H^{-1}$，无需再设一个更大逆测试盒，因为永久外部使 $|\Lambda|\le C V$。以 $Y_\eta=\sum_b\eta_b\partial_b S$ 表角导数，则
$$
   G_j(x)=\sum_b\chi_b(F_{b^-}-F_x)^j\partial_{Z_x}\partial_b S,\qquad
           G=\partial_Z Y_\chi .
$$
所引迹证明的 (3)、(5)、(8)、(9) 均保持。特别
$$
 \begin{aligned}
       \operatorname{Cov}_\pi Z&\preceq C H^{-1},
                &\operatorname{Tr} H^{-1}&\le C V,
                &\operatorname{Tr} H^{-2}&\le C V/m,\\
       \|H^{-1/2}Q\|&\le C, & \|Q_1\|&\le C u .
 \end{aligned}
$$
$Q$ 在折叠作用的标量线性部分取未删键的 $\chi_0$，$Q_1$ 取删键的 $\chi$。两者只读 $D_0$ 内的站点，因 $\operatorname{supp}\zeta$ 到外界有固定宏观余量、折叠半径仅 $O(\ell)$。所用的 $\chi_0$ 及 $F$ 原本在 $O_1$ 内，永久冻结端不造成 (8) 的删键损失。

替代原来需逐点小均值的步骤。仅从源 $Y_\chi$ 减去线性项 $\langle Q\bar Z,Z\rangle$，余下的梯度 $G^\circ=G-Q\bar Z$ 满足
$$
 \begin{aligned}
   \mathbb E\|G^\circ-Q(Z-\bar Z)\|_2^2
                  &\le C g^4\ell^C V,\qquad
   \mathbb E\|G_1-Q_1Z\|_2^2\le C u^2 g^4\ell^C V .
 \end{aligned}
$$
确实这是[保留线性部分 (7)–(8)](../convex/trace.md#线性源与三维迹)中**尚未**用逐点均值时的余项，直接以 $Z$ 代替该处的 $Z-m$，稀疏坏键误差用 $|Z|\le\ell^3$ 即可。由上述三个迹估计，
$$
           \mathbb E(G^\circ,H^{-1}G^\circ)\le C V,\qquad
               \mathbb E\|H^{-1}G^\circ\|_2^2\le C V/m.
$$
$G^\circ$ 还有逐点固定对数幂上界。[逆算子的平方估计 (3)](../convex/inverse.md#结论)可直接用于减掉线性项后的源。具体在其证明取 $D=\Lambda$，$R_D=H^{-1}$，全域大小 $O(V)$，没有域外尾及交叉块。逐站截断的[B 事件 (8)](../convex/inverse.md#逐站截断的逆测试)由 (3) 所引用的[移动多盒守卫](telescope.md#结论)给出，点上的 $g^{-1}$ 多项式上界只用该处的加权梯度及逆核，均不要求 $m/u$ 有给定增长速度。其[非线性项的吸收](../convex/inverse.md#非线性标量项)仍取共同足够大的 $B_0$。

令 $v=\partial_Z\mathcal L^{-1}(Y_\chi-E_\pi Y_\chi)$，$\mathcal L$ 为圆盘条件律的 Neumann 生成元取正。已控的部分给 $C V/m$ 的平方范数。所减线性项用[梯度方程 (4)–(5)](../convex/inverse.md#边界上的梯度方程)及 (5)，只付
$$
           C m^{-2}\mathbb E\|H^{-1/2}Q\bar Z\|_2^2
                                        =o(V/m^2).
$$
同样，$G_1$ 里 $Q_1(Z-\bar Z)$ 用 $\operatorname{Tr}H^{-2}$，$Q_1\bar Z$ 用 $\|Q_1\|\le C u$ 和 (5)。于是
$$
             \mathbb E\|v\|_2^2=o(V/m^2),\qquad
             \mathbb E(G_1,H^{-1}G_1)=o(u^2 V/m^2).
$$
代入[空间乘子的交换式 (11)](../convex/trace.md#空间乘子的交换)及[协方差恒等式 (13)](../convex/trace.md#协方差的二次差)，即得 (7)。其末项用 $\|G_2\|_2\le C u^2\ell^3\sqrt V$，因 $m\ell^3\to0$ 已足够。

## 真面和实指数

在[角 Ward 二次差](../current/patch.md#角二次型中的抵消)中，(7) 乘 $g^2u$ 为 $o(1)$，因 $V=u^{-3},\ m^2=B g^2$。其它误差已由 (4) 处理。由[两次分部积分 (9)](../current/patch.md#两次分部积分)，原真面粗读数 $X_h=s^{-1/2}\mathcal Q_{N-h}(X/\sqrt c)$ 满足
$$
            (\|Dw^0\|_2^2-o(1))^2
                \le E (X_h,Dw^0)^2\,[(w^0,H_sw^0)+o(1)] .
$$
这里只在可变键中平移，真实角差额、外围质量和保留的整数均不动。由[纯角的低频极限 (8)](../current/heavy.md#纯角能量的长波归一)及[帐篷合成](../current/floor.md#一层先取长波)，两份确定型均趋于 $\int|k|^2$，细面测试与 $B(k)/\sqrt{\mu L^3}$ 在二范数中相差 $O_f(u)$。确实只需 $u\to0$ 的 Riemann 和及单个粗胞内 $O_f(u)$ 的变化量。上界用 Maxwell 支配，得 (2)。

由[双副本的实倾斜界](../gauge/duplicate.md#扇区与源)，把 (2) 与 Maxwell 上界夹在一起可得
$$
             \lim L^{-3}\log E_{t_x}\exp[L^3 R_L(k)]
                                     =\tfrac12\int |k|^2 .           \tag{8}
$$
不要求测试长度与格距再有额外的幂次关系。仅在 $N>h$ 的条件上用了 $\epsilon=o(r^2)$。

## 任意偶周期

在 (1) 中把 $\delta$ 缩小为原来的一半即可允许任意正方偶周期。确实以 $\delta_*$ 表示上面已证的常数，逐层取
$$
        -\delta_*/r^2<s_N<-\delta_*/(2r^2)
$$
使[固定层齐次压强可微](../current/layer.md#结论)。在 $O$ 内将质量改为 $\gamma/r^2$，其余仅取 $s_N$。这份表低于 (1) 的实际表，且已在共同容许周期上满足 (2)、(8)。对每个固定 $N,r,L$，它是齐次 $s_N$ 表的一份有限支撑增量。由所引层律的唯一性，任意正方偶环面的齐次 $s_N$ 局部热磁律相同。乘上有限支撑质量密度后仍如此，因为改权方向只增加质量，分母在该层严格正。磁通二阶及实指数读数在此固定层按 Maxwell 上界一致可积。故比较表在所有偶周期上都有相同读数。最后再以[逐站质量序](../gauge/order.md#有限环面)及 Maxwell 上界传给实际表。整个证明只在每层送体积以后才允许 $L,r$ 变化，未要求上述分母对 $L$ 有共同正下界。
