# 法向历史与横向频率的两份余量

**研究推导，待复核。** 用[二荷额外二点](tensor.md)的 W、牛顿平台和可积纪录。沿取得共同磁链极限的列，不要求先给角流振幅上界。对 $0<\delta<2$ 和 $u>0$，
$$
 \boxed{\begin{aligned}
 \liminf_R R^{-\delta}\sum_{1\le n\le R} n^{3+\delta} C_J(n)
    &\ge \frac1{8\pi^2\delta}
       +c_{N,\delta}\left[e(1)^2+\int_0^1 a^{\delta-1}e(a)^2\,da\right],\\
 \liminf_R R\,\widehat K_{00}(0,u/R,0)
    &\ge \frac u{16}+c_N u\, e(1/u)^2 .
 \end{aligned}}                                                      \tag{1}
$$
这里 $K$ 带帽和指标时表整数流谱，$C_J(n)$ 表法向角流二点的负值。$e(a)=a^2 K(ae_1)-2\alpha^2$ 中不带帽和指标的 $K$ 为二荷核，$e(1)=1-2\alpha^2$。常数严格正。第二式还可以同时检验一个半径区间，
$$
 \boxed{\quad
      \liminf_R R\,\widehat K_{00}(0,u/R,0)
       \ge \frac u{16}+
             c_N u^2\int_0^{1/u} e(a)^2\,da .
       \quad}                                                       \tag{2}
$$
因而若 $u=1$ 时横向频率恰趋于 $1/16$，则沿同一列必须有 $\alpha=1/\sqrt2$，且所有固定距离的二荷核都只有两磁粒子的二点值。

上句由轴向读数推广到各方向，只用[标量二点的转角论证](../../embedding/association/harmonic-angle.md#二点)。确实分离二荷核 $K$ 是实标量在两个点的相关乘常数，有坐标反射正性、立方对称及 $K(x)\le 4\alpha^2 |x|^{-2}$。对数半径平滑后复角的增长次幂至多二，严格小于首个允许的非零谐波四，故 $K$ 径向。若横向谱取等，由[独立剩余场 (1)](residual.md#等式)，极限张量场的全部测试于是只剩磁场的 Wick 平方。

## 权重的计算

对第一式，若左边有限，取其下极限列，[短距控制](bound.md#不要求历史上界的量)允许取正时间谱的共同极限。在 (1) 求和的下界中代入[质量表示 (1)](mass.md#法向分量)，分出自由部分，另得至少
$$
     \frac1{2\pi}\int d\rho_{\rm ex}(M)
             \int_0^1 t^\delta(1+Mt)e^{-Mt}\,dt
                  \ge c_\delta\int (1+M)^{-1-\delta}\,d\rho_{\rm ex}(M).
$$
在[额外谱 (1)](tensor.md#结论)取 $p>1+\delta$，一方面直接取 $a=1$，另一方面乘 $a^{\delta-1}$ 从零积到一，用
$\int_0^1 a^\delta (1+aM)^{-p}da\lesssim(1+M)^{-1-\delta}$，
得到第一式。

第二式仍只需左边有限的下极限列。轴向谱关于 $2-2\cos t$ 的非负递增凹性使单位频率也有界。在[横频集中](bound.md#不要求历史上界的量)中改以 $(u,0)$ 为中心，保留额外谱，则左边减去 $u/16$ 至少为
$$
                     \int \frac{u^2}{u^2+M^2}\,d\rho_{\rm ex}(M).
                                                                    \tag{3}
$$
[额外谱 (1)](tensor.md#结论)中取 $a=1/u$、$p=3$ 即给第二式；由
$\int_0^{1/u}a(1+a M)^{-3}da\lesssim (u^2+M^2)^{-1}$ 得 (2)。若 (3) 为零，则 $\rho_{\rm ex}=0$，故 (1) 所涉及的各个 $e(a)$ 全为零，甚至不需要按 $a$ 另选子列。

## 改换磁链的尺度

取任意固定二进倍率 $a$，改按 $aR$ 的轴值定标，磁链系数写成 $\alpha(a)$。由分离三点及 $G(ae_1)=1/a$，
$$
       \alpha(a)=\frac{\alpha}{a\sqrt{K(ae_1)}},\qquad
       e(a)=\alpha^2\left[\alpha(a)^{-2}-2\right].
$$
同时 $q_{aR}/q_R\to a\sqrt{K(ae_1)}=\alpha/\alpha(a)$，$q_R=b_R/g_R$。因此 (1) 约束了不同物理半径的荷比偏差。现有推导没有给出横向频率的反向上界，也没有排除额外谱和额外二荷均为零的分支。
