# 匹配高斯参考下的同向凸性与随机间隙

设 $U$ 为有限维有界随机向量，取另一个高斯输入 $V\sim N(0,A)$，$A\succeq0$。允许 $A$ 退化，不要求 $U$ 与 $V$ 的均值或协方差相同。取逐坐标非负精度 $\tau$，写 $D_\tau=\operatorname{diag}(\tau)$，$Z$ 为独立标准高斯，令 $P_\tau,Q_\tau$ 分别表示 $D_\tau^{1/2}U+Z,D_\tau^{1/2}V+Z$ 的律。本文研究

$$
       F_q(\tau)=\int\left(\frac{dP_\tau}{dQ_\tau}\right)^q dQ_\tau,
                            \qquad q>1.
$$

## 曲率下界

对 $c\ge 2q\|A\|_{\rm op}$、$c>0$，有

$$
 \boxed{\qquad
  (u_i)_i\longmapsto F_q\big((-c^{-1}\log(1-u_i))_i\big)
       \quad\text{沿任一非负方向凸且不减}.\qquad}       \tag{1}
$$

取 $A=0$ 时直接有原精度表上的[凸性](../../non-gaussianity/curvature/renyi.md#有限维精度凸性)。这里的变量变换允许在 $A\ne0$ 时扣去匹配的二阶信号。

以纯噪声布朗运动 $W_i(\tau_i)$ 表示报告的充分统计量。相对纯噪声的两份密度为

$$
 f=\mathbb E_U e^{W\cdot U-U^{\mathsf T}D_\tau U/2},\qquad
 g=\mathbb E_V e^{W\cdot V-V^{\mathsf T}D_\tau V/2}.
$$

记对应后验均值 $m,n$，后验协方差 $C,H$，$R=m-n$，$M=f^q g^{1-q}$，$b=q(q-1)/2$。高斯条件公式给 $0\preceq H=A^{1/2}(I+A^{1/2}D_\tau A^{1/2})^{-1}A^{1/2}\preceq A$。单独增加坐标 $j$ 的时间，

$$
 \begin{aligned}
 dM/M&=(q m_j+(1-q)n_j)\,dW_j+bR_j^2\,d\tau_j,\\
 dm_i&=C_{ij}(dW_j-m_j\,d\tau_j),\qquad
 dn_i=H_{ij}(dW_j-n_j\,d\tau_j).
 \end{aligned}
$$

这些等式由指数鞅及商法则直接给出。固定维数和紧精度区间，$g\ge\det(I+A^{1/2}D_\tau A^{1/2})^{-1/2}$，$m,C$ 有界，$n=HW$，故各步取期望求导合法，零端点取右导数。于是

$$
 \begin{aligned}
  b^{-1}\partial_i F_q &=\mathbb E_0 M R_i^2 ,\\
  b^{-1}\partial_j\partial_i F_q
   &=\mathbb E_0 M\big[(C_{ij}-H_{ij})^2
        +2R_iR_j((q-1)C_{ij}-qH_{ij})+bR_i^2R_j^2\big].
 \end{aligned}                                                       \tag{2}
$$

对任意 $v_i\ge0$，式 (2) 中第一项乘 $v_i v_j$ 求和非负，其余三项中的两个正项也是如此。负项的绝对值至多为 $2q\|A\|_{\rm op}\sum_i v_i^2R_i^2$。因此
$$
    \partial_v^2F_q\ge-2q\|A\|_{\rm op}\sum_i v_i^2\partial_i F_q .
$$
由于 $\tau_i=-c^{-1}\log(1-u_i)$ 沿任意直线满足 $\tau_i''=c(\tau_i')^2$，得 (1)。这里只沿非负方向。(2) 中的 $C-H$ 可以不定，其逐项平方不能直接作为半正定矩阵使用。

## 随机间隙

以下给一条从有间隙报告推回整盒的充分条件。设模型依赖实数 $R\to\infty$，格步为 $1/R$，所有报告坐标都位于固定有界长方体，$\|A\|\le C$。固定 $T>0$。在某固定 $q\in(1,2]$ 下，设存在 $0\le\sigma,\eta<1$，满足

* 对等精度整盒，$\log F_q(2T)\le C_T(1+R^\sigma)$。
* 对时间厚度至多 $l$、两两时间间隙至少 $b$ 的保留带，所有带上统一精度 $2T$，其余坐标精度零，$\log F_q\le C_{T,l,k}(1+b^{-\eta})$。这里 $l>0$ 固定，可任意小，带数只需覆盖下段中由总盒和 $l$ 决定的固定上限 $k$。

则原精度的整盒满足
$$
                   \boxed{\qquad\sup_R F_q(T)<\infty.\qquad}         \tag{3}
$$
这一步用同一个 $q$，每个候选间隙独立决定是否擦去。所有间隙同时使整盒分成短带的事件不要求有固定概率一。

取 $c>0$ 使 (1) 成立。沿时间以宽度 $l/2$ 分块，在每个内部切点附近选宽度不超过 $l/8$ 的小区间，不同切点的小区间不交。给每个小区间安排不交的候选间隙，依次宽度 $b_i=\kappa i^{-d}$，其中
$$
         d>1,\qquad d\max(\sigma,\eta)<1 .
$$
$\kappa$ 足够小使总宽度容下。每处只使用前 $m=\lfloor(\kappa R/8)^{1/d}\rfloor$ 个间隙，每个间隙的格层数至少为宽度乘 $R$ 的一半。按格点的时间位置决定属于哪个间隙，端点可取半开。模型足够大时 $m\ge1$。

在候选间隙之外把精度增到 $2T$。在每个间隙上独立地把精度改为零或 $2T$，删除概率 $p\in(0,1)$ 由
$$
               1-e^{-cT}=(1-p)(1-e^{-2cT})
$$
决定。每次对整个间隙一起用 (1)，再对互不重叠的间隙迭代，得 $F_q(T)\le\mathbb E F_q(\tau_{\rm random})$。较大的精度不会减小 $F_q$，故在每个切点附近只保留第一道成功的删除，其后的删除均可撤掉。

若某一个切点没有成功删除，概率至多 $k(1-p)^m$。此时用整盒上界，因 $m\asymp R^{1/d}$ 且 $1/d>\sigma$，其期望贡献一致有界。否则记各处第一道成功间隙的最大序号为 $j$。保留带之数仍不超过固定的切点数加一，厚度小于 $l$，间隙至少为 $b_j/2$。所得期望贡献至多
$$
    \sum_{j\ge1} k(1-p)^{j-1}\exp(C_{T,l,k}(1+j^{d\eta}))<\infty .
$$
这证明 (3)。候选间隙的数目可以随格点数增加，成功后实际使用的间隙数始终固定。若只保留一个切点，也得到相同结论的两段版本。

## 粗整盒上界

设 $U=(a^{3/2}\phi_a(i a))_i$ 是三维磁场的格胞坐标，$a=1/R$，取两实分量。令 $A=\mathbb E UU^{\mathsf T}$，假定在固定稍大立方体内的单分量二点
$$
         0\le g_a(x,y)\le C(|x-y|+a)^{-\alpha},
                      \qquad 3/2<\alpha<2 .
$$
则对充分接近一的固定 $q>1$，第一项粗整盒上界可取 $\sigma=2\alpha-3$。

确实，先用[纯噪声薄带证明](report.md#一薄带给出大精度下的一点可积性增益)估计 $\int f^{1+\epsilon}$。宽 $l$ 的带及镜像上，协方差的算子范数由行和控制在 $C l$，因为二维片层行积分一致有界。跨镜像迹在固定间隔下一致有界，二次迹至多 $C R^{2\alpha-3}$，由球壳求和即可。固定 $l$ 足够小，原证明给
$$
              \log\int f^{1+\epsilon}\,d\gamma\le C_T R^{2\alpha-3}
$$
对精度 $2T$ 成立，这里 $f$ 是真实报告对纯噪声的密度。写 $g$ 为匹配参考对纯噪声的密度。对任一固定 $s>0$，以 $\lambda_i$ 表示 $2T A$ 的特征值，
$$
 \log\int g^{-s}d\gamma
   =\tfrac12\sum_i\left[s\log(1+\lambda_i)
           -\log(1+s\lambda_i/(1+\lambda_i))\right]
   \le C_{s,T}\operatorname{Tr}A^2 .
$$
最后用有界谱上的二阶 Taylor 估计。对 $f^q g^{1-q}$ 应用 Hölder，取 $1<q<1+\epsilon$ 即得。匹配参考的一阶迹不进入此界。

上面的随机间隙步骤还需带间信息的增长指数严格小于一。[镜像的近面代价](mirror.md)给出一段这一估计可用的磁指数范围。
