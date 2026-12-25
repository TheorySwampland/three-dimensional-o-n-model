# 开链终点距离的任意阶真实热响应

三维最近邻单位球面，$N\ge2$，$\beta$ 在有序集内任意紧区间。写 $D=\partial_\beta$，$\mathcal D=\beta D$，场 $h=R^{-2}\downarrow0$，沿用[任意阶变温](smoothness.md)的 $M,m,\rho,A$。记
$$
      \lambda=m/\rho,\qquad
      Y_\lambda(u)=\frac{\exp(-\sqrt\lambda |u|)}{4\pi |u|},\qquad
      K_h(x)=\mu_h(Y_0Y_x).
$$
$Y$ 是任一横轴。以下推导待复核。

## 终点

在有限偶周期图，$B$ 表示实配对图的全部普通边副本数。给原点处的一个真实场腿作标记，将标记数用作权重并归一，记此律为 $\mathbb P^\circ$，从该腿出发的链终于另一场腿，终点位置记为 $x$。在此基础上再给终点位置乘非负权 $f(x/R)$ 并归一，记为 $\mathbb P^f$。$f$ 可以是光滑紧支函数或实多项式，均要求非负且不恒零。还可将 $f$ 换成限制 $x$ 等于给定格点的事件。固定 $h$ 后先送周期边长到无穷，位置按周期最短代表取，极限中的标记配分归一量为
$$
         P_h(f)=h\sum_x f(x/R)K_h(x),\qquad P_h(1)=M .
$$
确实指定的首尾场腿提出来后对应横轴的两枚标签，余图不变，见[终止与继续](stop.md#所有位置一起计数)。此处将首枚标记共有的 $h$ 约去。

对任意固定阶 $j\ge0$，有
$$
 \boxed{\begin{aligned}
       D^j P_h(f)
           &=D^j\!\left[A\int_{\mathbb R^3}
                               f(u)Y_\lambda(u)\,du\right]
                                      +O_\epsilon(R^{-1+\epsilon}),\\
       R\,D^j K_h(x)
           &=D^j[A Y_\lambda(x/R)]+O_\epsilon(R^{-1+\epsilon}).
 \end{aligned}}                                                     \tag{1}
$$
第二行在 $x/R$ 属于不接触原点的固定紧集上一致。$D$ 不作用于位置及场。特别标记链的位移 $x/R$ 在极限中有密度 $\lambda Y_\lambda$。微分极限同样成立，包含整个位移的任意固定阶矩。

写 $\kappa_j^f(B)$ 为在给定终点权下的第 $j$ 阶副本数累积量，$\kappa_j(B)$ 为未标记版本。任意 $j\ge1$，
$$
 \boxed{\quad
    \lim_{L\to\infty}\big(\kappa_j^f(B)-\kappa_j(B)\big)
       =\mathcal D^j\log\!\left[A\int f(u)Y_\lambda(u)\,du\right]
                                      +O_\epsilon(R^{-1+\epsilon}).
 \quad}                                                             \tag{2}
$$
给定唯一终点 $x$，右边改为
$$
              \mathcal D^j\log A
                  -\frac{|x|}R\,\mathcal D^j\sqrt\lambda
                                      +O_\epsilon(R^{-1+\epsilon}).
                                                                    \tag{3}
$$
特别是所有终点合并给出的主项为 $\mathcal D^j\log m$，按一根坐标的位移平方乘权时为 $\mathcal D^j\log\rho$。两种读数的差精确测出扩散尺度 $\rho/m$ 的对数温度导数。三式均没有给单侧符号。

## 频率与空间

采用 Fourier 变换 $\widehat f(p)=\int f(u)e^{\mathrm i p\cdot u}\,du$。由[低频热响应 (3)](smoothness.md#结论)，对任意精度 $\epsilon>0$ 可取 $\delta>0$，有
$$
      R^{-2} D^j Q_h(p/R)
             =D^j\frac{A}{\lambda+|p|^2}
                             +O_\epsilon(R^{-1+\epsilon}),
                                      \qquad |p|\le R^\delta .       \tag{4}
$$
在固定 $p$ 紧集还可取任意固定阶 $p$ 导数，只损失任意小幂，由[频率插值](motion.md#体量与插值规则)。所有频率上左边有统一的 $R$ 的多项式界，次数可依赖 $j$。于是对 $f$ 为多项式可直接微分 (4)，$f$ 光滑紧支时将其 Fourier 逆变换代入 $P_h(f)$，在 $|p|>R^\delta$ 用任意次尾。由 $(\lambda+|p|^2)^{-1}$ 的逆变换为 $Y_\lambda$，得到 (1) 首行。

给出从 (4) 到点值的细节。取 $0<\theta<\delta/2$，$b=\lfloor R^{1-\theta}\rfloor$。按[三个方向的高阶反射差分](mixed.md#从谱回到局部交矩)，翻转交换格轴后，沿 $\mathbf e_1,\mathbf e_1+\mathbf e_2,\mathbf e_1+\mathbf e_3$ 分别用
$$
                  S_v=I-(I-w*_v)^a
$$
作用，$w$ 为长度 $b$ 的光滑紧支采样概率，$a$ 是可任取的固定正整数。乘积记作 $S$，其 Fourier 乘子在基本盒内至多为 $C_{a,P}(1+b|k|)^{-P}$，$P$ 任意。对 $|x|\asymp R$ 且最大坐标在第一轴时，
$$
      |(I-S)K_h(x)|\le C_a R^{-a\theta}.
$$
这是因为三个方向的同向 $a$ 阶格点差分在所用区域由反射转移算子给 $C_a R^{-a}$，三轴的选择使距反射面都有 $cR$ 的余地。在略大有序紧区间内，$D^l K_h(x)$ 的粗上界为 $C_{l,\epsilon}R^{3l/2+\epsilon}$，由[每点插入能量的矩](slope.md#提取刚度)去掉位置和即可。故对 $(I-S)K_h(x)$ 在温度变量用 $2j$ 阶差商插值，$j>0$ 时得
$$
        |(I-S)D^j K_h(x)|\le C_{a,j,\epsilon}
                                  R^{-a\theta/2+3j/2+\epsilon}.
$$
取 $a$ 充分大，以上余量在乘 $R$ 后可小于 $R^{-2}$。

对平滑部分按 Fourier 逆变换，变量取成 $p=R k$。$R S D^j K_h(x)$ 用的谱为 (4) 的左边乘 $\widehat S(p/R)$，$|p|>R^\delta$ 的部分为任意负幂小量。低频的替换总误差至多 $C_\epsilon R^{-1+\epsilon}(R/b)^3$。对 (4) 右边的连续核也作同一平滑，其代价至多 $C_a(b/R)^a$，因为 $x/R$ 离原点有正距离。说明连续逆变换中的高频尾：$\widehat S(p/R)$ 是离散平移的乘子，故在整个实空间有界且每次微分给出一份 $O(b/R)$，不要求在其它周期基本盒仍衰减。在 $|p|\ge R^\delta/2$ 用光滑截断，沿 $x/R$ 方向反复分部。也可把 $S$ 展成系数绝对和有界的各个平移，每个平移后的位置仍远离原点，因而每次分部只需微分连续谱及截断，在半径 $r$ 的二进环带上积分至多 $C_l r^{1-l}$。故可忽略全部连续高频尾。先定目标损失再缩小 (4) 的损失和 $\theta$，得到 (1) 第二行。

## 真实副本计数

给普通边重数的总和 $B$ 加参数 $t$，就是把 $\beta$ 换成 $\beta e^t$。在有限盒对标记与未标记配分比的对数作 $j$ 阶微分，恰为两份累积量之差。固定 $h$ 先取体量，对 $f$ 为多项式仍可用[相对位置尾](motion.md#体量与插值规则)。所得为 $\mathcal D^j\log P_h(f)$，指定单点时同样为 $\mathcal D^j\log K_h(x)$。各自归一后的极限一致离零，故由 (1) 得 (2)、(3)。例如 $f(u)=u_1^2$ 时 $P_h(f)=2\rho(h)$，与[刚度的温度导数](slope.md#结论)吻合。
