# 全空间自然时间与法向过程

**推导，待复核。** 采用[全部有序时间标记](../process/order.md)的三维临界自由 XY、W、无纯接触子列和普通上纪录。取[预测秩](../spectrum/rank.md#选同一列)的那一列上纪录并取共同聚点。$G$ 是以轴值定标的连续磁二点，写
$$
 \widehat G(p)=\phi(|p|_2^2),\qquad
 \psi(x)=\frac1{\alpha\phi(x)},\qquad
                   \Phi(r)=\alpha\phi(r^{-2}).
$$
$\alpha>0$ 为[磁链](../branch/identity.md)的系数。改变磁场的常数单位只相应改变 $\phi$ 的常数。由[质量谱及逆核](../spectrum/rank.md#从格点轴谱到质量谱)有
$$
             \psi(x)=a x+\int_{(0,\infty)}\frac{x}{x+v}\,d\sigma(v),
       \qquad a\ge0,\qquad \int\frac{d\sigma(v)}{1+v}<\infty .      \tag{1}
$$
特别 $\psi(0)=0$，$a=\lim_{x\to\infty}\psi(x)/x$。这里并不要求 $a=0$。

## 时间律

对三维布朗运动 $W$ 取 $\mathbb E e^{i p\cdot W_t}=e^{-t|p|^2}$。在正时间轴取独立 Poisson 标记 $(t,v,l)$，强度为
$$
                        dt\,d\sigma(v)\, v e^{-v l}\,dl .
$$
令 $C_s=a s+\sum_{t\le s}l$，$Z_s=W_{C_s}$。由 (1)，有限时间段内 $\sum\min(l,1)$ 有限，因为 $\mathbb E[\min(l,1)\mid v]\le\min(1,1/v)$。于是得到右连续有左极限的独立平稳增量过程，沿任意单位方向投影的特征函数是 $e^{-s\psi(\xi^2)}$。用 Poisson 指数公式或先截断成有限强度再取极限即可核对。

对非负非零紧支光滑窗 $f,g$，全空间普通桥时空占据测度的未归一极限等于下式给出的律，保留两端，
$$
  \boxed{\quad
   \frac1\alpha\int_{\mathbb R^3} f(x)\,dx\int_0^\infty
    \mathbb E\left[
     g(x+Z_t)\,
     \mathbf1_{\left\{(x,x+Z_t,\ \mathbf1_{[0,t]}(s)ds\,\delta_{x+Z_s})
                                 \,\in\,\cdot\right\}}\right]dt .
    \quad}                                                          \tag{2}
$$
它的总质量为 $\langle f,Gg\rangle$。这里没有要求格点路径按任何一致轨迹拓扑收敛。对全程时间和占据测度取极限后，位置可用 (2) 中的右连续代表读取。

在有界开球 $D$ 内先按该球内的时钟读出[完整桥时隙律 (3)](../process/order.md#完整桥上的任意多时刻)，所用半群为 $P_s^D=\exp[-s(\alpha G_D)^{-1}]$。在球外延为零。由[全空间变换](../branch/short.md#全空间的变换)，相应任意正参数的预解算子弱收敛到 $\big(\lambda+\psi(-\Delta)\big)^{-1}$，先对紧支光滑测试再用 $1/\lambda$ 的范数界。该页的变分逼近也直接给出强收敛。于是对 $s>0$，$P_s^D$ 强收敛到 $P_s=\exp[-s\psi(-\Delta)]$。可将 $e^{-s x}$ 一致逼近成 $(1+x)^{-1}$ 中常数项为零的多项式。按 (1)，$P_s$ 就是上述 $Z$ 的转移半群。

由[离开大球的小量](../branch/time.md#去掉人工边界)，全空间聚点存在，且可按大球内时钟聚点在总变差中逼近。对有限个有序时隙公式加上有界连续且紧支于总时间的乘数，球扩大时左边可用此总变差比较，右边用半群收缩和强收敛。所得各阶时隙律由独立增量正好等于 (2)。在每个有界总时间区间，任意有界时空测试的占据积分一致有界，故矩确定其联合律，且可同时保留真实端点。再扩大时间范围即得所称结论。

## 径向尺度

对所有 $0<s\le r$，
$$
  G(r)\asymp r^{-3}\Phi(r),\qquad
  \Phi(s)\lesssim (s/r)^\rho\Phi(r),\qquad
  \Phi(r)\lesssim r^{3/2},\qquad
  \Phi(r)/\Phi(s)\le(r/s)^2                                        \tag{3}
$$
其中 $\rho>0$，且 $G(s)\ge(r/s)G(r)$。事实上对 Yukawa 混合，$G$ 在半径 $r$ 球内的积分与 $\phi(r^{-2})$ 可比，这对每一质量逐项成立。由[无纯接触时的区间比较](../spectrum/transfer.md#普通二点与荷二的区间比较)，$X_t\asymp t^3 g_t$ 且 $X_l/X_t\lesssim(l/t)^\rho$，按 $l=sR,t=rR$ 及分离收敛即得前两式（球与立方体只差固定倍率）。第三项由[两侧上界 (2)](../spectrum/rank.md)及单位常数。最后一项由 Stieltjes 表示，$G(s)/G(r)$ 的下界由每个 Yukawa 核直接得到。

特别 $\int f_D\,Gg_D\asymp\Phi(D)/D^3$，其中 $f_D(x)=D^{-3}f(x/D)$、$g_D$ 同样。上界只须用一个大球，且
$\sup_x Gg_D(x)\lesssim\Phi(D)/D^3$。下界在支撑上用 $G(c D)$，取 $c$ 为覆盖全部端距的固定常数。以上 $\Phi(D)$ 与半径格点单位无关，要先固定 $D$，取出 $R\to\infty$ 的极限再作放大。
