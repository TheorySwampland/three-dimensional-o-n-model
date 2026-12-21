# 低于二维的测度可在固定强度分辨真实报告

与[加权整盒比较](measure.md)使用相同的实高斯报告。在三维临界 XY 自由态，取半径列满足
$$
       X_s/X_R\lesssim(s/R)^{3/2}\quad (1\le s\le R),\qquad
       A_R=2+\max_{s\le R}X_s/s^{3/2}=R^{o(1)} .
$$
例如全局高斯反设且无纯接触协方差子列时，[上纪录序列](../spectrum/rank.md)具有所需性质。以下无须假设高斯极限。

## 结论

取 $3/2<d<2$ 及 $0<\theta<1$ 固定。记 $\ell=\lfloor R^\theta\rfloor$，$M=R/\ell$。在单位立方体内有一列确定格点概率测度
$$
                  \nu_R(B(x,r))\le C r^d\quad (r\ge1/R),\qquad
                  \nu_R\Rightarrow \text{立方体均匀概率}.
$$
以强度一给出
$$
                   Y_i=\sqrt{\nu_i R^3/X_R}\,s_i+Z_i ,
$$
其中 $Z_i$ 是独立标准实二维高斯。信号协方差算子范数一致有界，单点精度仍一致趋零。记真实报告律为 $P$，同协方差中心高斯律为 $Q$，有报告事件 $E_R$ 满足
$$
      \boxed{\qquad
       P(E_R)\to1,\qquad Q(E_R)\le \exp(-M^{6-3d-o(1)}).
             \qquad}                                                \tag{1}
$$
特别地，若试图把[球质量前提 (1)](measure.md)中的指数下降到任何严格小于二的数，则这些半径上不能由球质量及弱收敛得到固定强度的整表高斯比较。指数不超过 $3/2$ 的上界可用此处任意 $3/2<d<2$ 的例子。这里只区分整个报告的联合律，不断言某一条确定的远处磁腿能借此得到非线性增益。

## 分散放置的小盒

在宏观单位立方体内均匀分成 $J^3$ 个小格，$J=\lfloor M^{d/3}\rfloor$。每个小格中心附近放一份真实格距的 $Q_\ell$，取整中心。盒数 $m=J^3\asymp M^d$，每盒格点数 $V=|Q_\ell|$。在这些盒上均匀分配总概率一。$\ell/R=o(1/J)$，故各盒分离，且测度有上述弱极限。对 $r\ge1/J$ 用盒数估计给球质量至多 $C r^3$，$1/M\le r<1/J$ 时至多 $C/m$。对更小的 $r\ge 1/R$ 则至多 $C m^{-1}(M r)^3$，三式均至多 $C r^d$。由单尺度核上界和 $d>3/2$，加权核行和一致有界，故信号协方差算子范数一致有界。各个非零精度为 $R^3/(mVX_R)\lesssim M^{3-d}/R^{3/2}\to0$。

对第 $j$ 个小盒，把第一坐标求和再除以 $\sqrt V$。所得
$$
              Y'_j=\sqrt u\,F_j+Z'_j,\qquad
         F_j=\frac{\sum_{i\in Q_\ell^{(j)}}s_i^1}{\sigma_\ell},
$$
其中 $\sigma_\ell$ 是分子的标准差，$Z'_j$ 独立标准高斯。由[位置比较](../../infrared/scale.md)及盒内位移计数，
$\sigma_\ell^2\asymp V X_\ell$。由[反射下界 (2)](../../os/reflection.md#核心尺度关系)，
$\ell^{3/2}/A_R\lesssim X_\ell\le A_R\ell^{3/2}$，半径 $R$ 同理。因此
$$
                  u=\frac{R^3\sigma_\ell^2}{m V^2 X_R}
                         = M^{3/2-d+o(1)}\to0.
$$
[全尺度四阶亏损 (1)](../../large-charge/allscale.md)在 $p=3/2$ 给
$$
       d_\ell=1-\tfrac13\mathbb E F_j^4\ge M^{-o(1)} .
$$
实分量与该文复坐标的亏损相同，由共同旋转不变性即得。这里选 $\theta$ 固定，使 $\log M$ 与 $\log R$ 可比。

## 可直接从数据计算的事件

置 $L=m^{-1}\sum_j\cos Y'_j$。条件于真自旋，
$\mathbb E[\cos Y'_j\mid s]=e^{-1/2}\cos(\sqrt u\,F_j)$。用一致六阶矩作 Taylor 余项估计，得到
$$
         \mathbb E_Q L-\mathbb E_P L
          =e^{-1/2}\left(\tfrac18 d_\ell u^2+O(u^3)\right)
          \gtrsim d_\ell u^2 .
$$
条件独立噪声只给 $O(1/m)$ 的方差。用 $|1-\cos x|\le x^2/2$ 和四阶矩，真自旋上的每个条件均值标准差至多 $C u$。对两个不同盒使用[块最大相关 (1)](../../continuity/maximal.md)，间距为阵列距离 $l$ 时协方差绝对值至多 $C u^2 J/(l M)$。按阵列求和，
$$
      \operatorname{Var}_P L\le C/m+C u^2/M=o(d_\ell^2 u^4).
$$
最后两项除以 $d_\ell^2 u^4$ 后分别为 $M^{3d-6+o(1)}$ 和 $M^{2d-4+o(1)}$，两者都趋零。

令 $E_R$ 为 $L$ 低于两个均值的中点。Chebyshev 给 $P(E_R)\to1$。$Q$ 下 $(Y'_j)_j$ 的协方差算子范数一致有界，因盒平均方向正交。$L$ 对这组坐标的 Lipschitz 常数至多 $m^{-1/2}$。高斯浓缩给 $Q(E_R)\le e^{-c m d_\ell^2 u^4}$，即 (1)。具体可用[高斯熵不等式](../transport/density.md#把分母从匹配高斯换成真报告)作用于 $e^{-\lambda L}$，在标准化坐标下积分对数矩母函数除以 $\lambda$ 的导数，得到中心化对数矩母函数至多 $C\lambda^2/m$，再对 $\lambda$ 优化。
