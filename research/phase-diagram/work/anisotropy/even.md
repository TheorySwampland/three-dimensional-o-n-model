# 正磁化下的偶读数与四分量一臂

**研究推导，待复核。** 取 [两块圆周 (1)](../disorder/four-arm.md#四分量两块圆周在易轴无序区的纵向一臂) 的四分量模型，$\beta\in\mathcal D_4$，起点 $s=q=0$ 时 $m_*=0$。设 $s,q\ge0$，$\beta-q$ 有正下界，参数有固定上界。以 $m(s,q)$ 记施加齐次 $X$ 场后体压强在零处的右导数。本文允许 $m(s,q)>0$。若零场体压强在 $s$ 处对该参数可微，则有
$$
 \boxed{\quad
     \limsup_{L\to\infty}\Pr_{s,q,L}(0\leftrightarrow\partial Q_n)
          \le C_\beta\big(m(s,q)+n^{-1/20000}\big).
       \quad}                                                        \tag{1}
$$
$L$ 取偶环面边长，$Q_n=[-n,n]^3$，开边率为 $1-\exp(-2\beta[X_i X_j]_+)$。常数对上述 $s,q$ 一致。证明只改动[易轴无序区的一臂论证](../disorder/four-arm.md)中使用零磁化之处。下面先说明一个固定角图的路径比较，再给出偶读数混合和零频项的处理。该界将用于[任意弱易轴的定量下界](scale.md)。

## 有限角图中的一条路

在有限区域 $D$ 固定 $a_i\in(0,1)$，用
$$
         (X_i,Y_i)=\sqrt{a_i}(\cos\theta_i,\sin\theta_i)
$$
及作用
$$
         \sum_{i\sim j}\beta(X_iX_j+Y_iY_j)+\sum_i(sX_i^2+h_iX_i).
$$
比较零场和任一非负场，场有固定上界。令 $c_i=|\cos\theta_i|$，$\sigma_i=\operatorname{sgn}X_i$。若 $D$ 沿任一穷竭增大，而固定点处
$$
                \langle c_i^2\rangle_h-\langle c_i^2\rangle_0\to0,
                                                                        \tag{2}
$$
则任意两个固定点 $x,y$ 满足
$$
                \langle X_x X_y\rangle_h-\langle X_x X_y\rangle_0\to0 .
                                                                        \tag{3}
$$
此处 $a$ 是一张固定的整格表，场可随 $D$ 变。下文只用在有限路径上的 $a_i$ 正。

先看任一固定边 $e=ij$。对场强沿直线积分，[单轴振幅的逐键上界](../axis/comparison.md#标量比较)给
$$
  0\le\langle X_i X_j\rangle_h-\langle X_i X_j\rangle_0
          \le C_e(\langle c_i^2\rangle_h-\langle c_i^2\rangle_0).
                                                                        \tag{4}
$$
这里调用的是单位角上的比较。所引证明中，下界只用在指定边的系数 $\beta\sqrt{a_i a_j}$。具体地，在该边一个端点的角振幅减半时，各触边和场的非零 $\sinh w,\cosh w-1$ 的新旧比在统一正紧区间，零项保持为零。单点条件密度界亦不需正下界。再取其式 (3) 中的一条边及带符号比较中的同一条边，即得 (4)，因此 $C_e$ 不依赖穷竭外缘的 $a$。同一论证也可用[单边开启的上界 (4)](../disorder/four.md#一组局部代价)。

下面只对 Ising 符号作一个有限图估计。给定一条不重顶点的固定路径 $P:x\to y$，设路上各键强在 $[l,U]$，$l>0$。其它键与场非负有界。对任意增加键及场的两图，若 $S_{ij}^{0,1}$ 是各自的未截断符号二点，则
$$
          0\le S_{xy}^1-S_{xy}^0
                    \le C_{P,l,U}\sum_{ij\in P}(S_{ij}^1-S_{ij}^0).
                                                                        \tag{5}
$$
先对单项式 $F$ 比较无穷小变化。给 $xy$ 加一条无穷强的边，等于令 $\sigma_x=\sigma_y$，故
$$
 \operatorname{Cov}(F,\sigma_x\sigma_y)
   =(1+S_{xy})(\langle F\rangle^{x=y}-\langle F\rangle)
   \le 2(\langle F\rangle^{P}-\langle F\rangle)
$$
由 Griffiths 成立，最后上标表示把 $P$ 上所有点识别。依次识别各边时，一步的均值增量至多是已识别此前诸边后的该边协方差。此协方差至多是原协方差乘 $C_{P,l,U}$。事实上按[标量比较的两份符号展开](../axis/comparison.md#标量比较)，协方差乘配分平方是各个非负基本因子 $1,\cosh(2w)-1,\sinh(2w)$ 的非负线性组合，每条边在两种副本和差变量中至多有一种非零，因为每点只有一种变量非零。把路上的 $w$ 增为 $w+T$ 至多使这一边的系数乘 $C_{l,U} e^{2T}$。另一方面配分至少增加 $\cosh T$ 倍，故可同时令这些 $T\to\infty$。把 $F$ 取为任一待增的场或边读数，沿直线积分即得 (5)。

回到角图。$c$ 的两份律由 [条件 FKG](../disorder/four-arm.md#活动块中单轴矩的极限) 可作逐点有序的耦合 $c^0\le c^1$。给定两份振幅后，符号键及场逐项有序。对固定路取 $\epsilon>0$，在路上 $c_i^0\ge\epsilon$ 时可用 (5)。这部分的 $S_{xy}^1-S_{xy}^0$ 平均至多为
$$
       C_{P,\epsilon,a}\sum_{ij\in P}
          (\langle X_iX_j\rangle_h-\langle X_iX_j\rangle_0),
$$
因为每处显式振幅也增加且在此事件上有正下界。由 (4) 这趋零。坏事件概率至多为 $C |P|\epsilon$，由有界局部作用下的单点有限能量得到。显式振幅差的期望由 (2) 及有序耦合趋零。最后送 $\epsilon\downarrow0$ 即得 (3)。

## 两点乘积的混合

取[两个方向的边界](../disorder/four-arm.md#两个方向的边界)。上图将活动块外邻设为 $X=1$ 并切断被动块，下图将被动块外邻设为 $Z=1$ 并切断活动块。该文中从 $s$ 可微得出两边 $X_i^2$ 均值极限相同、两边径向律极限一致、共同极限 $P$ 混合的证明均未用 $m(s,q)=0$。具体地，两份径向分布的随机序和
$$
       \langle X_i^2\rangle_a-a_i/2
                  =a_i\langle\cos(2\theta_i)\rangle_a/2
$$
的递增性，迫使两边 $a_i$ 均值差也趋零。同样，$P$ 夹在有限区的上、下图之间，故其角图上、下界 $H_{D,a}^{+,0}$ 满足
$$
                P[H_{D,a}^+(X_i^2)-H_{D,a}^0(X_i^2)]\to0 .
$$
被积式非负，且 $D$ 扩大时不增。因而对 $P$ 几乎每一份 $a$，在每个固定点有 (2)。用刚证明的 (3)，对这些表上的每个固定 $x,y$，上、下图的 $X_x X_y$ 读数之差也趋零。

取任一偶环面聚点 $\pi$，令 $F=X_x X_y$。给定全体 $a$ 和 $D$ 外自旋，$F$ 的条件均值由[任意外角比较](../disorder/four-arm.md#两个方向的边界)至多为 $H^+_{D,a}(F)$。另一方面，$\pi F\ge P H^0_{D,a}(F)$ 由环面先固定半径再删边得到。故条件均值与该上界的一阶平均距离趋零。两处远距的两点乘积读数，先取两个不交的大盒，分别作上述替换，误差至多为这两个一阶平均距离之和。对固定盒的替换读数用 $P$ 的混合，再增大盒子，即得 $F$ 及其反射、平移像的混合。这里没有要求奇次读数混合，也没有假定有序时各个条件符号态唯一。

故原[外部预测 (5)、(7)](../disorder/four-arm.md#纵向二点与外部预测)中涉及 $X_x X_y$ 的部分保持成立。特别地，$F=X_0 X_{d e_1}$ 时
$$
          \operatorname{Var}_\pi\pi(F\mid\mathcal F_R)
                         \le C(1+d)R^{-1/8},\qquad d\le R/2 ,
                                                                        \tag{6}
$$
其中 $\mathcal F_R$ 记录 $Q_R$ 外自旋。

## 保留零频的二点上界

记 $G_L(x)=\langle X_0X_x\rangle$，$V=L^3$。$X$ 场的压强割线及指数 Markov 不等式给
$$
     \limsup_{L\to\infty}
        \left\langle\left(V^{-1}\sum_i X_i\right)^2\right\rangle
                     \le m(s,q)^2 .
$$
确实先固定任意正裕量，取一个充分小的正场控制超过 $m(s,q)$ 加该裕量的事件，另一侧用反号。非零频率上有 $\widehat G_L(p)\le 1/(\beta\lambda_p)$，$\lambda_p=\sum_{j=1}^3(2-2\cos p_j)$。这是通常的周期高斯支配，仅在 $X$ 方向加梯度。为完整起见，把 $X$ 键改写成 $-\beta(X_i-X_j)^2/2$ 与单点项，再在差中减去 $v_i-v_j$。所得配分对 $v$ 的最大值在常数表取到。对表减去常数后，梯度无界使配分趋零。若有非常值的最大表，在最大表中取相等邻对数最多者，用半整反射切开。跨边高斯核在两边变量 $X-v$ 上半正定，其它坐标的跨边指数亦半正定，故将任一半边镜射到另一半所得两表也都最大。原有相等邻对数至多为新两表的平均值，有一条不等跨边时严格小，矛盾。在 $v=0$ 取二阶导即得所述非零频界。

对长度 $d$ 的轴向点列用此界，先固定 $d$ 再取体极限。均值的二阶矩至多为
$$
       m(s,q)^2+C\int_{[-\pi,\pi]^3}
          \frac{\min(1,(d|p_1|)^{-2})}{|p|^2}\,dp
       \le m(s,q)^2+C\frac{\log(2d)}d .
$$
零点外的格点和可趋于积分，因为 $|p|^{-2}$ 在三维局部可积，半径 $\epsilon$ 内非零频的相应归一和至多为 $C\epsilon$。在环面上，轴向 $G_L$ 在距离 $L/2$ 以内非增，由整面、半整面反射 Cauchy 给相邻三点的对数凸性及周期反射对称性即可。于是
$$
     \frac{c_\beta}{d^2}\le \pi(X_0 X_{d e_1})
                   \le m(s,q)^2+C_\beta\frac{\log(2d)}d .
                                                                        \tag{7}
$$
下界照[易轴一臂 (6)](../disorder/four-arm.md#纵向二点与外部预测)用起点各向同性图的下界及半径随机序。

## 回到一臂

[一条边的两臂及远端接合](../disorder/four-arm.md#一臂)只使用 (6)、(7) 的下界、有限能量及给定开边后的簇符号独立性。那里用到二点上界时，仅对轴向点列中的两点读一次同簇概率。将该项用 (7) 代入，取 $W_*=\lfloor n^{1/100}\rfloor$ 和 $l=\lfloor W_*^{1/60}\rfloor$，得到
$$
 \limsup_{L\to\infty}\Pr(0\leftrightarrow\partial Q_n)^2
 \le C_\beta\left[
    m(s,q)^2+\frac{\log^2(2l)}{l}+l^5 W_*^{-1/8}
        + W_*^{42} l^8\sqrt{\frac{\log(2n)}n}\right].
$$
以上各项除 $m(s,q)^2$ 外均至多为 $C n^{-1/10000}$，小尺度调整常数即可。开方得 (1)。
