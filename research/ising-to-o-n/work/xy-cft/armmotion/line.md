# 平直负项只测一列长矩形

**条件定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$ 取任意方差单位磁场聚点。下面把[周期长表](period.md#条件及结论)所需的平带下界归到一列 $D\times D^2$ 磁矩形上的有限读数。和 [Ising II 的平带下界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Short/Lower.lean)相比，第二次分块使大间隔的余量只需**固定长宽比**下的次线性外部信息。没有预设 W、运动路径的局部性或磁网时间片。

## 读数

沿同一列格距 $1/N_j$，取[矩形费用](../modular/rate.md#一对长矩形)的
$$
                   \sup_j V^\sharp_{\ell(N_j)}<\infty,
                   \qquad \sigma<\rho<1 .                           \tag{1}
$$
按该文选定 $\rho$。$V$ 包含[实际压强费用](../modular/mean.md#共同的尺度代价) $H$ 及[长条分割](../modular/partition.md#定量式)的局部量。在间隙 $a>0$ 上取两座同长、同深的开平面矩形，短边分别沿 $y$ 处在 $(-D,0)$ 和 $(a,a+D)$，长边横向 $x$ 区间都为 $(0,L)$。各自取其开因果发展中的磁代数 $X,Y$。记
$$
                J_{\rm mag}(D,L,a)=\sup_{\Phi,\Psi} I(\Phi:\Psi)
$$
为两侧各自有限输出的真空互信息上确界，读数是[矩阵和代数的正规态](../modular/matrix.md#有限读数)所用的保幺完全正映射。取 $z\ge0$。所需磁侧条件是
$$
          \limsup_{D\to\infty} D^{-2}J_{\rm mag}(D,D^2,a)\ge z.     \tag{2}
$$

在平直剖面 $i_0$ 上，令 $U,V$ 为两个外楔，以 $V_w$ 表退让至 $w\le i_0$ 后原来 $V$ 所在的一侧。需要以下有限读数比较，
$$
       I(\Phi:V)-I(\Phi:V_w)\le N(w,i_0)
           \qquad(\Phi:M_b\to U).                                  \tag{3}
$$
只用 $U$ 中若干有界矩形的读数，$V_w$ 取实际开区中的磁代数。若 $N$ 分两步作有帽增量，先比较 $V_w\subset V$ 且测试端含 $U$，就可由包含单调给 (3)。本页把 (3) 作为有号费与实际读数之间的输入。参看 [Ising 的单个探针](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Entropy/Pulse/Short/Detector.lean)。这里同样作用于有限的多份读数，因为有限个对易的矩阵通道相乘仍是一枚矩阵通道。

则 (1)–(3) 推出平带下界，即对每个 $\delta>0$，存在 $A,D_*,L_0>0$，使得当 $L\ge L_0$，$w\le i_0$ 且在 $[A,L-A]$ 上有 $k_w\ge a+D_*$ 时，
$$
                    N(w,i_0)\ge(z-\delta)L .                         \tag{4}
$$

## 两种远处的上界

以下估计只作用在磁子空间上。由 (1)，对任意实 $d\ge1$ 有
$$
       V_{\ell(d N_j)+l}\lesssim_l d^\rho,\qquad
       \mathcal P_{d N_j}\lesssim d^\rho
$$
于每个固定整数 $l$ 成立，$\mathcal P$ 取[正频核分解](../action/direct.md#几何与参数)中的压强权且指数取 $\sigma$。第二式由
$\mathcal P_r\lesssim H_{\ell(r)}$ 及第一式得到。下面先将所有物理尺寸固定，再送格距，几何常数在使用估计之后才参与选择。

**第一种。** 若 $d\ge1$，在时间零面放一只边长都至多 $B d$ 的坐标矩形 $P$，$P^+$ 是各侧向外移动 $d$ 后的矩形。$F$ 为 $P$ 的开因果发展上的任一有限读数，$Y_*$ 为 $\overline{P^+}$ 的整个开类空补中的磁代数，则
$$
                         I(F:Y_*)\le C_B d^\rho .                    \tag{5}
$$
对内端，在坐标矩形中点到外部的最大范数距离恰等于欧氏距离。故[任意磁聚点的强实现](../fixed/entire.md#闭场与原格代表)给出 $P$ 内真实量子实现。对外端，任意 $P^+$ 中收缩列的弱压缩与 $Y_*$ 对易，这是[四个坐标楔的矩形结论](../equality/box.md#命题)，其中的局域图核心用[旁侧小球](../fixed/entire.md#任意旁侧小球的图核心)。由[同时纯化](../action/recovery.md#同时搬动一组向量)，$Y_*$ 的酉及伴随在 $P^+$ 的补因子可强实现。于是有限输出互信息的下半连续性与[两层矩形的真实外部界](../action/direct.md#任意两层矩形)给 (5)。为使常数只依 $B$，可先用步长 $d/8$ 的坐标网格外包 $P$，舍掉至多半宽的外部间隔，再按 $d$ 定标，用有限种固定内外尺寸。对整个补因子的实现，逐个有限测试也可先取有限格点逼近，再取一次共同穷竭。这里即使 $P$ 的因果发展碰到 $P^+$ 的角方向，也未将外部的欧氏距离直接换成最大范数距离。

**第二种。** 当 $D$ 充分大，在同一侧平排若干个深 $D$、长 $D^2$ 的矩形，相邻间隙 $20D$。在各自的开因果发展中取有限读数 $F_i$。则对任意位置和先后次序，
$$
                  I(F_i:F_{<i})\le C D^{1+\rho}.                   \tag{6}
$$
确实这些因果发展中 $|t|<D/2$。各平面矩形四侧加宽 $D$ 后，无论怎样共同转动它们，都可[用坐标方窗](../fixed/entire.md#闭场与原格代表)实现所需的各套读数，因 $\sqrt2|t|< D$。在每份放置上用同一组有限输出，连续场的方向协变让左端不变。把第 $i$ 枚加宽矩形按长边两端和短边各再加宽不足 $G$，其中 $G$ 是不超过 $D N_j$ 的最大二进格长。这样可用常数排 $G$ 格、$O(D)$ 列覆盖。其余加宽矩形距这些格都至少 $G$。由[三种局部操作](../modular/partition.md#三种局部操作)，到其余全部读数的转角及格胞平均互信息至多 $C D V_{\ell(DN_j)}$。外侧读数可以任意多，先固定总数送格距，再用 Fatou 和数据处理得 (6)。这与 (5) 的使用场合不同，(6) 只对同一侧互离的有限组矩形应用，所以可以在各长边上留出 $D$ 的横向间隙。

## 第一次分块，深度固定下来

(2) 使得对每个 $\beta>0$ 能选任意大的 $D$，有一对真实有限输出在这两个长 $D^2$ 的矩形上给出至少 $(z-\beta)D^2$。在同深度、长度 $W$ 的两矩形内，同时每隔 $D^2+20D$ 横移这两个测试，放入 $n=\lfloor W/(D^2+20D)\rfloor$ 对。记为 $F_i,G_i$。按先后次序分解有限互信息，
$$
 I(F_{1:n}:G_{1:n})\ge
         \sum_{i=1}^n [I(F_i:G_i)-I(F_i:F_{<i})] .
$$
由 (6) 及 $\rho<1$，先取 $D$ 足够大，此后对所有充分大的 $W$ 有
$$
                 J_{\rm mag}(D,W,a)\ge (z-2\beta)W .                \tag{7}
$$
用到的都是给定 $W$ 时的真实有限读数。允许先在 (2) 的选择中略缩小 $\beta$。当 $z=0$ 或 $3\beta\ge z$ 时，最后要的相应下界可直接取零。

## 第二次分块，残留只用固定长宽比

固定 (7) 的 $D$，再选一个大间隔 $d\ge1$。令
$$
       r=\frac a{a+4d},\quad c=\frac a r,\quad t=\frac D r,\qquad
       D_*=\frac a{r^2}.
$$
在 $U$ 侧的一个横向区间 $(x_0,x_0+W)$，取深度 $D$ 的矩形，$W=K d$，$K$ 是稍后按 $\beta,D,a$ 选定的常数。两侧仍在原静止系上作 (7) 的测试，记 $U$ 侧输出为 $F$，则可取 $I(F:V)\ge(z-3\beta)W$。

说明一次推进后的几何。采用 [Ising 的零坐标](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/LineBoost.lean#L15)，平面点为 $(q,x,v)=(y,x,y)$，推进为 $(q/r,x,rv)$。取 $A=1$。若 $(x_0,x_0+W)$ 在 $[A+2c+t,L-A-2c-t]$ 中，则

* 推进后的 $F$ 支在平面矩形
  $$
             P=(x_0-t,x_0+W+t)\times(-t,0)
  $$
  的开因果发展中。确实两根零坐标都在 $(-t,0)$，到两横向端面的余量均大于绝对时间。参看[矩形的投影](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/LineBoostBox.lean#L35)。
* 推进后 $V_w$ 用的开区包含在 $\overline{P^+}$ 的类空补。按[平带下侧切口](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/556d5061f6ba8ddf87e684cc077620ae24f5ca06/UniqueCFT/Geometry/Pulse/LineBoostCut.lean#L67)，下侧变为 $q=c$、剖面 $r k_w$，全程非负，在 $[A,L-A]$ 至少为 $c$。对 $P^+$ 内的平面点 $(x,y)$ 及任意切口横坐标 $b$，有
  $$
                  (y-c)(y-r k_w(b))+(x-b)^2>0 .
  $$
  在中央段用 $y\le d<c$，在其余段用 $|x-b|>c$ 和 $r k_w(b)\ge0$。这就是所引几何的严格包含。

用长度 $W$ 的上述测试重复放置，邻间隙 $B=4(t+d)$，令 $n$ 为可放的最大份数。每个 $F_i$ 推进后其余 $F_j$ 均在相应 $\overline{P_i^+}$ 的开类空补中，因各投影横向分离。由真空保持的同一推进，(5) 给
$$
                 I(F_i:V_w F_{<i})\le C_{K,D,a} d^\rho .
$$
有限输出与另一代数的并写作 $V_w F_{<i}$，指保留一个矩阵输出并同时测试 $V_w$。此处也可直接上盖为 (5) 中的全部外部。两边使用同一份 $F_{<i}$，链式公式给
$$
 \begin{aligned}
 N(w,i_0)&\ge I(F_{1:n}:V)-I(F_{1:n}:V_w)\\
    &=\sum_{i=1}^n [I(F_i:V F_{<i})-I(F_i:V_w F_{<i})]\\
    &\ge n [(z-3\beta)W-C_{K,D,a}d^\rho] .
 \end{aligned}
$$
所有矩阵端的信息都有限。在非矩阵的另一端，上式也可由相对熵的边际分解得到，两次分解中的 $I(F_i:F_{<i})$ 恰好相消。

$B/d$ 有只依赖 $D,a$ 的上界。先选 $K$ 充分大使 $zB/W\le\beta$，再选 $d$ 足够大使 (7) 适用，且 $C_{K,D,a}d^\rho/W\le\beta$。最后 $L\to\infty$，$n/L\to 1/(W+B)$。上述下界除以 $L$ 后的下极限至少为 $z-5\beta$，对所有指定的 $w$ 一致。取 $6\beta\le\delta$ 便得 (4)。

## 仍需从原格验证的一向

取 $z=X_*(\log(a/2))/(a/2)$，如[移动直臂](../fixed/kernel.md#每个半径的有限磁读数)。**因[分割错误](../modular/partition.md#分成保留段)，此处还须另证[两矩形的原格近似 (1)](../modular/rate.md#一对长矩形)中完整缺额的上界。** 若已给出这个方向，则在 (1) 下只须沿一列 $D\to\infty$ 有
$$
 J_{\rm mag}(D,D^2,a)\ge
        \liminf_{j\to\infty} J(DN_j,D^2N_j,aN_j)-o(D^2)             \tag{8}
$$
就能使用 (2)。这里的 $J$ 是实际上层与下层的方向平移平均量子互信息。(8) 是**有限输出恢复的下界**。仅知道格点有这些磁读数会给出相反方向的比较。它不要求所有形状、所有单片或所有极限阶次都有相同的互信息。仍未从 XY 原格证明 (8)。
