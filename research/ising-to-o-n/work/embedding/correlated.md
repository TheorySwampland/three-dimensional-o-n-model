# 相关高斯端角的板间代价

沿用[端角比较](cone.md)，没有额外外场。令 $A,B$ 初时全钉到零，$Q_A$ 记 $A$ 上的端荷向量，$T=\mathbb E(\mathbf1^{\mathsf T}Q_A)^2$。取任意实半正定矩阵 $R$，把 $A$ 的角改为按 $N(0,R)$ 积分。令 $P,F$ 分别表示 $B$ 全钉与逐点放开，写
$$
 Z_j(R)=\mathbb E_{\theta\sim N(0,R)} Z_j(\theta)
       =Z_j(0)\mathbb E_j e^{-Q_A^{\mathsf T}R Q_A/2},
 \quad
 \mathcal E(R)=\log\frac{Z_P(0)Z_F(R)}{Z_F(0)Z_P(R)} .
$$
下标 $j$ 的端荷分布取自零端角。这里 $R$ 可以奇异，也无需各项非负。

## 二次型序

有
$$
 0\preceq R\preceq R'
 \quad\Longrightarrow\quad
 0\le\mathcal E(R)\le\mathcal E(R').
                                                                    \tag{1}
$$
在 $R$ 处的任意方向 $H\succeq0$，右导数为
$$
 \partial_H\mathcal E(R)=\tfrac12\operatorname{Tr}H D_R,\qquad
 D_R=\mathbb E_{P,R}Q_A Q_A^{\mathsf T}
      -\mathbb E_{F,R}Q_A Q_A^{\mathsf T}\succeq0,                \tag{2}
$$
下标 $R$ 表示用高斯因子重加权并归一。还有
$$
 \mathbf1^{\mathsf T} D_R\mathbf1\le T .                         \tag{3}
$$

**证明。** 先用 $P$ 下两份独立流，保留[双定向公式](release.md#双定向与配对)的带编号无向重数 $M$。令 $W,W'$ 分别是和向、差向在 $A\cup B$ 上的端荷。两份高斯权相乘后为
$$
 \exp\left[-(W_A^{\mathsf T}R W_A+{W'_A}^{\mathsf T}R W'_A)/4\right].
$$
因此给定 $M$ 时，两套方向仍独立同律，只是公共条件律变了。用 $Q$ 表示一份物理流在 $A\cup B$ 的端荷，对任意实向量 $a,b$，
$$
 \begin{aligned}
 2\operatorname{Cov}_{P,R}((a\cdot Q)^2,(b\cdot Q)^2)
   &=\mathbb E\left[(\mathbb E_M(a\cdot W)(b\cdot W))^2\right]\ge0,\\
 -\operatorname{Cov}_{P,R}((a\cdot Q)^2,\cos(2b\cdot Q))
   &=\mathbb E\left[(\mathbb E_M(a\cdot W)\sin(b\cdot W))^2\right]\ge0 .
 \end{aligned}
$$
取 $a$ 支撑在 $A$，$b$ 支撑在 $B$。让 $2b$ 在 $B$ 各坐标的完整周期上积分，末式给出条件于 $Q_B=0$ 后每个二次型不增，正是 (2)。第一式对 $R$ 的秩一增量给每个二次型读数都不增，沿线段积分得到 (3)。(1) 由 (2) 即得。上述平均有界性来自有限图上箭头总数的所有指数矩。

这里没有断言一般的 $D_R$ 逐项非负。若只知道 (2) 和 (3)，不能直接把 $\operatorname{Tr} R D_R$ 上界为 $T\max_i R_{ii}$。

## 嵌套分组

取从细到粗的分割 $\mathcal P_0,\dots,\mathcal P_k$，每一层是前一层若干块的并。若
$$
 R\preceq R_*:=\sum_{l=0}^k t_l
        \sum_{C\in\mathcal P_l}\mathbf1_C\mathbf1_C^{\mathsf T},
 \qquad t_l\ge0,
$$
则
$$
 \boxed{\quad \mathcal E(R)\le\tfrac12 T\sum_l t_l .\quad}     \tag{4}
$$
由 (1) 只须处理 $R_*$。从细到粗加上各层。加第 $l$ 层时，每块内所有尚留端点给同一个角，这相当于将该块的端点识别。随后给每个块接一条圆周热核边到新端点，热时间从零增加到 $t_l$，最后将这些新端点留给下一层。热时间 $s$ 的边给净流 $q$ 乘 $e^{-s q^2/2}$，而流过该边的净流就是块内原端荷之和。这恰好实现所需的高斯因子。

在每个中间时间，端点为当前各块及 $B$，这是普通铁磁 XY 图的极限。对 $s>0$，用 $m$ 条强度 $m/s$ 的边串联即可，因为对固定 $q$ 有
$$
 \left(\frac{I_q(m/s)}{I_0(m/s)}\right)^m\longrightarrow e^{-s q^2/2}.
$$
将角按 $\sqrt{s/m}$ 缩放并用 $1-\cos t\ge2t^2/\pi^2$ 作支配，即得单边比值 $1-q^2s/(2m)+o(m^{-1})$。有限多个热核的乘子均不超过一，原图端荷矩可作支配。$s=0$ 直接识别端点即可。

在当前块的坐标上，放开 $B$ 的协方差下降矩阵逐项非负，见[逐个释放的末段](release.md#一整板的望远镜化)，取上述极限仍成立。因此该层的导数为块坐标下降矩阵的迹的一半，至多为全部项之和的一半，由 (3) 至多 $T/2$。积分给 (4)。

## 实高斯自由场的限制

设 $A$ 任意嵌入边长 $n=2^k$ 的 $d$ 维离散立方体 $\Lambda$，取自由边界图 Laplace 算子 $L$，$R$ 为 $J^{-1}(n^{-2}I+L)^{-1}$ 限制到 $A$ 的主子阵，$J>0$。允许在精度矩阵上再加任意半正定项。则
$$
 \mathcal E(R)\le\frac{C_d T}{J}
 \begin{cases}
 n,&d=1,\\
 \log^2(2n),&d=2,\\
 1,&d\ge3 .
 \end{cases}                                                      \tag{5}
$$
特别地，三维实高斯自由场在二维截面上的限制只损失常数。这里的维数指辅助高斯场的维数，原 XY 图可以任意。

令 $P_l$ 为边长 $r_l=2^l$ 的二进方块内平均投影，块集记为 $\mathcal C_l$。对任意向量 $f,g$，
$$
 \langle f,g\rangle
 =\sum_{l<k}\langle P_l f,(P_l-P_{l+1})g\rangle
       +\langle P_k f,P_k g\rangle .
$$
记 $E(g)=g^{\mathsf T}(n^{-2}I+L)g$。块内离散 Poincaré 不等式给
$\|(P_l-P_{l+1})g\|_2\le C_d r_l\sqrt{E(g)}$，末层 $\|P_k g\|_2\le n\sqrt{E(g)}$。前者也可逐轴用一维路径上的望远镜和 Cauchy–Schwarz 得到。代入 $\|P_l f\|_2^2=r_l^{-d}\sum_{C\in\mathcal C_l}\langle\mathbf1_C,f\rangle^2$，用权 $w_l=r_l^{1-d/2}$ 的 Cauchy–Schwarz，得
$$
 |\langle f,g\rangle|^2\le C_d E(g)
 \Big(\sum_l w_l\Big)\sum_l w_l\sum_{C\in\mathcal C_l}
         \langle\mathbf1_C,f\rangle^2 .
$$
对 $g$ 取对偶上确界，$f$ 在 $A$ 外补零，(4) 给 $C_d T(\sum_l w_l)^2/J$，即 (5)。这是一条针对相关实高斯角的比较。真实的面内 XY 增边有周期性，尚不能用此处的实高斯精度矩阵直接替换。

## 一般高斯角的对角上界

若不假定任何几何结构，令 $m=|A|\ge1$、$v=\max_i R_{ii}$。在 $v\log(2m)$ 小于绝对常数时，有
$$
 \mathcal E(R)\le C T v\log(2m)+C m e^{-\pi^2/(8v)}.                               \tag{6}
$$
事实上将 $N(0,R)$ 以 $Z_F(\theta)$ 重加权，记所得概率律为 $\nu$。对任意实向量 $a$，高斯积分给
$$
 \mathbb E_\nu e^{a\cdot\theta}
 =e^{a^{\mathsf T}R a/2}
  \frac{\mathbb E_F[e^{-Q_A^{\mathsf T}R Q_A/2}
                   \cos(a^{\mathsf T}R Q_A)]}
       {\mathbb E_F e^{-Q_A^{\mathsf T}R Q_A/2}}
 \le e^{a^{\mathsf T}R a/2}.
$$
因此 $\mathbb E_\nu\|\theta\|_\infty^2\le C v\log(2m)$，逐点指数尾取并再积分即可。

设 $v>0$，取 $U=\{\|\theta\|_\infty\le\pi/2\}$。有 $\nu(U^c)\le2m e^{-\pi^2/(8v)}\le1/2$。由[端角比较](cone.md)以及在 $U$ 上的条件 Jensen 不等式，
$$
 \mathcal E(R)
 =-\log\mathbb E_\nu e^{-F_B(\theta)}
 \le -\log \nu(U)+\tfrac12 T\,\mathbb E_\nu[\|\theta\|_\infty^2\mid U].
$$
这给出 (6)。$v=0$ 时两侧都为零，以极限解释尾项。若 $T$ 很小，可以再与 $m v T/2$ 取较小者，后一上界来自 $R\preceq m v I$ 及 (4)。相比 (5)，(6) 允许任意相关矩阵，但代价中仍有尾项和端点数的对数。

## 去掉独立尾项

在同一小量条件下，适当缩小绝对常数后，实际有
$$
 \boxed{\qquad \mathcal E(R)\le C T v\log(2m).\qquad}           \tag{7}
$$
设 $R_{ii}>0$，记 $R'=R+(Re_i)(Re_i)^{\mathsf T}/R_{ii}$，则 $R\preceq R'\preceq 2R$。相对于 $N(0,R')$，$N(0,R)$ 的密度比是 $\sqrt2\exp(-\theta_i^2/(4R_{ii}))$，因为只将第 $i$ 坐标的方差加倍而不改其余坐标给定该坐标后的条件律。奇异矩阵也同样成立。以 $\nu'$ 表示同一自由板配分函数对新高斯律的重加权，$Z_F(R')\le Z_F(R)$ 由端荷展开得到。利用 $1-e^{-F_B(\theta)}\ge0$，
$$
 \begin{aligned}
 \mathbb E_\nu[(1-e^{-F_B})\mathbf1_{|\theta_i|>\pi/2}]
 &\le \sqrt2 e^{-\pi^2/(16v)}\mathbb E_{\nu'}[1-e^{-F_B}]\\
 &\le\sqrt2 e^{-\pi^2/(16v)}\mathcal E(R')
 \le\sqrt2 e^{-\pi^2/(16v)}m v T .
 \end{aligned}
$$
最后用了 $R'\preceq2mvI$ 及 (4)。零方差坐标无需考虑。逐点取并并在 $U$ 上用[端角估计](cone.md)的式 (2)，得
$$
 1-e^{-\mathcal E(R)}
 \le C T v\log(2m)+\sqrt2 e^{-\pi^2/(16v)}m^2 v T
 \le C' T v\log(2m).
$$
当末项至多 $1/2$ 时取对数即得 (7)，否则 (6) 中的独立尾项已可被主项吸收。

## 各叶子深度不同的树

设 $R_*$ 来自任意一片有限有根森林，根固定为零，每条边独立加一个方差 $s_e\ge0$ 的实高斯角，$A$ 的每个端点取其中一个顶点的角。允许多个端点对应同一点，必要时接零长度叶子。记 $d_i$ 为第 $i$ 个端点到根的路径方差和，等于 $(R_*)_{ii}$。若 $0\preceq R\preceq R_*$，则
$$
 \boxed{\qquad
 \mathcal E(R)\le\frac12\sum_i t_i d_i,\qquad
 \mathcal E(R)\le C\sum_i t_i\min(1,d_i).
 \qquad}                                                       \tag{8}
$$
其中 $t_i$ 用[全固定角的定义](../continuity/torque.md)。两个结论均无需叶子总数或最大深度的小量条件。第一式将 (4) 的最大深度换成了按端点传输加权的深度。

由 (1) 只需处理 $R_*$。对第一式从最大深度向零下降，经过顶点深度时将到达这个点的所有分支识别为共同角。深度参数为 $r$ 时，已启动的端点为 $d_i>r$ 的所有 $i$，沿与该截面相交的树边同时加热，其余原端点依旧硬固定。当前每条活跃边形成一个共同角标签，所有热核由普通铁磁链的极限实现。与 (4) 一样，变化率至多为当前活跃标签至 $B$ 的角曲率之和的一半。这些标签的总曲率不超过 $\sum_{d_i>r}t_i$。事实上，把已启动的原端点也重新硬固定，会使整个 $A$ 侧到 $B$ 的总曲率不减，且使尚未启动的原端点各自的份额不增，见[同时软化的比较](soften.md#任意一组端点同时软化)。重新固定后，树的已用部分只连接同侧固定点，不再影响原图的读数。积分即得第一式。根对应的固定点只在最后一步汇合，不影响积分。

对第二式，将每条 $s_e>0$ 的热核暂以 $m$ 条边串联实现，每条强度 $m/s_e$。起初把所有新增点和全部端点都硬固定，再用[真实路径释放](soften.md#通过真实边完全放开)只保留森林的根。新增点起初到 $B$ 的角曲率为零，且沿每段链的软化长度为 $m\log(1+s_e/m)\le s_e$。取 $m\to\infty$ 得第二式。零长度边直接识别即可。
