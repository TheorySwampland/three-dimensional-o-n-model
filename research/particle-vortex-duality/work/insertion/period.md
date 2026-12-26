# 两道对径折叠将周期正弦模归于标准柱曲率

三维最近邻零场铁磁 XY，固定 $0<\beta<\infty$。以下格点推导待复核。把 $\mathcal T_r$ 取为[标准自由侧壁柱的固定端相对角曲率](../../../ising-to-o-n/work/os/vector/twist.md#把三维环带压到一个标准柱体)。第一方向暂称时间，横向两轴为 $x,y$。在 $n^3$ 周期立方体的无源整数净流上，记 $W_n$ 为穿过任一整张时间接缝的净绕数，$J_n$ 为[横向正弦模](torus.md#一个二阶输入)。

**定理。** 下列条件等价，
$$
 \boxed{\quad
  \sup_r\mathcal T_r<\infty
   \quad\Longleftrightarrow\quad
  \inf_{j\ge2}\Pr(W_{2^j}=0)>0
   \quad\Longleftrightarrow\quad
  \sup_{j\ge2}\operatorname{Var}J_{2^j}<\infty .
 \quad}                                                              \tag{1}
$$
前两项及其与周期压强余项一致有界的等价见[同号双盖](../../../ising-to-o-n/work/embedding/cover.md)，第三项推出第一项见[带限提升的零偏移步](../../../ising-to-o-n/work/infrared/sharpness/amplification.md#零偏移压强)。新增的方向是第一项推出第三项。以下没有证明临界自由磁化率阈值上第一项成立。

关键在于保留**半周期处的逐点符号**。这给所有横频在宏观时间隙的界。对于短时间的贡献，在方差纪录处先把[带限提升](../../../ising-to-o-n/work/infrared/sharpness/amplification.md)放在该纪录的单位下，再用格点守恒，把基本横频需要的一部分方差推到宏观时间隙。

## 对径的两键和

在时间周期 $2L$、横截面 $B=(\mathbb Z/n\mathbb Z)^2$ 的长方环面，$L\ge2,n\ge4$。所有时间边取 $t\to t+1$ 的正向净量 $I_t(z)$，$z\in B$。令
$$
                        D_s(z)=I_{s-1}(z)+I_s(z).
$$
则在任何温度都有
$$
 \boxed{\quad
   \mathbb E D_0(z)D_L(w)\ge0,\qquad
   \sum_{z,w\in B}\mathbb E D_0(z)D_L(w)=4\operatorname{Var}W_{2L;B}.
 \quad}                                                              \tag{2}
$$
第二式由每层净量相等且无源律反号对称立即得到。第一式中的加号对应于两个原时间方向都正向。

**证明。** 在 $(-1,z)\to(0,z)$ 及 $(0,z)\to(1,z)$ 两条边上都向终点减起点的角差加 $s$，在 $(L-1,w)\to(L,w)$ 及 $(L,w)\to(L+1,w)$ 都加 $t$。配分比是 $\mathbb E e^{\mathrm i(sD_0(z)+tD_L(w))}$。沿层 $0,L$ 反射。两端面原来各只有一层角，直接取 $u_0=\theta_0,u_L=\theta_L$，**令 $v_0=v_L=0$，不在端面引入第二个积分**。每对内部点用
$$
 \theta_j=u_j+v_j,\qquad\theta_{2L-j}=u_j-v_j,\qquad 1\le j\le L-1
$$
作积 Haar 代换，满射环面同态保证积分精确。原来一对镜像内边的余弦指数和变成 $2\beta\cos\nabla u\cos\nabla v$，两端面的面内边仍是单份 $\beta\cos\nabla u$。刚才指定的两对边分别变为
$$
 2\beta\cos(u_1-u_0)_z\cos(v_1(z)+s),\qquad
 2\beta\cos(u_L-u_{L-1})_w\cos(-v_{L-1}(w)+t).
$$
对 $s,t$ 分别微分一次在零取值，插入
$$
 -4\beta^2\cos(u_1-u_0)_z\cos(u_L-u_{L-1})_w
                 \sin v_1(z)\sin v_{L-1}(w).
$$
$L\ge2$ 保证两对原边互不相交于同一条边，即使 $L=2,z=w$ 也没有同键二次项。将所有零偏移指数按边幂展开，绝对收敛。每一项的 $u$ 积分为若干余弦差的乘积，非负 Fourier 系数给非负积分。$v$ 积分是两条正弦腿乘若干余弦差，按坐标内积展开，端点坐标为 $(1,0)$，内部点的各个正弦、余弦单项式积分非负。故混合导数非正，Fourier 侧它恰是 $-\mathbb E D_0(z)D_L(w)$。证毕。

本论证也允许横截面为一般有限铁磁图，只要两半完全镜像。没有断言单条时间边在一般时间差与横向位移下逐点同号。

## 全部横频的宏观时间隙

固定横向边长 $n$，用 $M$ 表时间周期，$p\in(2\pi/n)\mathbb Z^2$ 为横频，置
$$
 c^{[M]}_l(p)=n^{-2}\sum_{z,w\in B} e^{\mathrm i p\cdot(z-w)}
                    \mathbb E_{M;B} I_0(z)I_l(w) .
$$
如[两种正性](../../../ising-to-o-n/work/infrared/current.md#两种正性)，$c_l^{[M]}\ge0$，$c_0^{[M]}$ 为模平方，其余由同一横截面的正时间转移 $T$ 给出。写 $P=T/\|T\|$，$A$ 为同样除以 $\|T\|$ 的插入一步转移（在时间边的 Fourier 权上插入 $n^{-1}\sum_z e^{\mathrm i p\cdot z}I_0(z)$）。则
$$
 c^{[M]}_l(p)=
 \frac{\operatorname{Tr}(A P^{l-1}A^*P^{M-l-1})}{\operatorname{Tr}P^M}
               \qquad(1\le l<M).
$$
这里 $P,A$ 与 $M$ 无关。对 (2) 作横向 Fourier 变换，有
$$
 2 c^{[2L]}_L(p)
 \le 2c^{[2L]}_L(p)+c^{[2L]}_{L-1}(p)+c^{[2L]}_{L+1}(p)
 \le 4n^{-2}\operatorname{Var}W_{2L;B}.
$$
于是对 $2\le l\le n/2$，令 $H_B(2l)=\log\operatorname{Tr}P^{2l}$，
$$
 \boxed{\quad c_l^{[n]}(p)\le e^{H_B(2l)} c_l^{[2l]}(p)
                 \le 2 n^{-2} e^{H_B(2l)}\operatorname{Var} W_{2l;B}.\quad}     \tag{3}
$$
第一步把 $P^{n-l-1}$ 放大为 $P^{l-1}$，其前系数算子半正定。分母 $\operatorname{Tr}P^n\ge1$。

现在假设 $\sup_r\mathcal T_r<\infty$。对每个固定 $0<\epsilon<1/2$，在 $\epsilon n\le l\le n/2$ 上的 $H_B(2l)$ 由[热迹比较 (4)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)及立方压强余项 $p_d-p_\infty\le C d^{-3}$ 一致控制。绕数方差在同一范围也有一致界。具体按[锁定一层与贴片比较 (7)](../../../ising-to-o-n/work/continuity/winding.md#全部指数矩与固定端曲率)，锁定时间零层后只须估计时间长度 $2l$ 的固定端曲率，端面分成 $O((n/l)^2)$ 枚半径 $\lfloor 2l/32\rfloor$ 的贴片，每片由标准柱控制。有限个小尺寸单独处理。因此用时间反射得
$$
 \sup_{p,\ \min(l,n-l)\ge\epsilon n} c^{[n]}_l(p)
                        \le C_\epsilon n^{-2}.                          \tag{4}
$$
此处 $C_\epsilon$ 可很大，下面只需一个固定的 $\epsilon$。

## 依历史纪录归一的高频估计

取二进 $n\ge4$，设
$$
 V_n=\operatorname{Var}J_n,\qquad
 B_n=\max\big(1,\max_{4\le d\le n,\ d=2^j}\sqrt{V_d}\big).
$$
以 $K_{ii}(k)$ 表示[周期立方体的净流谱](../../../ising-to-o-n/work/infrared/current.md#结论)，记 $a=2\pi/n$。对 $1\le k<n/2$ 有
$$
                    K_{00}(0,ka,ka)\le C(1+k)B_n^2/n .                \tag{5}
$$
$C$ 与 $k,n,B_n$ 无关。这一步仅使用周期压强余项一致有界。为排除在证明中暗用全列 $V_d$ 上界，具体给出所需的有限归纳。

用[带限尺度比较式 (6)](../../../ising-to-o-n/work/infrared/sharpness/amplification.md#尺度比较)于边长 $d$ 的立方体。记 $M_m(s)=\mathbb E_m e^{sJ_m}$。若只取时间边，各层波形 $F$ 横向次数至多 $k$、上确界至多 $S$，则
$$
 \log\mathbb E_d e^{d^{-1} F\cdot I}
 \le (d/m)^3(C_0+\log M_m(s)),\qquad
       d/m\ge128(1+k),\quad 16Sm/d\le s.                               \tag{6}
$$
在原证明中 $C_0$ 只需 $m^3(p_m-p_\infty)$ 的统一上界。对所有二进 $4\le d\le n$ 同用 $B=B_n$。若 $d\ge1024$ 且 $M_{d/256}(s_0/B)\le2$，以 $k=1$、$S=2s_0/B$ 应用 (6)，有
$$
 M_d(2s_0/B)\le K=\exp(256^3(C_0+\log 2)).
$$
于是 $M_d(s_0/B)-1\le s_0\sqrt K$，由 $\operatorname{Var}(J_d/B)\le1$ 及正半轴 Cauchy–Schwarz 即得。取固定 $s_0>0$ 充分小，使 $s_0\sqrt K\le1$，且有限个初始 $d<1024$ 都满足 $M_d(s_0)\le 2$。这就证明 $M_d(s_0/B)\le2$ 直到 $d=n$。

令 $J_n(k)$ 把 $J_n$ 两正弦的频率均乘 $k$。置 $D=\max(128,16/s_0)(1+k)$。若 $n\ge4D$，取不超过 $n/D$ 的最大二次幂 $m$，在 (6) 取 $d=n$、$S=(1+k)/B$、$s=s_0/B$，得
$$
              \log\mathbb E_n e^{(1+k)J_n(k)/B}\le C(1+k)^3.
$$
[双定向二次下界 (3)](../../../ising-to-o-n/work/continuity/cumulant.md#四阶张量)说明左端至少为 $(1+k)^2\operatorname{Var}J_n(k)/(2B^2)$。由四个频率及反射，
$\operatorname{Var} J_n(k)=nK_{00}(0,ka,ka)/4$，这里 $k<n/2$。若 $n<4D$，直接用 $K\preceq\beta\mathbf1$。于是 (5) 总成立。

## 基本频率的方差回到宏观间隙

只需处理 $V_n=B_n^2\ge1$ 的纪录。由格点守恒、半正定性和[横向频率单调性](../../../ising-to-o-n/work/infrared/current.md#两种正性)，在 $\omega=ka$ 有
$$
 \begin{aligned}
 K_{00}(\omega,a,a)
 &\le \frac{4\sin^2(a/2)}{\sin^2(\omega/2)}K_{00}(0,ka,ka)\\
 &\le C\,\frac{1+k}{k^2}\frac{B_n^2}{n} .
 \end{aligned}
$$
前一步先把两个横向分量各自的本方向频率降为零，再将剩余两频率提升至 $ka$。取充分大的**固定**整数 $k$，则对所有 $n>2k$ 的纪录，上式至多为基本值 $K_{00}(0,a,a)=4B_n^2/n$ 的一半。另一方面
$$
 K_{00}(0,a,a)-K_{00}(\omega,a,a)
     =\sum_{l=0}^{n-1}(1-\cos(\omega l))c_l^{[n]}((a,a)).
$$
取 $\epsilon=1/(16k)$。在 $\min(l,n-l)<\epsilon n$ 的项上 $1-\cos(\omega l)\le1/4$，各 $c_l\ge0$，且全和 $\sum_l c_l=K_{00}(0,a,a)$。其余项用 (4)。于是
$$
             \tfrac14 K_{00}(0,a,a)\le 2 C_\epsilon/n ,
             \qquad B_n^2\le 2 C_\epsilon.
$$
有限个较小的纪录也有上界，得 (1)。这种用法不需将 (3) 沿宽高比趋于无穷的区域求和。

## 推论

由此可在[自由体积窗](torus.md)、[多次响应](limit.md)、[板算子](slab.md)与[实时间重构](reconstruction.md)中统一用标准柱曲率一致有界作为二阶输入。特别地，固定 $\beta_*$ 的这一输入即覆盖全部 $\beta_a\le\beta_*$ 的无源上界。由[全部频率与自由子图](../../../ising-to-o-n/work/infrared/sharpness/amplification.md#二次上界与全部频率)还给出 $\widehat K(p)\preceq C|p|\mathbf1$ 及自由态的离对角全尺度四次上界。这里尚未用只在二进前缀上平均有界的标准柱曲率替换 (1)。
