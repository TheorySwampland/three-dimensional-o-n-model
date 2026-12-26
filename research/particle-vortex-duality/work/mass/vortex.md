# 弱电荷时单极质量等于二维经典涡旋能量的主项

**研究推导，待复核。** 对 GG 的一份单位电荷复标量，全部整数面扇区、零增量配平族，取[定标点单极](../current/puncture.md#同一份原格族)及[真磁通](../gauge/spectrum.md)。$\kappa>0$ 和容许的 $d$ 固定，物理电荷 $e\downarrow0$。$E_b$ 为[二维涡旋的变分数](classical.md#连续的变分数)，不预设有极小元。$m_{b,N}$ 用物理距离计，$m_b$ 为[整个点词扇区谱底](packet.md#结论)。

## 结论

有
$$
 \boxed{\quad
 \begin{aligned}
    \lim_{e\downarrow0}\ \sup_{b\ge1}
            \frac{|e^2m_b(0)-E_b|}{b}&=0,\\
    \lim_{e\downarrow0}\ \limsup_{N\to\infty}\ \sup_{b\ge1}
            \frac{|e^2m_{b,N}(0)-E_b|}{b}&=0 .
 \end{aligned} \quad}                                              \tag{1}
$$
各自对负荷以共轭给出。特别有
$$
        \lim_{e\downarrow0}e^2\inf_{b\ge1}m_b/b
                     =E_\infty:=\inf_{b\ge1}E_b/b .
                                                                    \tag{2}
$$
原格的单位荷率下确界取前两次上、下极限后也给 $E_\infty$。由[定层恒源平台](../current/chemical.md)及[物理压强起压](../current/fugacity.md#结论)，任何相应物理压强聚点的时间恒磁源零区半宽乘 $e^2$ 也趋向 $E_\infty$。其中 $0<\kappa\le 1/8$ 时 $E_\infty=2\pi\sqrt{2\kappa}$，见[单位荷斜率的两端](value.md#结论)。

(1) 不说明每一 $e$ 的两种谱底相等，也不等价于有单粒子质量原子。这里 $e$ 是物理电荷，先送体积，每一个连续模型先各自去格距。弱电荷的主项可以对所有整数荷统一，未把 GG 的一个固定荷点场搬到 XY 的同名标量场。

## 固定荷的两面界

[分量周期的经典下界](value.md#结论)已给
$$
    \liminf_{e\downarrow0}e^2
        \liminf_{N\to\infty}m_{b,N}\ge E_b .
$$
同一推导把[格点全荷斜率 (8)](classical.md#所有格距的斜率)的
$v(j)=E_\infty |j|/(1+C_\kappa\epsilon)$
代入[一般周期函数的估计 (6)](value.md#加在每个截面上的非线性函数)，直接得
$$
   \liminf_{e\downarrow0} e^2
              \liminf_{N\to\infty}\inf_{j\ge1}m_{j,N}/j
                                        \ge E_\infty .             \tag{3}
$$
按[正距离差商](packet.md#温度和极限次序)两条下界同样给连续质量。

给上界，固定 $b$，先选 (1) 的[二维光滑试探](classical.md#连续的变分数) $(z,A_{\rm reg})$，要求 $z$ 在原点的固定邻域内为零。记其能量为 $\mathcal I$。写空间坐标 $x\in\mathbb R^2$、时间 $\tau$，$\theta$ 为 $x$ 的辐角。取
$$
          \psi_0=e^{ib\theta} z,\qquad
          A_0=A_{\rm reg}-b\,d\theta .
$$
$\psi_0$ 近原点为零，远处恒一，$A_0$ 在远处恒零。在穿孔平面上
$$
       |D_{A_0}\psi_0|=|D_{A_{\rm reg}} z|,\qquad d A_0=d A_{\rm reg}.
$$
以下 $d A_0$ 总按离轴值读取，轴上的整通量用原格的整数串实现。

取实径向光滑截断 $\chi$，原点附近为一，固定大圆外为零。空间一形式
$$
               A'=A_{\rm reg}-(1-\chi)b\,d\theta
$$
是**光滑紧支**。直串按 $[0,T]$ 的时间方向取，首端荷 $b$、末端 $-b$，$T>4$。在本页取平面方向使[完整串势](../convex/pole.md#紧支的确定场)在远离两端的长段趋于 $-b\,d\theta$。这也可从 $F=dA+2\pi *^{-1}s$ 看出，围绕正向长串的小圈有原始势环量 $-2\pi b$。若时间坐标约定相反，可同时改两端荷号。

沿用[轴向端部的截断](tube.md#一根轴向的试探) $\eta_T$，在 $[-1,T+1]$ 为一，支在 $(-2,T+2)$。在[带复标量的恢复界](recovery.md#允许的背景和结论)中，取
$$
 \begin{aligned}
    A_T&=\eta_T\chi A_{\rm C}+\eta_T A',\\
    \psi_T&=1+\eta_T(\psi_0-1).
 \end{aligned}
$$
$\psi_T$ 在整条闭串的固定邻域为零。记相对于三维 Coulomb 面的改动为
$$
       G_T=(\eta_T\chi-1)F_{\rm C}
             +d(\eta_T\chi)\wedge A_{\rm C}+d(\eta_T A') .
$$
有
$$
     \lim_{T\to\infty}\frac1T\left[
          \tfrac12\|G_T\|^2+
           \int \left(\tfrac12|D_{A_T}\psi_T|^2
                         +\kappa(1-|\psi_T|^2)^2\right)\right]
                                   =\mathcal I .                   \tag{4}
$$
确实 $G_T$ 第一项的平方积分有固定上界，因为离两枚端荷有正距离，单荷场在此平方可积。时间截断的导数支撑离串有固定距离，代价也有界。余下空间导数部分有固定的横向紧支，$d\chi$ 的支撑与串分离。令 $\tau=Tt$，$0<t<1$，由[直串的势公式](tube.md#磁场代价)在每个 $x\ne0$ 有 $A_{\rm C}(Tt,x)\to-b\,d\theta$。因此空间部分逐点趋于
$$
               -b\,d\chi\wedge d\theta +d A'
                                 =d A_{\rm reg} .
$$
径向截断导数处有统一上界，横向积分和 $t$ 积分皆可取极限，第一项与它的交叉项除以 $T$ 消失。对标量，空间微分只要在 $\psi_0$ 不恒零的区域处理，那里同样远离串，$A_T\to A_0$。时间端段代价有界。由支撑和有界性得到 (4)。

以[正时间转移的比值](tube.md#读出率)读 $1,T$ 两处，使用[轴向试探 (1)](recovery.md#允许的背景和结论)，
$$
     \limsup_{e\downarrow0} e^2 m_b(0)
       \le \frac{\pi b^2+\tfrac12\|G_T\|^2+
           \int (\tfrac12|D_{A_T}\psi_T|^2
                         +\kappa(1-|\psi_T|^2)^2)}
                    {T-1}.
$$
以各层的 $m_{b,N}$ 先取 $N\to\infty$ 上极限，有同一上界。在此才送 $T\to\infty$，得上界 $\mathcal I$，再对初始二维试探取下确界。故对每个固定荷 (1) 成立。

## 统一所有整数荷

以 $a_j$ 表 $e^2m_j$ 或 $e^2m_{j,N}$，都是非负次可加族。给定 $\delta>0$，先固定 $p$ 使 $E_p/p<E_\infty+\delta$。对足够小的 $e$，再对足够细的格距，或在连续族上，已有 $a_p/p\le E_\infty+2\delta$ 且 $a_1\le C$，其中 $C$ 可固定。对任意 $j=np+l$，$0\le l<p$，由次可加得
$$
        a_j/j\le E_\infty+2\delta+Cp/j .
$$
另一方面由 (3) 在同样范围有 $a_j/j\ge E_\infty-\delta$。因 $E_j/j\to E_\infty$，这对所有充分大 $j$ 同时给误差至多 $3\delta$。余下有限项用固定荷结论即可。上式用的原层谱加法见[格点谱的带动量加法](../lattice/spectrum.md#带动量的加法)，连续用[同一平移下的加法](addition.md#结论)。这完成 (1)–(2)。
