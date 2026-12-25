# 一张中段报告上的完整端角配分

沿用[反向角估计](antipode.md)的标准柱、无界曲率纪录 $T$、局部参考 $Q_\lambda$ 和代价 $H_d$。在此页不再给额外真角记录。原端角配分写作 $Z(a,b)$。固定中段报告 $y$，将柱内权乘以
$$
           \exp\left(\sqrt\lambda\sum_{i\in D}y_i\cdot s_i
                                      -\lambda |D|/2\right)
$$
所得配分记为 $Z_y(a,b)$。令 $P_{a,b}$ 为该端角下报告的真实律，$\Gamma$ 为标准高斯。设
$$
   L_y(a,b)=\log\frac{dP_{a,b}}{dQ_\lambda}(y)
      =\log\frac{Z_y(a,b)}{Z(a,b)}-\log\frac{dQ_\lambda}{d\Gamma}(y),
       \qquad B(y)=\sup_{a,b}|L_y(a,b)|.
$$

## 一致误差

任意报告律 $\nu$ 满足
$$
   \boxed{\qquad
    \mathbb E_\nu B(Y)\le
          C\big[H_d+\log(2+T)+D(\nu\Vert Q_\lambda)\big].
            \qquad}                                                  \tag{1}
$$
特别可取匹配高斯、任意实际两端角、这些角的任意混合。后两种情形中熵项至多 $C H_d$。当 $H_d=o(T)$ 时，给出一张这样的报告，以趋于一的概率同时对所有四个角值有
$$
      \log\frac{Z_Y(a,b)}{Z_Y(c,d)}
           =\log\frac{Z(a,b)}{Z(c,d)}+o(T).                           \tag{2}
$$
其中 $c,d$ 在此式为两个角。一切报告后的端角先验重加权，也只使后验密度对无报告时的密度之比落在 $[e^{-2B},e^{2B}]$。这允许连续角和依赖 $R$ 的离散角集。

还可在端角上求一次导数。对任意 $0<\epsilon<\pi$，用圆周距离，有
$$
 \begin{aligned}
       \sup_{a,b}|(\partial_a+\partial_b)L_y|
          &\le C\sqrt{T B(y)},\\
       \sup_{\operatorname{dist}(a,b)\le\pi-\epsilon}
                        |\nabla_{a,b} L_y|
          &\le C_\epsilon\sqrt{T B(y)} .                             \tag{3}
 \end{aligned}
$$
后一式避开反向角。因而在 (2) 的条件下，沿整条同角轨道的导数、离开反向角的各端导数，都有 $o(T)$ 的一致误差。不由此逐点控制二阶导数。

## 降低观测精度后的熵

先证明一个与自旋模型无关的式子。取 $Q=\mathcal N(0,C)$，$0\prec C\preceq K I$。对概率律 $P$ 写 $P'$ 为把样本除以 $\sqrt2$ 后叠加协方差 $I/2$ 的独立高斯所给的律。则任意 $\mu$ 有
$$
      D(\mu\Vert P')\le
             C_K[D(\mu\Vert Q')+D(P\Vert Q)] .                       \tag{4}
$$
若右边有限，取独立 $X\sim Q,N\sim\Gamma$，按 $d\mu/dQ'$ 在 $(X+N)/\sqrt2$ 的值改权。新律下 $X$ 的边缘记作 $R$，$N$ 给定 $X=x$ 的分布记作 $R_x$。则
$$
  D(R\Vert Q)+\mathbb E_R D(R_x\Vert\Gamma)=D(\mu\Vert Q').
$$
将 $x\sim R$ 与 $z\sim P$ 作二次最优耦合。给定 $x,z$ 后，比较 $(x+N)/\sqrt2$ 在噪声 $R_x$ 下的律和 $(z+N)/\sqrt2$ 在标准噪声下的律。条件相对熵为
$$
 D(R_x\Vert\Gamma)+(x-z)\cdot\mathbb E_{R_x}N+|x-z|^2/2
    \le 2D(R_x\Vert\Gamma)+|x-z|^2.
$$
用了 $|\mathbb E_{R_x}N|^2\le 2D(R_x\Vert\Gamma)$。去掉耦合记录只会减熵。再由[高斯输运估计](barrier.md#噪声精度降低一半)
$$
   W_2^2(R,P)\le4K[D(R\Vert Q)+D(P\Vert Q)]
$$
即得 (4)。输运估计对任意有限熵密度可由先截断、再作高斯平滑取极限得到。具体可在白化后对有界支撑的截断律作保持标准高斯的微小噪声混合，熵由数据处理不增，所得光滑高斯混合适用所引证明，最后用输运代价的下半连续性。

在一张由 $n$ 个角对组成的表上取 $P$ 为各角对的双倍精度报告律，$Q=Q_{2\lambda}$，同一矩阵 $A$ 使得 $Q'=Q_\lambda$。$\|I+2\lambda A\|$ 一致有界，$D(P\Vert Q)\le C H_d$ 由[全角估计](antipode.md)。把 $Y\sim\nu$ 按实现 $\max_j|L_Y(a_j,b_j)|$ 的指标及符号分成至多 $2n$ 类，每类的条件律记为 $\mu$。正号类上用
$$
          \mathbb E_\mu L_Y(a_j,b_j)
             =D(\mu\Vert Q')-D(\mu\Vert P')\le D(\mu\Vert Q'),
$$
负号类上改用 (4)。类上的 $D(\mu\Vert Q')$ 加权平均至多为 $D(\nu\Vert Q')+\log(2n)$，故
$$
         \mathbb E_\nu\max_j |L_Y(a_j,b_j)|
           \le C[H_d+D(\nu\Vert Q_\lambda)+\log(2n)] .                \tag{5}
$$
同一证明允许把角对换成任意 $n$ 个具有共同参考及相同双倍精度熵控制的模型。

## 角度网格与导数

对每一个固定的 $y$，把报告中的各场作为附加真实外角，按[双角二次差分](antipode.md#全部削弱历史上的角比较)，有
$$
                       \nabla^2\log Z_y(a,b)\succeq-C T I_2.         \tag{6}
$$
确实，负 Hessian 在任意给定方向上，至多为将全部外角设成零后的同方向曲率。零角矩阵半正定。其第一对角元是左端对右端及全部附加外场的二组曲率。把左端面拆成有界多个直径小于 $cR/10$ 的贴片，余下外角离每片均至少 $cR$。用[较短柱的片比较](../../lee/spectrum.md#较短柱体与纪录半径)，每片至多 $6\mathcal T_l$，其中 $l\asymp cR$ 取够小。右端相同。这给出迹上界 $C T$，与报告值大小无关。原来的 $Z$ 也满足 (6)。

由周期性，每一角导数的绝对值均至多 $C T$。于是在两角环面取间距至多 $1/T$ 的网格，$n\le C(1+T)^2$，(5) 左端加常数就控制连续上确界，得 (1)。

同时改变两角的方向上，$\log Z$ 是常数。由 (6) 向前、向后各走 $h$ 有
$$
      |(\partial_a+\partial_b)L_y|\le 2 B(y)/h+C T h .
$$
对单个角，在距反向角至少 $\epsilon/2$ 处，原始 $\log Z$ 的二阶导数模至多 $C_\epsilon T$。这是因为[两端角零点分解](../../lee/phase/angle.md#相对转角的零点)的每项
$\log(1-p(1-\cos\phi))$，$0\le p\le1/2$，在此区间的二阶导数模至多 $C_\epsilon p$，各 $p$ 之和趋于 $T$。故单角导数同样可取 $0<h\le\epsilon/2$ 作上式估计。令 $h=\sqrt{B(y)/T}$，若超过许可范围即直接用 $C T$，$B(y)=0$ 则显然。得到 (3)。

在[严格指数范围](../endpoint/strict.md)中，$\Lambda_2,\Lambda_3$ 均有界。体积报告甚至可将 $Q_\lambda$ 换成纯噪声 $\Gamma$。这时局部重叠的主项满足 $\lambda^2\operatorname{Tr} A^2\le C|D|/r^3$，因为按距离二进求和只需 $4\Delta<3$。故由重叠的二阶矩公式，双倍精度对纯噪声的相对熵有同一量级。在报告外 $4r$ 以远任意固定真角，重叠上界仍然逐张可用。用这条更强的估计时，(1) 中的真实报告律允许由任意这类角表产生，$Z_y$ 所比较的仍是上文的标准柱。
