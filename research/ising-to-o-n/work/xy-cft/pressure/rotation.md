# 匹配高斯的旋转 Fisher 界

以下是有限维恒等式与估计，研究推导，待复核。它允许磁报告对纯噪声的熵因二点平方和而发散。只须控制对一份旋转不变的匹配高斯的相对熵。应用对象见[两个端点角](../charge/report.md)。

设 $S$ 是任意有界实随机向量，$Y_t=\sqrt t\,S+N$，$N$ 为独立标准高斯。取实反对称矩阵 $J$，$\|J\|\le1$。取半正定 $A$，满足 $AJ=JA$，不要求它是 $S$ 的实际协方差。设
$$
 \begin{gathered}
  B_t=I+tA,\qquad Q_t=B_t^{-1},\qquad L_t=I-Q_t,\qquad
  P_t=\mathcal L(Y_t),\\
  D(t)=D\big(P_t\,\big\Vert\,\mathcal N(0,B_t)\big).
 \end{gathered}
$$
令 $I_J(t)$ 是 $\exp(uJ)Y_t$ 在 $u=0$ 处的 Fisher 信息。则对任意 $t>0$，
$$
      \boxed{\qquad
       I_J(t)\le 24(1+3t\|A\|)^2\,D(3t).
      \qquad}                                                       \tag{1}
$$
常数与维数、信号支撑半径及 $\operatorname{tr} A^2$ 无关。若物理信号为原格点的所有指定位点自旋除以 $\sqrt{X_R}$，可用同一归一化的零外场单份二点矩阵为 $A$。其行和给算子范数界，两色相同保证与同时旋转对易。

## 一　从旋转得分中消去二次项

在精度 $t$ 下简写 $B,Q,L$。相对标准高斯 $\gamma$，令
$$
       f=dP_t/d\gamma,\quad
       g=\nabla\log f,\quad H=\nabla^2\log f,\quad k=g-Ly .
$$
$g=\sqrt t\,\mathbb E[S\mid y]$，$H=t\operatorname{Cov}(S\mid y)\succeq0$。$k$ 正是相对匹配高斯的对数导数。置
$$
                         U=BJ k .
$$
由于 $BJ$ 反对称而 $H-L$ 对称，$\operatorname{div} U=0$。对 $P_t$ 的带权散度取负，得到
$$
     (y-g)\cdot U-\operatorname{div}U
      =(Qy-k)\cdot BJ k
      =y\cdot J k=y\cdot J g .
$$
最右正是旋转得分。这里左乘 $B$ 用于准确消去 $k$ 与匹配高斯产生的交叉项。

对 $P_t$ 两次分部积分得
$$
 I_J(t)=\mathbb E\big[U^{\mathsf T}(I-H)U
                   +\operatorname{tr}((BJ(H-L))^2)\big]
       \le \|B\|^2\mathbb E[|k|^2+\|H-L\|_{\rm HS}^2].              \tag{2}
$$
具体地，记 $\partial_i^*=-\partial_i+y_i-g_i$，对 $\sum_i\partial_i^*U_i$ 的平方先移一个导数，用
$[\partial_j,\partial_i^*]=\delta_{ij}-H_{ij}$，再移回剩下的伴随导数，得到 $\sum_{i,j}(\partial_i U_j)(\partial_j U_i)$。这个迹未必非正，以上用 Hilbert–Schmidt 范数控制。固定维数和有界信号下可先用紧支截断，所有边界项由高斯尾消去。

## 二　精度导数

有恒等式
$$
 \begin{aligned}
    2t D'(t)&=\mathbb E|k|^2,\\
    2t^2 D''(t)&=\mathbb E\|H-L\|_{\rm HS}^2
                              -2\mathbb E[k^{\mathsf T}L k] .
 \end{aligned}                                                       \tag{3}
$$
为显式保留信号的非零均值，写 $M=\mathbb E SS^{\mathsf T}$，$m=\mathbb E[S\mid Y_t]$。先用
$$
     2D(t)=2D(P_t\Vert\gamma)+\log\det B
                             -\operatorname{tr}(L(I+tM)).
$$
纯噪声项 $2D(P_t\Vert\gamma)$ 的一阶导数为 $\mathbb E|m|^2$，二阶为 $\mathbb E\|H/t\|_{\rm HS}^2$。前者由[高斯似然微分](../charge/report.md#任意高斯报告的旋转-fisher-信息)，后者由[条件均值鞅](covariance.md#各给出对侧的整条路径)，取要预测的信号等于观测信号即可。其余项直接用 $Q'=-AQ^2$ 得
$$
 \begin{aligned}
  2D'&=\mathbb E|m|^2+
     \operatorname{tr}\big[tA^2Q^2-(I-Q^2)M\big],\\
  2t^2D''&=\mathbb E\operatorname{tr} H^2+
     \operatorname{tr}\big[L^2-2L^3-2tLQ^2 M\big].
 \end{aligned}
$$
另一方面 $\mathbb E[mY_t^{\mathsf T}]=\sqrt t\,M$，$\mathbb E H=t(M-\mathbb E mm^{\mathsf T})$。用 $k=\sqrt t\,m-LY_t$ 展开即为 (3)。

## 三　消去导数

由 (3) 与 $0\le L\le I$，
$$
    D'\ge0,\qquad
    \mathbb E\|H-L\|_{\rm HS}^2\le2(t^2D')' .
$$
选 $r\in[2t,3t]$ 使 $D'(r)\le D(3t)/t$。在 $[t,r]$ 积分上式，Hessian 项至多 $2 r^2 D'(r)\le18tD(3t)$。同区间 $\mathbb E|k|^2$ 的积分至多 $6tD(3t)$。

旋转 Fisher 信息随精度不减，因为从高精度 $s$ 降到 $t$ 可对报告乘 $\sqrt{t/s}$ 再加独立的各向同性高斯，通道不依赖旋转参数。得分在这一步取条件平均。故 $t I_J(t)\le\int_t^r I_J(s)\,ds$，用 (2) 及上述两项即给 (1)。
