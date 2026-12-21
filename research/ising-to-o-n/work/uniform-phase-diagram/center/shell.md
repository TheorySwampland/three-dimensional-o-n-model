# 只留一根无场轴时的内外压强比较

取任意有限整数 $N\ge 2$。在[单轴有限图](../boundary/axis.md#两份实场)中写 $s_i=Y_i e+V_i$，$V_i\perp e$。给图加同一轴上的非负场 $b_i Y_i$。实指数为

$$
 \sum_{\{i,j\}}\left[J_{ij}Y_i Y_j+V_i^{\mathsf T}L_{ij}V_j\right]
   +\sum_i \left[b_iY_i+H_i\cdot V_i-V_i^{\mathsf T}A_i V_i\right],
 \qquad J_{ij}\ge\|L_{ij}\|_{\mathrm{op}},\qquad A_i\succeq 0 .
$$

原图的 $H_i$ 可任意，不用同号或共线。本页允许在一个内区以外的辅助点上取两值先验 $\pm e$。以下为研究推导，待复核。

## 只转内源

分 $b=u+v$，两项逐点非负。取同 $e$ 垂直的一根单位轴 $a$，$X_i=a\cdot s_i$。取实函数 $f$ 在 $u$ 的支撑为一，在 $v$ 的支撑为零。假设 $f_i\ne 0$ 的点都是无额外场和惩罚的原球面点，且接触这些点的边为各向同性铁磁。更一般地只需原作用在 $X,Y$ 平面上是各向同性铁磁，$H_i,A_i$ 不用该平面，在所转点上参考测度保持旋转。

记 $K^\circ$ 为[实场标记路](../../continuity/real-wick.md#被标记的一条路)，路上每一步用标量 $J_{ij}$。则

$$
 \boxed{\quad
    0\le u^{\mathsf T}K^\circ v
     \le \sum_{\{i,j\}}J_{ij}(f_i-f_j)^2,\qquad
    |\operatorname{Cov}(u\cdot Y,v\cdot Y)|
                              \le u^{\mathsf T}K^\circ v .
 \quad}                                                            \tag{1}
$$

对两值辅助点，以下涉及 $K^\circ$ 的计算可在取惩罚趋于无穷前完成，只把实际自旋协方差的上界传到极限。

事实上[实场协方差界 (1)](../../continuity/real-wick.md#被标记的一条路)给出 $K^\circ$ 逐项非负、支配任意两个单点单位分量之间的协方差绝对值。另有

$$
                         \langle Y_i\rangle=(K^\circ b)_i .           \tag{2}
$$

在球面配对中跟随 $Y_i$ 这枚外腿，沿途只能用 $Y$ 边，最后必到一枚 $b_jY_j$ 场腿。将该腿抽出，其余图即为两外腿彼此连接的展开。抽取抵消了场展开的相应阶乘，二次项和 $H_i$ 仅在余图中出现。逐坐标取绝对值后幂级数仍收敛。这是[标记核末腿公式 (1)](../../continuity/probe-field.md#一只留一个方向的两端比较)在此类图上的证明，没有把 $K^\circ$ 当作某个真实空轴的二点。

让 $u$ 转到 $\cos\theta\,e+\sin\theta\,a$，记对数配分为 $P(\theta)$。由 (2) 得

$$
 -P''(0)=u^{\mathsf T}K^\circ b-\operatorname{Var}(u\cdot X)
                         \ \ge\ u^{\mathsf T}K^\circ v .
$$

逐点作角度 $f_i\theta$ 的变量替换，场恢复原向。负二阶导数只剩
$\sum_{\{i,j\}}J_{ij}(f_i-f_j)^2\langle X_iX_j+Y_iY_j\rangle$
减去一次导数的方差。故得 (1)。特别是 $v$ 的外面再有横向场时，不需在那些点也有一根共同空轴。由 (2) 还可把 (1) 第一项的上界与 $\sum_i u_i,\sum_i v_i$ 同时取小。

## 任意深内磁窗

回到三维最近邻单位球面，固定 $\beta>0$ 及 $m_*=0$。记唯一平移不变态为 $\pi$，$p(t)$ 为齐次场 $tY$ 每点压强相对于零场的增量，$M(t)=p'(t)$。令 $\lambda$ 为[可沿 $e$ 逼近的零场态](../boundary/axis.md#一根轴下的可逼近态)。对任意平移的 $Q_R=[-R,R]^3$，$R\ge 2$，任意 $0\le a_i\le 1$ 支在 $Q_R$ 内，

$$
 \boxed{\quad
   \left|\log\lambda\!\left(e^{\sum_i a_iY_i}\right)
          -\log\pi\!\left(e^{\sum_i a_iY_i}\right)\right|
                              \le C_{\beta,N}R\log^2(2R) .
 \quad}                                                            \tag{3}
$$

这是[零场四图比较](../../ising-ii/center.md#任意内图变更的自由能比较)的单轴版本，允许外部有占满 $e^\perp$ 的实场和各向异性边。

先在两份有限图上比较，假定直到 $Q_{3R}$ 都为原格，取 $U=\partial Q_{2R}$ 为最大范数恰为 $2R$ 的内层。在每张图加 $u=s a$ 及 $v=t\mathbf{1}_U$ 两份 $Y$ 场，对数配分记为 $P(s,t)$。令 $f$ 在 $Q_R$ 以内为一，至 $U$ 线性降为零，在更外处为零。由 (1) 和 (2)，

$$
         |st\,\partial_s\partial_t P(s,t)|
                    \le C\min(R,sR^3,tR^2)\qquad (s,t>0).
$$

在 $0<s\le 1,\ 0<t\le R^4$ 上按 $ds\,dt/(st)$ 积分，右边至多 $CR\log^2(2R)$。例如写成 $CR$ 乘
$\int_0^1\mathbf{1}_{sR^2\ge q}\mathbf{1}_{tR\ge q}\,dq$
再积两个对数。故 $P(1,0)-P(0,0)$ 与 $P(1,R^4)-P(0,R^4)$ 的差已受所需上界控制。

强场下 $U$ 上各点到 $e$ 的平均弦长为 $O(R^{-2})$，在有无内源时都成立。事实上给定其余点后只有有界邻场扰动，单点估计由积分权
$e^{-R^4 w}[w(2-w)]^{(N-3)/2}\,dw$，$w=1-Y_i$，直接得到。给定 $U$ 上构形 $x$，内图配分相对于将 $x$ 换成全部 $e$ 后的配分，其对数差至多 $C\sum_{i\in U}|x_i-e|$。在有无内源的两份强场边缘间用 Jensen 从上下夹住对数配分差，得它与边界全固定为 $e$ 的内图增压之差为 $O(1)$。具体地，若 $B(x)$ 是给定 $x$ 后的内图增压，则两份边缘的密度比为 $\exp(B(x)-[P(1,R^4)-P(0,R^4)])$，所以该括号内的量介于这两份边缘对 $B$ 的平均之间。固定后的内图两张图完全相同，即得 (3) 的有限图式。逼近时先取定 $R$，把这个有限邻域的参数改成极限值只损失 $o(1)$，再用偶周期图逼近 $\pi$ 即可。

## 固定根与整盒

对任意点 $i$ 和 $0<t\le 1$，有

$$
 \boxed{\quad
    0\le \sum_{x\in Q_R}\lambda(Y_iY_x)
        \le \lambda\left|\sum_{x\in Q_R}Y_x\right|
        \le C_{\beta,N} R^3\left[M(t)+\frac{\log^2(2R)}{tR^2}\right] .
 \quad}                                                            \tag{4}
$$

首项用给定 $V$ 后的自由符号正性。对 $S_R=\sum_{x\in Q_R}Y_x$，$Y$ 反号及 Jensen 给出
$t\lambda|S_R|\le \log 2+\log\lambda(e^{t S_R})$。由[零场反射铺满](../../continuity/massless-square.md#四每点压强与大盒)和 (3)，末项的对数至多
$|Q_R|p(t)+CR\log^2(2R)$。用 $p(t)\le tM(t)$ 即证。

再取一个任意的 $0<b\le 1$，记 $\chi(b)=M(b)/b$。用 $\chi$ 随场不增，在 (4) 取
$t=\max(b,\log(2R)/(R\sqrt{\chi(b)}))$，得

$$
     \sum_{x\in Q_R}\lambda(Y_iY_x)
           \le C R^3\left[M(b)+\frac{\log(2R)}{R}\sqrt{\chi(b)}\right] .
                                                                    \tag{5}
$$

第二候选超过一时直接用平凡上界，因 $\chi(b)\ge\chi(1)>0$，可增大常数。式 (5) 将一个根的非平稳相关和改成齐次模型在任意另一场强下的磁化率，见[两场尺度判据](scale.md)。
