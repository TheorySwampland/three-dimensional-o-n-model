# 单一切频上的镜像方差与线性预测可相差任意多倍

**研究推导，待复核。** 采用[镜面窗](../onset/gap.md#结论)的三维零场最近邻球面模型，固定有限整数 $N\ge3$，取偶周期磁化率端点 $\beta_*$ 及[周期热力学极限态](../../continuity/sphere.md)。本页用**带号**的切向振荡窗。对 $N=3,4$，即使不加 W，镜像方差与整层线性预测的比也无统一上界。因而在这种窗上用硬避开比较时，同侧桥的有号触面质量不能直接丢弃。另一方面，W 的一类回归极限迫使[两阶占时矩](../fock/clock.md)中相应的有号比值以确定幂次发散。

## 格点的单频比

用 $V(i,j)=2\langle s_i^1 s_j^1\rangle$，记 $V(i)=V(i,0)$、$X_R=\sum_{Q_R}V(i)$、$x=\limsup_R\log_R X_R$。对非零切频 $k\in(0,\pi)^2$，写
$$
 C_n(k)=\int_{-\pi}^{\pi}
               \cos(n\omega)\widehat V(\omega,k)\frac{d\omega}{2\pi},
 \qquad
               Q_n(k)=\frac{C_{2n}(k)C_0(k)}{C_n(k)^2}.
$$
用[条件一维谱](../../infrared/sharpness/extension.md#条件一维谱)的连续代表，若分母为零只在下文分母为正的频带作比较。则
$$
 \boxed{\qquad 1<x<2\quad\Longrightarrow\quad
       \limsup_{n\to\infty,\ s\downarrow0}Q_n(s,s)=\infty .
       \qquad}                                                     \tag{1}
$$
特别地，由[普通上增长](../returnpath/order.md)与[严格幂](../summable/strict.md)，$N=3,4$ 时 (1) 成立。这里未借助温度单调或有序阈值的识别。

设 $f$ 是高度 $n$ 一层上的有限实权，$\theta$ 是关于零层的反射。记 $B(f)=V(f,\theta f)$，$L(f)$ 是 $X(f)$ 对零层上全部单点自旋的线性预测方差，其中 $X_i=\sqrt2\,s_i^1$。由[平面投影](../continuation/ising/growth.md#证明-1)，二者分别为
$$
 \int |\widehat f(k)|^2 C_{2n}(k)\,d^*k,\qquad
 \int |\widehat f(k)|^2 C_n(k)^2/C_0(k)\,d^*k ,
 \qquad d^*k=dk/(2\pi)^2.
$$
故 (1) 也给出 $B(f)/L(f)$ 的无界性。确实在 $\pm k$ 两个邻域取实偶连续频窗，用三角多项式一致逼近，再缩小邻域。两乘子均受可积的 $C_0$ 控制。该步骤已在热力学极限以后，有限格点支持可依赖 $n,k$。只用有限几何比较时，有限窗可先固定，再将零层投影由有限方片从下逼近。

## 同时约束两个方向的增长

取 $1<l<x<r<2$。按[宽横窗](../spectrum/slab.md#选原始半径)的选法，在 $X_{2^j}2^{-lj}$ 的每个历史纪录 $j$ 之后，取 $X_{2^i}2^{-ri}$ 在 $i\ge j$ 上的最大处，令 $R=2^i$。最大值可取，且该处仍为前一种纪录。于是
$$
  X_d/X_R\lesssim (d/R)^l\quad(1\le d\le R),\qquad
  X_d/X_R\lesssim (d/R)^r\quad(d\ge R).
$$
沿子列用[三维谱 (4)–(5)](../continuation/ising/plane.md#一个正窗排除混合质量)取 $\widehat V(p/R)/X_R$ 的极限。小球界排除接触项，大球界排除无质量原子，极限为
$$
                 \phi(|p|^2)=\int_{(0,\infty)}\frac{d\sigma(\lambda)}
                                                        {|p|^2+\lambda}
$$
且 $\sigma\ne0$。写
$$
 A_a(k)=\int \frac{e^{-a\sqrt{|k|^2+\lambda}}}
                        {2\sqrt{|k|^2+\lambda}}\,d\sigma(\lambda),
                            \qquad a\ge0 .
$$

若 $R k_R\to k\in (0,\infty)^2$，令 $n=\lfloor aR\rfloor$，则
$$
            \frac R{X_R} C_n(k_R)\longrightarrow A_a(k).             \tag{2}
$$
事实上对法频 $p/R$，$1\le|p|\le\pi R$ 时被积谱除以 $X_R$ 至多 $C|p|^{-l}$，由[轴谱比较](../../infrared/sharpness/extension.md#去掉绝对可和性条件)和上列向内增长界。在 $|p|\le1$ 用非零切频给出常数界，故可直接积分。还要用到当 $R k_R\to0$ 时对每个固定 $p\ne0$，被积谱仍趋于 $\phi(p^2)$。这是[宽横窗 (6) 前的轴谱夹逼](../spectrum/slab.md#逐横频的转移谱)。具体地，从 $(|p|/R,k_R)$ 向两个小坐标各挪 $\epsilon/R$，由面对角反射，所得较平衡频率的谱加常数上控原谱。向下比较用各小坐标增大 $\epsilon/R$。前者的常数来自移至高频的另一项，有一致红外界。取极限后再送 $\epsilon\downarrow0$ 即可。

若 $\inf\operatorname{supp}\sigma=0$，取 $k=(1,1)$。把 $dm=d\sigma/(2\sqrt{|k|^2+\lambda})$ 归一化，得到有限概率律，写 $Y=\sqrt{|k|^2+\lambda}-|k|$。于是
$$
          \frac{A_0(k)A_{2a}(k)}{A_a(k)^2}=
                 \frac{\mathbb E e^{-2aY}}{(\mathbb E e^{-aY})^2}
                      \longrightarrow\infty .                       \tag{3}
$$
确实 $Y$ 没有零原子，支撑触及零。按 $e^{-aY}$ 倾斜后归一的测度给任意 $[0,\epsilon]$ 的质量趋一。对该区间用 Cauchy 后缩至零即得 (3)。由 (2) 得 (1)。

若有正质量隙，记 $U=A_0(0)\in(0,\infty)$，有限性由 (2) 和正质量隙得出。对每个 $\epsilon>0$，可选 $0<s_R<1/R$ 使
$$
                R C_0(s_R,s_R)/X_R=(1+\epsilon)U .
$$
确实 $s=1/R$ 处极限严格小于 $U$，而对固定 $R$，$s\downarrow0$ 时 $C_0(s,s)\to\infty$。后一结论只用在 $2s<\omega<c$ 上积分轴谱下界
$\widehat V(\omega,s,s)\gtrsim X_{\lfloor1/\omega\rfloor}\gtrsim1/\omega$，见[端点下界](../../continuity/endpoint.md)。由 (2) 必有 $Rs_R\to0$。在 $C_n-C_0$ 中，$|p|<\delta$ 部分乘有 $\cos(np/R)-1$，归一后至多 $C a^2\delta^2 (1+\epsilon)U$。其余频率可按 (2) 后的夹逼取极限，得到
$$
      R C_n(s_R,s_R)/X_R\longrightarrow A_a(0)+\epsilon U.
$$
于是先固定 $a,\epsilon$ 送格距，再送 $a\to\infty$，比值趋于 $(1+\epsilon)/\epsilon$。最后令 $\epsilon\downarrow0$，亦得 (1)。这一步使用[静态分量](../spectrum/static.md)的机制，允许任意正质量隙上的混合谱。

## 回归核上的幂次和两阶占时

现在取 W 及[两端同幂的回归核](../onset/recurrent.md)。设其增长幂为 $1<\beta<2$，按 $g_R=V(Re_1)$ 归一，以下 $\sigma,A$ 也用该归一。对任一固定 $k\in(0,\infty)^2$，
$$
  \boxed{\qquad
        \frac{A_0(k) A_{2a}(k)}{A_a(k)^2}
                         = a^{1-\beta/2+o(1)}
                        \qquad(a\to\infty).
       \qquad}                                                       \tag{4}
$$
由 $4\pi t G(te_1)=\int e^{-t\sqrt\lambda}\,d\sigma(\lambda)=
t^{\beta-2+o(1)}$，有
$\sigma([0,u])=u^{1-\beta/2+o(1)}$ 于 $u\downarrow0$。上界取 $t=u^{-1/2}$，下界取 $t=u^{-1/2-\delta}$，$\lambda>u$ 的部分用 $e^{-t\sqrt u/2}$ 乘 $t/2$ 处的积分控制，最后令 $\delta\downarrow0$。因 $\sqrt{|k|^2+\lambda}-|k|\asymp_k\lambda$ 在小正区间成立，同样截断给
$e^{a|k|} A_a(k)=a^{\beta/2-1+o(1)}$，即得 (4)。

给出只涉及真实跨面桥的版本。取 $a>0$，非零实光滑紧支函数 $b$ 在切向平面上，取
$$
 d_M(z)=c_M(-\Delta_z)\,[b(z/M)\cos(k\cdot z)],
                      \qquad \|d_M\|_2=1 .
$$
在高度 $\lfloor aR\rfloor$ 的层上用磁权 $d_M(j/R)/(R^2\sqrt{g_R})$ 得 $f$，另一端用 $\theta f$。写 $\mu$ 为这份有号普通桥，$B=\int1\,d\mu$。对真零层 $S$ 取 $0\le\chi\le1$ 光滑紧支，原点邻域恒一，定义
$$
 T_D=\frac1{R^2 b_R}\sum_{i\in S}\chi(i/(DR))T_i,\quad
                 J_j=\int T_D^j\,d\mu .
$$
按热力学、格距、$D\to\infty$、$M\to\infty$ 次序，
$$
           \boxed{\qquad
                  \frac{B J_2}{J_1^2}
                  \longrightarrow
                       2\frac{A_0(k) A_{2a}(k)}{A_a(k)^2}.
                 \qquad}                                           \tag{5}
$$
这里 $b_R$ 是二荷单位，与母窗 $b$ 不同。先对两端分解为正窗之差，用[薄端的链积分](../replica/roughend.md#结论)和[面钟](../nullcone/face.md#面端和面钟)的无筛选公式。记 $p=(G*f_\infty)|_S$，其中 $f_\infty$ 是高度 $a$ 的连续面窗。则 $B$ 趋于 $G(f_\infty,\theta f_\infty)$，$J_1,J_2$ 趋于
$$
        \alpha\int_S \chi(\cdot/D)p^2,\qquad
               2\alpha^2(\chi(\cdot/D)p,G_S\chi(\cdot/D)p).
$$
$\alpha$ 为磁链系数。对固定 $M$，由 $d_M$ 的 Laplace 算子及 Yukawa 核的空间二阶导数界，远处 $p(z)=O_{M,a}((1+|z|)^{-3})$，所以可用支配收敛送 $D\to\infty$。用切向 Fourier 变换后，三式分别是对
$|\widehat d_M(\xi)|^2 d^*\xi$ 积分，乘子为
$$
      A_{2a}(\xi),\qquad \alpha A_a(\xi)^2,\qquad
                 2\alpha^2 A_a(\xi)^2 A_0(\xi).
$$
其中 $A_0(\xi)\lesssim 1+|\xi|^{-1}$，由面核的局部可积性或 (2) 得到。$|\widehat d_M(\xi)|^2 d^*\xi$ 集中到 $\pm k$ 各半，$|\xi|^4$ 因子保证原点附近仍能去掉上述三项的奇性。求商即证 (5)。

在这种回归极限上，只要在一列 $a\to\infty$ 证明 (5) 左端有 $a^{o(1)}$ 上界，即可排除 $\beta<2$。本页没有取得该上界。有号桥上 (5) 不是概率矩比。特别地，若 $H(f)$ 为同侧桥的有号硬触面质量，即使有 $H(f)+B(f)\le2 L(f)$，也只由 (1) 推出某些切频上 $H(f)$ 必须为负，不能直接得 $B(f)\le2L(f)$。因此单频检验需保留同侧项的符号，或直接研究跨面占时。
