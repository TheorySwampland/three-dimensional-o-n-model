# 易轴的高斯观测与非零频的平方根界

**研究推导，待复核。** 这里允许任意有限 $N\ge2$。固定三维周期最近邻球面铁磁，在每点另加一个一致的有界单点势。对任一根轴 $X$，设其正键强为 $\beta$，其余各轴为非负键强，均在空间上齐次。边长 $L$ 为偶数，体积 $V=L^3$。先按此律 $\mu$ 取自旋，再独立取标准实高斯向量 $Z$，作记录
$$
     Y_t=\sqrt t\, X+ Z,\qquad
     \widehat X_t=\mathbb E[X\mid Y_t],\qquad
     \bar X=V^{-1}\sum_i X_i .
$$
令 $\Pi_0$ 为常数列正交投影。对 $0<t\le1$，
$$
 \boxed{\qquad
     \frac1V\mathbb E\|(I-\Pi_0)\widehat X_t\|^2
             \le C_\beta\sqrt t+\frac{\log(1+2tV)}{tV}.
         \qquad}                                                      \tag{1}
$$
常数不依赖单点势。证明在较高频处作两份高斯观测的二阶密度矩，低频用协方差迹，零频只算一维信息量。对总信息量直接用熵和高斯支配只能得到较弱的幂。

## 二次易轴的推论

设 $U_i$ 是 $k$ 维坐标块，$1\le k<N$，$T$ 是补块任一轴。全部键同为 $\beta$，单点项为 $u|U_i|^2+h\cdot U_i$，$0<u\le1/2$，$h\in\mathbb R^k$。对 $U$ 中任一根轴 $X$ 和任意两点 $i,j$，有
$$
 \boxed{\quad
     \mu(X_iX_j-T_iT_j)
      \le \mu(\bar X^2)+C_{\beta,k}\sqrt u+
                      \frac{C_k\log(1+4uV)}{uV}.
      \quad}                                                         \tag{2}
$$
例如 $k=1$，$h=0$，记易轴磁化为 $m(u)$，即沿此轴体压强在零场的右导数。在任何偶环面聚点上，
$$
           0\le\frac{N\mu X_0^2-1}{N-1}
                           \le m(u)^2+C_\beta\sqrt u.                 \tag{3}
$$
下界由零场对 $u$ 的压强凸性得到。若有一段区间 $0<u\le u_0$ 没有有序，则该参数区间内，$p$ 为体压强时
$$
               0\le p(u)-p(0)-u/N\le C_{\beta,N}u^{3/2} .
                                                                        \tag{4}
$$
这一步只要求易轴上 $m(u)=0$，没有由各向同性的零磁化推出整个区间的假设。

为证 (2)，在 $U$ 的各个坐标上独立同时作强度 $t=2u$ 的观测。给定全部记录后，贝叶斯公式给出的后验正是未加二次势的各向同性模型，场为 $h+\sqrt t\,Y_t$，都在 $U$ 块中。$T$ 仍为空轴。因此逐记录用[实场下的空轴比较 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)得
$$
     |\operatorname{Cov}(X_i,X_j\mid Y_t)|
                     \le \mathbb E[T_iT_j\mid Y_t].
$$
去条件后，(2) 左端至多为 $\mathbb E[\widehat X_t(i)\widehat X_t(j)]$，其中预测用整个 $U$ 块记录。由平移不变及 Cauchy，它至多为 $V^{-1}\mathbb E\|\widehat X_t\|^2$。其常数列部分至多为 $\mu(\bar X^2)$，其余用下文 (1) 的多坐标版本。零场 $k=1$ 时 $\limsup_L\mu(\bar X^2)\le m(u)^2$，见[保留零频](even.md#保留零频的二点上界)的场割线论证。横向对称性给 (3)。对 $u$ 在几乎处处取体压强导数并积分即得 (4)。

## 观测的信息量

以下写 $X$ 为全部待测坐标的列向量，它们共用同一个正键强。单点势可不具备内部旋转对称性。对 $t$ 的各个分量使用独立标准高斯噪声。令 $\gamma$ 为该空间的标准高斯律，$D(t)$ 为 $Y_t$ 的分布相对 $\gamma$ 的熵。则
$$
    D'(t)=\tfrac12\mathbb E\|\widehat X_t\|^2,\qquad
    D'(t)\text{ 非降}.
$$
为核对，写 $f_t(y)=\mathbb E_\mu\exp(\sqrt t\,y\cdot X-t\|X\|^2/2)$，则
$$
      \nabla\log f_t(y)=\sqrt t\,\widehat X_t(y),\qquad
      2t\,\partial_t f_t=y\cdot\nabla f_t-\Delta f_t.
$$
对 $\int f_t\log f_t\,d\gamma$ 求导并高斯分部即可。有限图 $X$ 有界，微分与积分可换序。较小强度的记录由较大强度的记录乘正常数再加独立高斯噪声获得，条件 Jensen 即得单调性。因此
$$
               \mathbb E\|\widehat X_t\|^2
                      \le\frac{2}{t}\big[D(2t)-D(t)\big].             \tag{5}
$$

在 $t$ 处只保留常数列观测，给出下界
$$
 D(t)\ge\frac t2\mathbb E\|\Pi_0 X\|^2-\frac{k}2\log(1+tV).
                                                                        \tag{6}
$$
事实上记录在给定 $X$ 下是平移高斯，条件相对熵平均为首项。去掉条件要减去记录与 $X$ 的互信息。每个常数模式的输出方差至多 $1+tV$，由高斯最大熵性质得所写上界。

## 从高频的两份独立输入估计二阶矩

写 $\lambda_p=\sum_{j=1}^3 (2-2\cos p_j)$，取高频正交投影 $P$ 为 $\beta\lambda_p\ge4t$ 的全部模式，$Q=I-P$。记 $D_P(2t)$ 为只保留该高频记录时的相对熵。条件于高频记录，低频记录仍是按剩余的输入后验混合的平移高斯。相对熵链式公式及凸性给出
$$
       D(2t)\le D_P(2t)+t\,\mathbb E\|QX\|^2 .                       \tag{7}
$$
高频空间上用实 Fourier 正交基，在其中置 $S$ 的特征值为 $(\beta\lambda_p)^{-1}$，每个坐标重复一次。由[高斯支配](even.md#保留零频的二点上界)的位移证明，任意高频实表 $z$ 有
$$
              \mathbb E_\mu e^{z\cdot X}\le e^{z^{\mathsf T}S z/2}.
$$
事实上在所有测量轴上同时作位移，用 $\beta(-\Delta)v=z$ 代回被舍掉的确定平方项即得。非零低频的二阶矩也有同一谱上界，因此
$$
   V^{-1}\mathbb E\|(Q-\Pi_0)X\|^2\le C_\beta k\sqrt t,\qquad
               V^{-1}\operatorname{tr} S^2\le C_\beta k t^{-1/2}.
                                                                        \tag{8}
$$
用二进壳求和即可，在非零模式中半径不超过 $r$ 的点数至多 $C V r^3$，且 $\lambda_p\asymp |p|^2$。

取独立同律 $X,X'$。对高频记录的密度用 Jensen、再对高斯平方作积分，
$$
  e^{D_P(2t)}
    \le\mathbb E\exp(2t\,PX\cdot PX')
    \le\mathbb E\exp(2t^2 X^{\mathsf T}P S P X)
    \le \det(I-4t^2 S^2)^{-1/2}.                                   \tag{9}
$$
最后一步是先以高频独立标准高斯 $Z'$ 将正平方写为线性源 $2t S^{1/2} Z'$ 的指数平均，再用一次高斯支配。$2t\|S\|\le1/2$，所以 $D_P(2t)\le C t^2\operatorname{tr} S^2$。

由 (5) 至 (9)，
$$
        \frac{1}{V}\mathbb E\|\widehat X_t\|^2
          \le\frac1V\mathbb E\|\Pi_0 X\|^2+
                       C_\beta k\sqrt t+\frac{k\log(1+tV)}{tV}.         \tag{10}
$$
对单独零频记录，取观测本身除以 $\sqrt t$，是 $\Pi_0 X$ 的均方误差为 $k/t$ 的估计。若 $tV\ge1$，减去所能预测的零频，(10) 即给 (1)，将 $1+\log(1+tV)$ 用常数倍 $\log(1+2tV)$ 控制。也可精确保留 (1) 所写的对数系数一，见下段。

在 (5) 的证明中只改变高频观测的强度，保持 $Q$ 上的强度为 $t$。记混合强度为 $(s,t)$，总相对熵 $D(s,t)$ 对 $s$ 的导数正是 $P X$ 的预测二阶矩的一半，且非降。此时 (7) 末项变为 $(t/2)\mathbb E\|QX\|^2$，下界 $D(t,t)\ge D_Q(t)$ 仍可用 (6)。于是
$$
     V^{-1}\mathbb E\|P\widehat X_t\|^2
        \le C_\beta k\sqrt t + k\frac{\log(1+tV)}{tV}.
$$
剩余的非零低频预测直接用 (8) 及 Jensen。这就给出 (1) 的多坐标版。注意观测的均方增益是非零频率上的总和，未从中推出两点之间逐点的预测符号。
