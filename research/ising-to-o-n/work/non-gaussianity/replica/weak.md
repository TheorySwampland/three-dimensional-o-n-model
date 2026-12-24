# 读出一根实轴后其余二点矩阵的算子范数稳定

**研究推导，待复核。** 任意固定有限 $N\ge3$。这是[混合三阶矩 (2)](tilt.md#左右两端分别转动)在整盒确定精度报告上的结论。所有位置一起报告，剂量可取磁化率倒数的**任意固定倍数**。只要求原图一个常数窗的磁亏损趋零和普通二点表的可积性。证明会先改变报告速率，再在少数位置补齐精度。

## 结论

取一列有限零场铁磁球面图，读数域 $D$，$n=|D|$。三个实轴 $X,Y,Z$ 已同乘一个正数。用 $f=\mathbf1_D/\sqrt n$，$G^0_{ij}=\mathbb E X_i X_j$，矩阵均只取 $D$ 内的行列。要求对某个固定 $p>2$，
$$
   \max_i\sum_jG^0_{ij}=O(1),\qquad
   n^{p-2}\sum_{ij}(G^0_{ij})^p=O(1),\qquad
   d_0=(f^{\mathsf T}G^0 f)^2-\mathbb E X_f^4/3=o(1).
                                                                    \tag{1}
$$
给定 $O_i=\sqrt T\,Y_i+\xi_i$，$i\in D$，其中 $\xi$ 是与自旋独立的标准高斯。对每个固定 $T>0$ 有
$$
      \boxed{\qquad
          \big\|\mathbb E[XX^{\mathsf T}\mid O]-G^0\big\|_{\rm op}
                          \longrightarrow 0\qquad\text{依概率}.
            \qquad}                                                  \tag{2}
$$
右侧的范数是关于普通欧氏空间的算子范数。可以看完报告再任取单位向量。未证明 Hilbert–Schmidt 范数下有同样结论。

对三维最近邻零场球面模型取周期磁化率端点 $\beta_*$，$D$ 取边长 $R$ 的立方体，$g_R$ 为普通轴值。将带 $\sqrt2$ 的三根实轴再除以 $\sqrt{n g_R}$。在 $1<\rho<3/2$ 的可积二荷纪录上，[普通轴值增长](../discovery/tilt/leg.md#普通点的高阶预测和差分)给
$$
             G^0_{ij}\lesssim n^{-1}
                    (R/(1+|i-j|_\infty))^\rho .
$$
因此可取 $2<p<3/\rho$。在 W 下最后一个条件也成立，常数窗可由光滑窗逼近，二阶误差由行和界，高阶用磁矩界。故 (2) 适用于原实轴精度 $T/(n g_R)$。固定 $R$ 时可以用任意充分大的有限偶周期图，也可先取全格态。确实读数维数固定时联合高斯似然积分及后验矩随有限边缘弱收敛而收敛，矩阵范数的有界连续测试也收敛。

## 自适应报告

在记录历史下沿用[上一页](tilt.md)的 $G,H,B^h,Q^h,C^h,A^h$，置 $B=B^f$，$v=f^{\mathsf T}G f$，$d=f^{\mathsf T}C^f f$。以下 $G$ 为当前后验，$G(0)=G^0$。每个位置以速率 $\lambda_j$ 给出 $Y_j$ 的高斯报告。即
$$
                  dO_j(t)=\sqrt{\lambda_j(t)}\,Y_j\,dt+dW_j(t)
$$
且 $W$ 是独立标准布朗运动。报告相对初态的似然正比于
$$
   \exp\!\left(\sum_j Y_j\int\sqrt{\lambda_j}\,dO_j
                      -\frac12\sum_j Y_j^2\int\lambda_j\,dt\right).
$$
因此[混合三阶矩 (2)、(3)](tilt.md#左右两端分别转动)在每步均适用。$G$ 是矩阵鞅，各元素对第 $j$ 个创新布朗运动的系数是
$$
                \sqrt{\lambda_j}\,F^j_{ik},\qquad
       F^j_{ik}=\widehat{\operatorname{Cov}}(X_i X_k,Y_j),
                 \qquad (F^j h)_i=A^h_{ij}.
$$
这是将上述似然的矩积分除以配分后用 Itô 公式，也可用[自适应报告](../symmetric/adaptive.md)的构造。速率按下式取，在停止时分段重启。有限图上涉及的自旋有界，各条件矩对似然系数光滑有界，所用的截断都局部 Lipschitz，故可在相应有限维方程中实现。

记
$$
     s=G\mathbf1,\qquad w_i=1+s_i,\qquad u_i=w_i^{p-1},\qquad
     a_i=w_i+(Gu)_i/u_i .
$$
取固定 $K>\sup_{i,n} a_i(0)$。第一段报告长 $2T$，各点速率 $\lambda_i=\min(1,K/a_i)$，某点的累计精度一到 $T$，就将其速率改成零。与下文两种能量有关的限制是
$$
               \lambda_i w_i\le K,\qquad
               \lambda_i (Gu)_i/u_i\le K .                           \tag{3}
$$
这一段内的常数允许依赖 $K,p,T$。

## 控制行和与矩阵元的大值

由 (2)、(3) 的[逐份比较](tilt.md#左右两端分别转动)，
$$
       \frac{d[s_i]}{dt}
          \le 2s_i\sum_j \lambda_j G_{ij}s_j\le 2K s_i^2 .
$$
故每行的 $s_i$ 有一致的任意固定阶矩，直接对鞅幂用 Itô 及 Gronwall 即可。记
$$
                   L=n^{p-2}\sum_{ik}G_{ik}^p .
$$
取 $h$ 为第 $k$ 个单位向量，有
$$
        \frac{d[G_{ik}]}{dt}
                 \le 2 G_{ik}\sum_j\lambda_j G_{ij}G_{jk}.
                                                                    \tag{4}
$$
所以 $L$ 的漂移率至多 $p(p-1)K L$。为证只需
$$
       \sum_{ijk}\lambda_j G_{ik}^{p-1}G_{ij}G_{jk}
                                  \le K\sum_{ik}G_{ik}^p .
$$
将 $G_{ik}^{p-1}G_{jk}$ 以 Young 放大为
$$
              \frac{p-1}p\,G_{ik}^p\,\frac{w_j}{w_i}
                          +\frac1p\,G_{jk}^p\,\frac{u_i}{u_j}.
$$
首项用 (3) 对 $j$ 求和，次项用 (3) 对 $i$ 求和即可。相同计算还给 $d[L]/dt\le 2p^2 K L^2$。确实将创新系数求和时，对格点对 $(i,k)$ 作 Cauchy，一项为 $\sum G_{ik}^p$，另一项为 $\sum G_{ik}^{p-2}\,d[G_{ik}]/dt$。再次用 Itô 和 (1)，在首段上
$$
      \sup_{0\le t\le 2T}\mathbb E L(t)^r=O_r(1),\qquad
                     \|G\|_{\rm HS}\le L^{1/p},\qquad r\ge1 .         \tag{5}
$$

## 常数磁窗与普通腿

用非负的 $C^f_{ij}$ 及 Cauchy，
$$
 \frac{d[v]}{dt}
    =\sum_j\lambda_j\left(\sum_i f_i A^f_{ij}\right)^2
       \le 2\sum_j\lambda_j B_j (C^f f)_j
       \le 2K d .
$$
而 $\mathbb E d(t)=d_0+\mathbb E[v]_t$，因为 $\widehat{X_f^4}$ 是鞅。故
$$
                      \sup_{t\le2T}\mathbb E d(t)=o(1).             \tag{6}
$$
置 $P=\sum_j\lambda_j(F^j)^2$，这里是矩阵平方。以下上确界允许看完当前历史再取。有
$$
     \sup_{t\le2T}\mathbb E\sup_{|h|\le f}h^{\mathsf T}P h=o(1).
                                                                    \tag{7}
$$
确实对每个这样的 $h$，
$$
   h^{\mathsf T}P h\le 2\sum_{ij}\lambda_j G_{ij} C^h_{ij}.
$$
先取 $s_i\le M$ 的项，其中 $M$ 为任意大常数。此处 $0\le\lambda_j C^h_{ij}\le 4MK/n$，且所有 $C^h_{ij}$ 的和至多 $n d$，见[两对位置交换](tilt.md#左右两端分别转动)。所以这部分至多 $4\sqrt{MK}\|G\|_{\rm HS}\sqrt d$。余项至多
$$
                      \frac{8K}n\sum_{i:s_i>M}s_i^2 .
$$
用 (5)、(6) 及行的固定高阶矩，先送 $n$ 再送 $M$ 即得 (7)。特别对确定的 $h$，鞅等距给
$$
            \sup_{|h|\le f}\mathbb E |(G(t)-G^0)h|^2=o(1),
                         \qquad 0\le t\le 2T.                       \tag{8}
$$

## 从普通腿到算子范数

记 $J=G-G^0$。$\operatorname{tr}J^4$ 的漂移率为
$$
        4\operatorname{tr}(J^2P)
           +2\sum_j\lambda_j\operatorname{tr}(J F^j J F^j)
                         \le 6\operatorname{tr}(J P J),
$$
用 Hilbert–Schmidt 的 Cauchy 即可。将 $J$ 的每列分成模不超过 $M/n$ 的部分和其余部分，前者作为测试在 (7) 中仅需放大 $M/\sqrt n$ 倍。将余项矩阵记为 $J_*$，则
$$
 \begin{aligned}
      \operatorname{tr}(J P J)
        &\le 2M^2\sup_{|h|\le f} h^{\mathsf T}P h
                       +2\|J_*\|_{\rm HS}^2\operatorname{tr}P,\\
      \|J_*\|_{\rm HS}^2
        &\le 2^{p-1}M^{2-p}\big(L(t)+L(0)\big),\\
      \operatorname{tr}P&\le 2\operatorname{tr}G^3\le 2\|G\|_{\rm HS}^3 .
 \end{aligned}
$$
最后一行是 (4) 和 $0\le\lambda_j\le1$。于是由 (5)、(7) 先送 $n$ 再送 $M$ 得 $\mathbb E\operatorname{tr}J(2T)^4=o(1)$。这一步没有从逐个确定窗的 (8) 直接取随机窗。

## 补齐精度

由 (8) 取 $h=f$，$\mathbb E|w-w(0)|^2/n=o(1)$，以每行高阶矩插值得 $\mathbb E|u-u(0)|^2/n=o(1)$。再对 $u(0)$ 除以常数乘 $\sqrt n$ 后用 (8)，得
$$
     \frac1n\sum_i\mathbb E|a_i-a_i(0)|=o(1),\qquad 0\le t\le 2T .
$$
确实 $G(u-u(0))$ 的一范数至多为 $s^{\mathsf T}|u-u(0)|$，分母 $u_i\ge1$，且 $G^0 u(0)$ 一致有界。令 $S$ 是第一段后仍缺精度的位置。对 $i\in S$ 全程没有封顶，因而 $\int_0^{2T}(1-\min(1,K/a_i))\,dt>T$。由上式得 $\mathbb E|S|/n=o(1)$。于是第一段结束时，由 (5) 及 Hölder，
$$
       \mathbb E\|G_{S,D}\|_{\rm HS}^2
           \le\mathbb E\left[(|S|/n)^{1-2/p} L^{2/p}\right]=o(1).
$$

第二段长 $T$，只在 $S$ 上报告，分别以速率一补至 $T$。为估计这一段中 $G$ 的变化，固定 $M$，首次 $\|G\|_{\rm HS}\ge M$ 时停下，包含第二段起点已达阈值的情形。由 (4)，停止前 $\|G_{S,D}\|_{\rm HS}^2$ 的漂移率及 $\|G-G(2T)\|_{\rm HS}^2$ 的漂移率分别至多为
$$
 \begin{aligned}
   2\sum_{i,j\in S,\ k\in D} G_{ik}G_{ij}G_{jk}
                          &\le 2\|G_{S,S}\|_{\rm op}\|G_{S,D}\|_{\rm HS}^2,\\
   2\sum_{j\in S,\ i,k\in D} G_{ik}G_{ij}G_{jk}
                          &\le 2\|G\|_{\rm op}\|G_{S,D}\|_{\rm HS}^2 .
 \end{aligned}
$$
对第一行用 Gronwall，代入第二行，得停止后的变化在二阶均方趋零。若起点的范数小于 $M/2$，触发停止须有至少 $M/2$ 的变化。故由 (5) 先送 $n$ 再送 $M$，实际补齐时的变化依概率趋零。

最后各点精度恰为 $T$。给定真实自旋后，末时的 $\int\sqrt{\lambda_j}\,dW_j$ 的联合分布是协方差 $T I$ 的中心高斯，因任一线性组合的末时二次变差是确定的，且全程有界，可用指数鞅。上面的似然又表明后验只依赖各个 $\int\sqrt{\lambda_j}\,dO_j$。因此它和直接作确定精度报告的后验同分布，完成 (2)。
