# 两次读数把全后验的局部能量提到四阶

**研究推导，待复核。** 取[单位体积信息](volume.md)的三维共形 XY 候选场，$1<q=2\Delta<3/2$，$\beta=3-q$。下文使用球面反射，但不要求有限谱带、真场 Markov 或报告屏蔽。设 $\mathcal Y$ 为任意一份观察资料，取自单位精度的真磁场白噪声报告，允许截到任意有界域、取任意降级通道。这包括本文末节的有限盒任意排列。则预测
$$
                      \mathbb E[\Phi\mid \mathcal Y]
$$
作为随机分布由一个逐点有四阶矩的函数给出。若 $0<\eta<3/4-\Delta$，可取满足
$$
      \boxed{\quad
       \|m(x)\|_4\le C_\eta,\qquad
       \|m(x)-m(x')\|_4\le C_\eta |x-x'|^\eta
                         \quad (|x-x'|\le1)
          \quad}                                                    \tag{1}
$$
的版本。这里 $m$ 只指条件均值而非真场。常数不随观察域大小或外面的报告数变化。以下先证明一个不依赖场论的条件预测不等式。

## 小的条件熵和两次噪声

给定外部资料 $W$，再对一个任意有限维隐信号 $X$ 作报告 $Y_\lambda=\sqrt\lambda X+Z$，$Z$ 是与隐变量、$W$ 均独立的标准高斯。记 $D_\lambda(W)$ 为给定 $W$ 的报告律对标准高斯 $\gamma$ 的相对熵。对隐变量上的任意 $|F|\le1$，容许同时依赖 $W$，令
$$
       g_\lambda=\mathbb E[F\mid Y_\lambda,W]-\mathbb E[F\mid W].
$$
则逐个 $W$ 有
$$
          \mathbb E[|g_\lambda|^2\mid W]\le C\sqrt{D_{2\lambda}(W)},
       \qquad
       \boxed{\quad \mathbb E[|g_\lambda|^4\mid W]\le C D_{6\lambda}(W).\quad}
                                                                    \tag{2}
$$
无需任何最坏条件下的次高斯界，$D_\lambda=\infty$ 时作空界。下文只用实 $F$。

固定 $W$，取同一份信号、独立两次噪声，得到 $Y_1',Y_2'$ 两份精度 $\lambda$ 的报告。记其联合律 $P$，两份相同边缘的乘积 $P_0$，及 $d=H(P,P_0)$。相加和相减的正交变换给精度 $2\lambda$ 的报告及一枚独立标准高斯，故
$$
              d^2\le D(P\Vert P_0)
                      =D_{2\lambda}(W)-2D_\lambda(W).
$$
记 $g_1,g_2$ 为相应的两份增量，$s=\mathbb E[g_1^2\mid W]$。因为 $s$ 也是 $F$ 与 $g_1$ 的配对，而两份 $g_i$ 给定隐变量后独立同律，
$$
        s^2\le\mathbb E_P[g_1g_2].
$$
在 $P_0$ 下该配对为零，$g_1g_2$ 的二阶范数为 $s$。该乘积绝对值至多四，因而在 $P$ 下的二阶范数至多 $s+4d$，直接把平方根密度换到 $P_0$ 后用三角不等式。再将 $P-P_0$ 拆为平方根之差乘平方根之和，得到
$$
                         s^2\le d(2s+4d).
$$
这证明 (2) 第一式。

为得到四阶，记精度 $3\lambda$ 的报告密度为 $f$，对应增量为 $u$，令 $P_\rho$ 为标准高斯平均，$\rho=1/\sqrt3$。低精度的密度及增量分别为
$$
                         a=P_\rho f,\qquad
                         g_\lambda=P_\rho(fu)/a .
$$
有 $\int_{a<1/2}a\,d\gamma+\int_{f>2}f\,d\gamma\le C D_{3\lambda}(W)$，由 $x\log x-x+1$ 的下界及数据处理。低密度集在 $\int a |g_\lambda|^4\,d\gamma$ 中的贡献至多这一量的固定倍；分子中取 $f>2$ 的部分也是如此，因为 $|P_\rho(fu\mathbf1_{f>2})/a|\le2$，四阶只需取一次并积分。在其余的项上用
$$
       \int |P_\rho(fu\mathbf1_{f\le2})|^4 d\gamma
         \le\left(\int f^2 u^2\mathbf1_{f\le2}\,d\gamma\right)^2
         \le4\left(\int f u^2\,d\gamma\right)^2 .
$$
第一步是高斯二阶到四阶收缩，可把四个相同平均写成四组联合标准高斯变量，相互相关系数为 $1/3$，协方差上界为 $2\operatorname{Id}$，用[高斯乘积界 (7)](../exit/path.md#恢复乘积)。第二步后用已得的 (2) 第一式，得到四阶结论。

## 全部外部都可以保留

先只读任意有界 $\Omega$ 内的整份 $Z=\Phi+W_0$，其中 $W_0$ 是独立白噪声。取小球 $B_r(x)$，给出其中以外的全部报告，记为 $W$。在球内只读任一有限组正交归一坐标，信号为 $\Phi$ 在这些坐标的值。则
$$
                            \mathbb E D_6(W)\le C r^3 .             \tag{3}
$$
确实对内端增精度至 $\lambda\in[0,6]$，在 $W$ 固定下相对标准高斯的条件熵对精度的导数，是该组信号后验均值的平方和的一半，见[精度凸性证明](volume.md#单位体积的信息)。给出整个 $\Omega$ 上精度六的报告可同时模拟当前两种精度，故该导数的真实平均至多是[白噪声的局部预测界 (7)](volume.md#从熵密度到局部条件均值)在半径 $r$ 的区域上的固定倍。积分即得 (3)。也可先对 $W$ 取有限个坐标，再对外部作递增极限。

由 (2)、(3)，对任意有界 $F$，
$$
    \|\mathbb E[F\mid Z]-\mathbb E[F\mid W]\|_4
                              \le C \|F\|_\infty r^{3/4}.           \tag{4}
$$
先在内端取有限表，后沿任意正交基取极限。若 $F$ 有统一的次高斯界，可截在 $C'\sqrt{\log(2/r)}$，四阶尾由条件 Jensen 支付。因此在 $0<r\le1$ 只多付 $C\sqrt{\log(2/r)}$。证明只给定外部真实有噪报告，没有给出边界附近的真磁场。

## 一枚消矩磁窗

取单位球内光滑实窗 $\psi$，各坐标矩在总次数小于 $k$ 时为零，记
$$
       F_{\ell,x}=\ell^{\Delta-3}
                    \int\psi((z-x)/\ell)\Phi^i(z)\,dz ,
                        \qquad 0<2\ell\le r\le1 .
$$
由径向反射及场的二点，
$$
                     \|\mathbb E[F_{\ell,x}\mid W]\|_2
                            \le C_\psi(\ell/r)^{\Delta+k}.           \tag{5}
$$
事实上可以先给定全部球外真场。反射球半径 $r$，将内态范数平方写为
$$
       c(\ell/r)^{2\Delta}\int\psi(u)\psi(v)
          \big(1-2(\ell/r)^2u\cdot v+(\ell/r)^4|u|^2|v|^2\big)^{-\Delta}
                                                                  \,du\,dv .
$$
对 $(\ell/r)^2$ 作 Taylor 至 $k-1$ 次，每个系数在两端各为相应次数的齐次多项式，故前 $k$ 项均消失。外端普通二阶范数给 (5)。任意固定高矩由配对界控制，例如与八阶插值给四阶上界 $C_\psi(\ell/r)^{(\Delta+k)/3}$。

在 (4) 取 $r=\ell^\alpha$，$\alpha<1$ 充分接近一，且 $3\alpha/4>\Delta+\eta$；再选 $k$ 使 $(1-\alpha)(\Delta+k)/3>\Delta+\eta$。大于固定常数的 $\ell$ 可直接用普通矩界。因而
$$
          \boxed{\qquad
              \|\mathbb E[F_{\ell,x}\mid Z]\|_4
                                 \le C_{\psi,\eta}\ell^{\Delta+\eta}.
                \qquad}                                           \tag{6}
$$
对任意由 $Z$ 降级的 $\mathcal Y$ 仍有相同结论，由塔式和条件 Jensen。此处 $3/4>\Delta$ 正好保证还原未归一局部平均时留下严格正幂。

## 点值及其空间差

取积分一、总次数一至 $k-1$ 的矩均为零的紧支光滑核 $\chi$，例如将任一光滑概率核的有限枚不同缩放作线性组合，以 Vandermonde 方程选取系数。先用 $\ell^{-3}\chi((\,\cdot-x)/\ell)$ 平滑场，再取条件期望，记为 $m_\ell(x)$。$m_\ell(x)-m_{\ell/2}(x)$ 由 (6) 有 $C\ell^\eta$ 的四阶界。$\chi$ 的一阶导数在一次处未必消矩，故对梯度也先取相邻两层之差。由 (6) 及分部积分，
$$
         \|\nabla(m_\ell-m_{\ell/2})(x)\|_4\le C\ell^{\eta-1},
$$
因差核在常数及所有所需次数上都消矩，其一阶导数也消矩。再由宽度一的一次微分及几何级数，得到 $\|\nabla m_\ell(x)\|_4\le C\ell^{\eta-1}$ 于二幂尺度。于是 $m_{2^{-j}}$ 逐点在四阶中收敛，尾部至多 $C2^{-j\eta}$。对 $|x-x'|$ 选与之同阶的一层，结合梯度界得 (1)。积分对光滑紧支测试后，原信号平滑由二点界在普通二阶中收敛，故极限就是所称的条件均值。

## 有限格表的后验协方差

在[有限表 (1)](volume.md#给定全表后一个自然盒的后验能量)的几何中取 $D$ 和全部观测 $Y_t=tX+B_t$。对任意 $t>0$，白噪声报告的精度 $u=C_1 t$ 足以模拟全表，常数 $C_1$ 只取决于窗幅度、直径和重叠。把坐标按 $u^{-1/\beta}$ 缩放后，白噪声精度化为一，条件均值的点值乘 $u^{\Delta/\beta}$。由 (1) 及 $L^2$ 窗算子上界得
$$
          \left\|\ \|\Pi_D m_t\|^2\ \right\|_2\le C l^3 t^{q/\beta}.
$$
因此还有
$$
   \begin{split}
     \left\|\int_0^{2t}\|\Pi_D C_s\|_{\rm HS}^2 ds\right\|_2
                      &\le C l^3 t^{q/\beta},\\
     \left\|\sup_{t\le s\le2t} s\|\Pi_D C_s\Pi_D^\top\|_{\rm op}\right\|_2
                      &\le C(1+l^3 t^{3/\beta}).
   \end{split}                                                     \tag{7}
$$
第一式令 $M_s=\Pi_D m_s$，$A_s=\int_0^s\|\Pi_D C_v\|_{\rm HS}^2dv$，则 $d|M_s|^2$ 的漂移为 $dA_s$。对 $A_s^2$ 求期望并先作适应积分、再作分部积分，有
$$
        \tfrac12\mathbb E A_u^2
             =\mathbb E\int_0^u A_s\,d|M_s|^2
                       \le\mathbb E[A_u |M_u|^2],
$$
Cauchy 即给所需界。第二式把[看过数据后的方向估计](volume.md#看过数据后选择方向)中的终点固定在 $4t$，对 $t\le s\le2t$ 得
$$
        s\|\Pi_D C_s\Pi_D^\top\|_{\rm op}
                          \le1+2t\,\mathbb E[|M_{4t}|^2\mid\mathcal F_s].
$$
一次 Doob 不等式即得第二式。这里所有过程在固定有限表均有全部有限矩，在该表上先作积分恒等式即可。上述证明并没有比较不同后验协方差的逐样本大小。
