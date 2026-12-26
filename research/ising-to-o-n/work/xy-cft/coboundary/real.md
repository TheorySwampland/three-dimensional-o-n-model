# 截锥实投影的半轴公式

**研究推导，待复核。** 取[截锥谱序](hardy.md)的磁场极限与记号。这里分开等权图比较的两次实投影。记 $F=F_{d=1}$，在全词空间及一次空间上分别记 $p_F,p_F^1$ 为对应的**实正交投影**。在质量空间 $\mathcal K=L^2(\mathbb R_+,m^{\alpha-1}dm)$ 上用通常逐点复共轭。对一次复向量 $\xi$，令
$$
       \mathscr R\xi(s,y,m)=
           \sqrt2\Re\big(e^{-i\pi/4}\widetilde\xi(s,y,m)\big),\qquad
       \widetilde\xi(s,y,m)=\frac1{2\pi}
                 \int_{p>0}p^{-1/2}e^{isp-iky}\xi(p,k,m)\,dp\,dk .
$$
则用[正算子 $D(r)$](hardy.md#正性逐谱点成立)有
$$
  \boxed{\quad
    \|p_F\iota\xi\|^2-\|p_F^1\xi\|^2=
      \int_{\mathbb R}dy\int_0^\infty dr\
       \langle\mathscr R\xi(r+y^2,y,\cdot),
                  D(r)\mathscr R\xi(r+y^2,y,\cdot)\rangle_{\mathcal K}.
  \quad}                                                             \tag{1}
$$
$D(r)$ 保持实值函数。把 $\xi$ 换成 $i\xi$ 即给另一项。

## 实楔形

先对 $k$ 作 Fourier 变换。由[楔形共轭](../action/convex.md#一次实空间逐横坐标比较)，$J_W$ 在一次的 $(p,y,m)$ 坐标中逐点复共轭，$V_t$ 代入 $e^{-t}p$。$p$ 上的实线性映射
$$
       f\longmapsto
       \sqrt2\Re\left(\frac{e^{-i\pi/4}}{\sqrt{2\pi}}\int_{p>0}
                         e^{isp}p^{-1/2} f(p)\,dp\right)
$$
是复 $L^2(dp/p)$ 以实内积计到实 $L^2(\mathbb R,ds)$ 的满等距。因为取实部正好把正频加上负频的共轭，两个半轴正交，逆向只须取正频。

该等距把一次楔形实空间送到支在 $s\ge0$ 的全部实函数。具体地，在 $\log p$ 坐标设 Fourier 系数为 $a(\tau)$，对应幂 $p^{i\tau}$。Tomita 关系 $J_W e^{-\pi K}f=f$ 等价于
$$
                    a(-\tau)=e^{\pi\tau}\overline{a(\tau)} ,
$$
其中 $V_t=e^{itK}$。反向由此等式和 $a\in L^2$ 自动得到 $e^{-\pi K}$ 的域。另一方面在 $s<0$，取实部前的变换在幂上给
$$
    -i(2\pi)^{-1/2}\Gamma(1/2+i\tau)e^{\pi\tau/2}|s|^{-1/2-i\tau}.
$$
推导及 $L^2$ 延拓同[半轴 Fourier 变换](hardy.md#楔形的半轴-fourier-变换)。乘 $|s|^{1/2}$ 后按 $\log|s|$ 取 Fourier 系数，实部为零等价于上面的 Tomita 关系。故一次实楔形投影在这些坐标中就是乘 $\mathbf1_{s>0}$。

## 压缩实投影

由[半侧模平移](order.md#半侧模平移)或在楔形上应用[Borchers 的共轭关系](multiplier.md#压缩到一次空间)，$J_W Q J_W=Q$。确实 $e^{-i\lambda Q}$ 在 $\lambda\ge0$ 时把实楔形送进自身，取共轭 Hilbert 空间即可用正参数版本。楔形反射也给 $J_W P_v J_W=P_v$ 和 $J_W B J_W=B$，其中 $B$ 为零向旋转的生成元。因此 $Z$ 的谱投影与 $J_W$ 对易，结合推进不变性，与实楔形投影也对易。压到一次空间后，$M(I)$ 和 $M_1(I)$ 都是实算子。

对 $Z$ 作有限谱分割，在每片 $I_j$ 上代入常数 $z_j\ge0$，仍有
$$
               \|p_F\iota\xi\|^2=\|p_W e^{iQ}\iota\xi\|^2
$$
右边为相应近似值的极限。这里 $p_W$ 为全词实楔形投影，它约化一次空间。因为各谱片与 $p_W$ 对易，压缩后每片用相位 $e^{ip(y^2+z_j)}$ 搬动半轴，权为 $M(I_j)$。实算子可穿过实部。由[两阈值相减](hardy.md#将两个阈值相减)的逐点极限，用 $\mathscr R\xi$ 代替 $\widetilde\xi$ 即得 (1)。
