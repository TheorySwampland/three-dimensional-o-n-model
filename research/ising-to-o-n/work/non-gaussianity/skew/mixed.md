# 一根空轴的亏损控制全体磁窗的条件累积量

**有限图推导，待复核。** [单轴的同阶比较](../cascade/oneaxis.md#同阶累积量的比较)控制未加场轴自己的读数。利用完整的实锥，还可把已经加场、甚至投影过的所有横轴同时放进任意阶累积量。横轴的条件均值可以非零，不需要已知它们的磁窗。

## 有限图上的混合估计

固定非负窗 $f$，有限图的自旋 $s_i=(X_i,V_i)$ 在实概率律 $\pi$ 下有界。假设对
$$
      Z(x)=\pi\exp\sum_i(-\mathrm i x_{i0}X_i+x_i'\cdot V_i)
$$
有在乘积锥 $\operatorname{Im} x_{i0}>|\operatorname{Im} x_i'|$ 上无零点的实系数多项式紧一致逼近。例如[任意分量的实锥](../../continuity/cone-source.md#实铁磁图)允许 $V_i$ 有实际线性场、负半定二次项。固定 $V_i$ 任意一组正交投影可由负二次项取极限。这里始终假设第一轴无场。

写 $U=\pi X(f)^2,\ D=U^2-\pi X(f)^4/3$。取任意实向量窗
$$
        A_j=\sum_i w_{ji}\cdot s_i,\qquad |w_{ji}|\le f_i ,
$$
第一轴和横轴都可用，允许有号。记 $\kappa_\pi$ 为联合累积量。存在纯数 $C$ 使
$$
 \boxed{\qquad
  \frac{|\kappa_\pi(A_1,\ldots,A_m)|}{m!}
      \le C^m
       \begin{cases}
               U,&m=2,\\
               \sqrt{UD},&m=3,\\
               D^{m/4},&m\ge4 .
       \end{cases}
       \qquad}                                                       \tag{1}
$$
常数不依赖 $N$ 和图的大小。特别，$\pi$ 可以是由外部报告给出的随机后验，各个窗也能逐份选取，只要在该后验中固定。

## 锥方向的比较

令 $e_i=(f_i,0)$，以 $\preceq$ 表示逐点闭锥序。用常数项一的实稳定多项式 $P$ 逼近 $Z$。对闭锥方向 $d$，记
$$
      S_j(d)=-j[t^j]\log P(td).
$$
因为 $P(td)=\prod_\nu(1+\lambda_\nu t)$ 的根均为实数，$S_{2k}(d)=\sum_\nu\lambda_\nu^{2k}$。对开锥方向 $d,b$，任意 $k\ge1$ 有
$$
      \partial_b S_{2k}(d)=-2k[t^{2k-1}]
                     \frac{D_bP(td)}{P(td)}\ge0.                    \tag{2}
$$
右端的有理函数在上半平面虚部非正。事实上固定 $\operatorname{Im}t>0$，$z\mapsto P(td+zb)$ 的根都在下半平面，用在 $z=0$ 的对数导数。故有理函数仅有简单实极点，留数非负，多项式部分至多一次且斜率非正。每个极点项 $c/(t-r)$ 的 $2k-1$ 次系数为 $-c/r^{2k}$，给出 (2)。用连续性即可到闭锥方向。

因此 $0\preceq d\preceq 2e$ 时，
$$
  \begin{aligned}
    S_2(d)&\le 4S_2(e),\qquad S_4(d)\le16 S_4(e),\\
    |S_3(d)|&\le\sqrt{S_2(d)S_4(d)},\\
    |S_m(d)|&\le S_4(d)^{m/4}\qquad (m\ge4).
  \end{aligned}
$$
后两行是根倒数上的 Cauchy 和幂范数比较。令 $P$ 趋于 $Z$，$S_2(e)$ 趋于 $U$，$S_4(e)$ 趋于 $D/2$，因为 $X(f)$ 的特征函数为实偶函数，四阶累积量为 $-3D$。将 $S_j$ 同样定义到 $Z$ 后，这些式子给 $d$ 对应的读数
$$
               L(d)=\sum_i(-\mathrm i d_{i0}X_i+d_i'\cdot V_i)
$$
的对角估计，$\kappa_\pi(L(d),\ldots,L(d))=-(m-1)!S_m(d)$。

对 $0\preceq d_j\preceq2e$，用极化
$$
      m!\,\kappa_\pi(L(d_1),\ldots,L(d_m))
         =\sum_{S\subseteq\{1,\ldots,m\}}
                (-1)^{m-|S|}\kappa_{m,\pi}
                         \left(L\left(\sum_{j\in S}d_j\right)\right).
$$
右侧方向都在 $0$ 与 $2m e$ 之间，按齐次性多付 $m^m$。由 $m^m/m!\le e^m$，极化只需在 (1) 放大纯数 $C$。一般实窗 $w_j=(a,v)$ 的第一轴部分可写成
$\mathrm i L((a_+,0))-\mathrm i L((a_-,0))$，其中 $a_\pm$ 是正负部。横轴部分为
$L((f,v))-L(e)$。所用各方向均在上述序区间内，故再乘 $4^m$ 即证 (1)。

## 给定报告后的结论

设原图 $\mu$ 有 $U_\mu=1$，给出任意使上述条件成立的报告，写 $\pi$ 为相应后验。恒有
$$
      \epsilon=\mathbb E D_\pi
              =D_\mu+\operatorname{Var} U_\pi .
$$
第一轴的 $2p$ 次磁矩至多是 $(2p-1)!!$，见[单实轴磁矩](../traceaxis/tilt.md#与普通源相同的交错)。故 $U_\pi$ 的任意固定阶矩一致有界，由 $0\le D_\pi\le U_\pi^2$，(1) 中的上界也有任意固定阶一致矩。当 $\epsilon\to0$，取任意固定 $m\ge3$，则
$$
       \sup_{|w_{ji}|\le f_i}|\kappa_\pi(A_1,\ldots,A_m)|
                         \longrightarrow0
                 \qquad\text{于每个有限的 }L^p.                     \tag{3}
$$
这里的上确界逐份计算。在有限维紧窗集上读数连续，故可测。按矩和累积量的分拆公式，给定报告后任意固定阶的中心矩都等于用**同一后验的协方差**作高斯收缩，误差也有 (3) 的一致收敛。相应实际概率下的任一联合极限里，保留任意紧的报告可见资料并把相应条件协方差一并保留，给定这些资料及协方差后，磁窗减条件均值的残差是联合高斯。确实可对每组有限阶矩先乘任意有界连续的资料测试，利用一致矩过极限，所得正是该条件下的高斯矩；对几乎处处的每份条件律，高斯矩决定分布。

例如使用[固定 $X(f)^2$ 预测的直线报告](../cascade/oneaxis.md#终局圆周)，或[先读一次磁窗](../../continuity/last-axis.md#同时记录所有正交坐标)再作该报告，在 $D_\mu\to0$ 及前段 $\operatorname{Var} U_\pi\to0$ 时刚好满足条件。直接作前者时，不需要已把横轴磁窗判定出来。这里没有把横轴的后验协方差换成原图，也没有把它们的条件均值置为零。

## 任意横场下的混合四点

特别地，不必先取极限。对 $A,B$ 为满足窗界的两枚横轴读数，由 $X$ 翻号，
$$
       |\operatorname{Cov}_\pi(X(f)^2,(A-\pi A)(B-\pi B))|
                                      \le C' D_\pi.                  \tag{4}
$$
再由 (1) 的三阶式，
$$
       |\operatorname{Cov}_\pi(X(f)^2,AB)|
                  \le C'D_\pi+C'(|\pi A|+|\pi B|)\sqrt{U_\pi D_\pi}.
$$
因此对于固定横轴及固定受控窗 $A$，即使一次条件预测不小，原图与后验都满足条件时，也有
$$
       |\operatorname{Cov}(U_\pi,\pi A^2)|
                \le C''\left[\epsilon+
                    \sqrt{\epsilon\ \mathbb E[(\pi A)^2 U_\pi]}\right].
$$
此处根号内的乘积 $(\pi A)^2U_\pi$ 一起取期望。确实把全协方差的另外两项分别用原图的 (4) 和上一式控制，再作 Cauchy。这个估计只用于保留锥的资料。如[固定时间轴的限制](rigid.md#细化确定剂量的代价)所示，单独的无迹振幅报告不属于此类。
