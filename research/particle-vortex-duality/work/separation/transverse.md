# 两片都在时间零时的横向质量壳下界

**研究引理，推导待复核。** 三维最近邻零场自由 XY，$Rm_{\rm ax}(b_R)\to\mu\in[\mu_0,\mu_1]\subset(0,\infty)$。无柱上界。物理长度以 $R$ 为单位。给定充分小的固定 $\delta>0$，在时间零边长 $r=\lfloor\delta R\rfloor$ 的方片上取[有界荷一乘子 (2)](bounded.md#有界乘子的质量壳) $V_R$，按该页用 $r$ 代替 $R$，截断参数 $\epsilon=1/2$。于是 $\|V_R\|_2\le1,\ \|V_R\|_\infty\le C_{\delta,\mu_0,\mu_1}$。取 $A=V_R$ 及 $B$ 为 $\bar V_R$ 沿第一根空间轴平移 $\lfloor LR\rfloor$，并记 $A^\circ,B^\circ$ 为[两片局部荷](causality.md#真空交换子)的窄高斯实时间平滑。则对充分大的固定 $L$，
$$
     \boxed{\quad
        \liminf_R \Re\langle\Omega,A^\circ B^\circ\Omega\rangle
                               \ge c_\delta e^{-\mu L}/L .
                   \quad}                                          \tag{1}
$$
同一估计也适用于未平滑的两片。常数和 $L$ 门槛可在所述质量紧段共用。这里没有假定方片按 Lorentz 标量变换。

## 两根轴保留同一份质量投影

先在三根轴都取两片配对的联合谱聚点。方片在时间及两根空间轴的中心反射下均不变，半格取整按真片中心处理。在时间轴从 $t>0$ 读，两点是有限正谱 $\nu$ 的 Fourier–Laplace 积分。在第一根空间轴，中心相隔 $x>\delta$ 时，截到两片的相对内边界，读正转移长度 $x-\delta$。其两向量由平片镜像对称相同，反射范数由普通二阶范数上盖，联合谱 $\nu_x$ 仍是总质量至多一的正测度。联合谱锥和正间隙取限按[两根轴的转移](../mass/patch.md#一份有限正谱和两根轴的局域性)。两份谱均有 $E\ge\sqrt{\mu^2+|p|^2}$，见[带质量的低能谱锥](../thermal/cone.md)。

在 $x>\delta,t>0$ 两图给出同一个位移核。按[质量窗相合](../radial/pole.md#整个谱支撑按质量分解)，在两图中分别保留 $M=\sqrt{E^2-|p|^2}=\mu$ 后仍给出同一核。此处只用该页的余弦论证。对每个实 $b$，在 $x>\delta+|b|, t>|b|$ 插入 $\cos(bM)$，因为各阶 $M^{2k}$ 都是同一个三维位置 Laplace 算子之 $k$ 次幂，绝对求和后两图相合。再按实解析延到原交域，最后用余弦变换唯一性。取 $t\downarrow0$ 由两边测度有限可行。因此在空间 $x=L>\delta$、其余坐标为零，**完整**配对至少是从原时间谱保留 $M=\mu$ 的 Fourier 积分。确实在空间图中余下部分非负。没有对同一时间的振荡 Fourier 积分直接作正性判断。

## 缩片后在虚动量保持正值

在时间图中令 $f(p)$ 为该壳上的动量密度，$E(p)=\sqrt{\mu^2+|p|^2}$，$F(p)=E(p) f(p)$。按[零动量读出壳](../mass/patch.md#从零动量读到真正的质量壳)及[固定截断后的下界](bounded.md#有界乘子的质量壳)，
$$
                              F(0)\ge c\mu\delta^2.
$$
这里也可把 $r$ 单位的密度 $f_r$ 换算成 $\delta^2 f_r(\delta p)$。$p\mapsto-p$ 对称。由[有界尺寸的卷积公式 (4)–(6)](../mass/shell.md#动量密度的卷积公式)，有分布 $D$ 支在 $[-\delta,\delta]^2$，$F(p)=D_y(e^{-\mathrm i p\cdot y})$。并且
$$
 \begin{aligned}
          |F(p)|&\le C\delta(1+\delta E(p))\qquad(p\in\mathbb R^2),\\
          |\nabla^2 F(z)|&\le C_{\mu_1}\delta^3
                                   \qquad(|z|\le 2\mu_1,\ z\in\mathbb C^2).
 \end{aligned}                                                        \tag{2}
$$
第二行在同一公式中对整卷积核 $K_{\delta/2}$ 求两次导数，它在所述复邻域仍有 $C_N\delta^4(1+\delta |q|)^{-N}$ 上界，乘 $E(q)$ 后用总质量至多一即得。故 $F(\mathrm i\mu e_1)$ 为实数且
$$
               F(\mathrm i\mu e_1)\ge c\mu\delta^2-C_{\mu_1}\delta^3\mu^2
                                   \ge c'\mu\delta^2
$$
只须预先取 $\delta$ 充分小。

用二维动量积分 $\int e^{\mathrm i p\cdot x}E(p)^{-1}d^2p=2\pi e^{-\mu|x|}/|x|$，即三维 Yukawa 核在时间零的限制，得到
$$
 \begin{aligned}
        \int e^{\mathrm i L p_1}f(p)\,d^2p
          &=2\pi D_y\!\left(\frac{e^{-\mu|L e_1-y|}}{|L e_1-y|}\right)\\
          &=2\pi\,\frac{e^{-\mu L}}{L}
                      \left(F(\mathrm i\mu e_1)+O_{\delta,\mu_1}(L^{-1})\right).
 \end{aligned}
$$
第一式可先按分布作卷积，支撑外核光滑且左侧由谱有限连续。第二式只在 $D$ 支撑的固定邻域中作有限阶一致展开，主项为 $e^{\mu y_1}$。由 (2) 第一式对任意光滑紧支测试作 Fourier 配对，所需分布阶数和常数在本质量紧段一致。合并前段得到未平滑的 (1)。

## 窄高斯不改变此配对

$t=0$ 的两片本来就在空间轴上有固定正间隙。因此在原格任何时间位移 $n_R/R\to0$ 处，沿该空间轴读，配对与 $n_R=0$ 的差趋零。只须先截有界物理能量，低动量连续，高能用空带指数尾。

两片高斯卷积后只在原时间转移中乘 $e^{-(a_bRH)^2}$。取 $l_R=\lfloor a_b R\rfloor$，$a_b=(\log R)^{-2}$，可在算子范数换成 $e^{-(l_R H)^2}$，误差趋零。函数 $x\mapsto e^{-(\log x)^2}$ 在 $[0,1]$ 补零连续，可用固定多项式一致逼近，且多项式在一处取值一。在 $T^{l_R}$ 上使用，每个固定次数只读时间 $n_R=O(l_R)$，故配对极限均等于未平滑值。最后用 $\|V_R\|_2\le1$ 去掉多项式误差，得到 (1)。
