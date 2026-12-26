# 一条轴向频谱的相对平坦性给出牛顿高斯切线

**研究推导，待复核。** 三维零场最近邻铁磁单位球面模型，固定有限整数 $N\ge3$。在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先取[平移不变的周期热力学极限](../../continuity/sphere.md#定理)。不使用 $\beta_*$ 与自发磁化起点的等同。下文既不假定 W，也不要求红外振幅有正下界。只沿指定尺度列得到高斯性。

## 判据

记 $X_i^a=\sqrt2\,s_i^a$，$G(i)=\langle X_0^1 X_i^1\rangle$，$g_R=G(R e_1)$，$X_R^{\rm box}=\sum_{i\in Q_R}G(i)$，$Q_R=[-R,R]^3\cap\mathbb Z^3$。 Fourier 逆变换用 $dp/(2\pi)^3$。以下 $0+$ 在其它坐标为正时逐坐标单调取极限。置
$$
 \kappa(t)=(1-\cos t)\widehat G(t,0+,0+),\qquad k_R=\kappa(1/R).
$$
$\kappa$ 非减，$0<k_R\asymp X_R^{\rm box}/R^2$。若 $R\to\infty$ 的整数列满足
$$
              \frac{\kappa(2/R)}{\kappa(1/R)}\longrightarrow1,       \tag{1}
$$
则
$$
 \begin{aligned}
  \frac R{2k_R}G(\lfloor R x\rfloor)&\longrightarrow \frac1{4\pi |x|}
                  &&\text{在离开零点的紧集上一致},\\
  \Psi_R^a(f)&=\frac1{\sqrt{2k_R}\,R^{5/2}}
                 \sum_i f(i/R)X_i^a .
 \end{aligned}                                                       \tag{2}
$$
$\Psi_R$ 的所有固定光滑紧支测试联合收敛到 $N$ 个独立的无质量高斯自由场，协方差如 (2) 首行，且所有混合矩收敛。因而任意固定非负非零光滑体积窗的自身方差单位四阶亏损趋零。

这给[递减磁振幅](../arrival/radial.md)以外的一个单步检验。所借用的频谱方法见 D’Ambrosio [引理 2.3、2.4 及命题 2.6](https://hexagonmath.org/pdf/2612.07484v1#page=8)。该文[定理 1.4](https://hexagonmath.org/pdf/2612.07484v1#page=3)要求 $2\le N\le4$ 和盒方差 $Y_R$ 满足 $\lim Y_R/R^5>0$。其[第 5.4 节](https://hexagonmath.org/pdf/2612.07484v1#page=23)从单色转向多色时使用逐项非负的 Wick 差。若只有红外单位的 $2m$ 阶矩误差 $o(1)$，改用盒方差单位还要乘 $(Y_R/R^5)^{-m}$，见该文[第 8.2 节](https://hexagonmath.org/pdf/2612.07484v1#page=30)的范围说明。以下分别在相对单位识别二点，并用正交亏损的二次型传递四点。

## 相对频谱

先说明各分量下的输入。$G$ 非负，平移、立方与内部对称以及坐标和面对角的反射正性由偶周期极限保留。混合性与周期红外界给 $0\le\widehat G(p)\le C|p|^{-2}$，无零频原子。只使用上述频谱引理证明中的二点部分，允许红外常数依赖模型。因此 $\widehat G$ 在各坐标非零的开立方体内有连续代表，关于各 $|p_i|$ 非增，$(1-\cos p_i)\widehat G$ 关于 $|p_i|$ 非减。在两坐标为 $s+t,s-t$ 且 $s>|t|$ 及 $s+|t|<\pi$ 时，固定 $t$ 和余下坐标，$(1-\cos s)\widehat G$ 关于 $s$ 非减。这里需要的是引理 2.3 的 (M1)–(M3)，没有假定高分量周期态属于该文的态类。

由引理 2.4 的逐坐标比较，$p\in[1/(4R),1/R]^3$ 时 $\widehat G(p)\gtrsim R^2 k_R$。确实把 $\widehat G(1/R,0+,0+)$ 作为比较中较大的值即可。另一方面逐坐标单调及 $\kappa$ 的单调性给
$$
      0\le \frac{\widehat G(p/R)}{2 R^2 k_R}
                     \lesssim 1+|p|^{-2}\qquad(|p|_\infty<\pi R).  \tag{3}
$$
对 $|p|_\infty\ge1$ 只向零移动两坐标并缩短最大者到一，对更小的 $p$ 使用 $\kappa(|p|_\infty/R)\le k_R$。把两界用在 $Q_R$ 指示的方差，得此方差可比 $R^5 k_R$。下界只用上述小立方体，那里 Fourier 和的模可比 $R^3$。上界用归一的几何级数乘积 $C\prod_j\min(1,|p_j|^{-1})$ 和 (3)。盒方差介于 $c R^3 X_R^{\rm box}$ 与 $C R^3 X_{2R}^{\rm box}$ 之间，又 $X_{2R}^{\rm box}\lesssim X_R^{\rm box}$，后一式见[轴值和与盒内和](../../large-charge/tensorhardy.md#轴值和与盒内和)。这给出 $k_R$ 的比较及正性。

(1) 传给所有固定倍率，
$$
                   \kappa(a/R)/k_R\longrightarrow1
                      \qquad(0<a<\infty).                         \tag{4}
$$
事实上固定两个横频，对几乎处处的取值，轴向截面由引理 2.3 证明中的 Poisson 核混合给出。故乘 $y=1-\cos t$ 后是 $y/(A+B y)$ 的非负混合，$A,B\ge0$ 且不同时为零。设 $y_b=1-\cos(b/R)$。对于每一项 $h$ 都有
$$
            |h(y_a)-h(y_1)|\le C_a [h(y_2)-h(y_1)] .
$$
由差分公式右左之比的控制只需 $|y_a-y_1|/(y_2-y_1)$ 和 $(A+B y_2)/(A+B y_a)$ 有上界。积分后让两横频趋零即得 (4)。$a$ 取正紧区间时一致。

## 从轴向到空间

由 $k_R$ 的比较可用 Qiu [命题 5.1](https://arxiv.org/pdf/2612.26587v1#page=19) 的紧性、混合矩收敛及空间旋转结论。高分量的块矩输入可按[注 7.3](https://arxiv.org/pdf/2612.26587v1#page=31)核对。给有限图加 $\exp(t|\sum_i w_i s_i|^2/2)$，其中 $w_i\ge0$ 且 $t\ge0$，只是把每条耦合加 $tw_iw_j$ 并乘常数。故 D’Ambrosio [推论 1.4(b)](https://hexagonmath.org/pdf/2612.05780v1#page=2) 的非正四阶累积量适用于倾斜后的每个投影。按注 7.3 所需的 $t$ 区间即可得到块矩界。所有这些操作先在有限图做，热力学极限后只保留零场的结论。对换算常数再取收敛子列即可。

沿任一子列再取聚点，由 (3) 和 Fourier 变换知极限协方差有径向频谱密度 $H(|p|)$。具体地把 (3) 左边在立方体外延零，可先在有界集上按该上界取弱极限，光滑测试的格点 Fourier 和除 $R^3$ 后由分部有一致任意阶衰减，故弱极限就是场的协方差谱。为把 (4) 传到这个密度，取 $p=(r,v,w)$，其中 $r$ 位于固定正紧区间，$0<v,w\le\epsilon r$，$\epsilon<1/4$。由 (M1) 的上界为 $\widehat G(r/R,0+,0+)$。由 (M3) 把 $(r-v,0+)$ 同时移动到 $(r,v)$，再对 $(r-v-w,0+)$ 作同样比较，得到下界
$$
 \widehat G(p/R)\ \ge  \frac{1-\cos((r-v)/(2R))}{1-\cos((r+v)/(2R))}
  \frac{1-\cos((r-v-w)/(2R))}{1-\cos((r-v+w)/(2R))}
                 \widehat G((r-v-w)/R,0+,0+) .
$$
涉及零坐标时先用正坐标的式子再取极限。除以 $2R^2 k_R$ 后，在这个正测度角域上由 (4) 得
$|p|^2 H(|p|)=1+O(\epsilon)$ 几乎处处成立。域内每个内半径都有正球面测度，故由径向性送 $\epsilon\downarrow0$ 得 $H(|p|)=|p|^{-2}$ 几乎处处。这样避免了在测度零的轴上直接读取弱极限。

空间点值收敛由[跨空带的微分](../../continuity/prediction.md#跨空带的微分)给出。在格点距离可比 $R$ 时，$G\lesssim X_{CR}^{\rm box}/R^3\lesssim k_R/R$，一阶格差再多一因子 $R^{-1}$。后者在最大坐标方向留正比 $R$ 的间隙，用正转移及横动量锥即可。故离开原点有局部一致聚点，由已有的分布收敛只能是 (2) 的核。

## 用两枚相同窗的正性消去四点亏损

在极限里记普通核为 $P(x,y)=1/(4\pi|x-y|)$。对于两个正交色 $X,Y$，令
$$
 a(ij;kl)=P(i,j)P(k,l)-\langle X_iX_jY_kY_l\rangle,\qquad
 S(x,y;u,v)=\tfrac12\{a(xu;yv)+a(xv;yu)\}.
$$
先在格点用[正交亏损的符号](../traceaxis/exchange.md#正交亏损的符号)，对 $u,v$ 为非负窗，$S(\cdot,\cdot;u,v)$ 半正定。单点 $x$ 的对角至多 $G(x,u)G(x,v)$，由指定实色配对非负。逐点 Cauchy 传到极限得
$$
      |S(x,y;u,v)|\le
          \sqrt{P(x,u)P(x,v)P(y,u)P(y,v)}.                         \tag{5}
$$
这里 $S$ 有局部可积的密度。为核对无对角质量，在格点先把根号界按算术平均上控为两个普通配对之和。每个配对都是两份二点测度的乘积，后者弱收敛到有密度的核，因而对角无质量。离开对角用 (2) 即得 (5)。半正定性按固定光滑窗保留。

固定其余三窗，若一枚变量可由坐标面与三窗支撑隔开，则 $S$ 对该变量调和。确实在这一腿取 $\Delta f$，反射平方的极限为零，因为 $P$ 在跨面位置调和。另一侧三个磁窗的反射范数由六阶界控制，故四点配对为零，普通配对同样为零。这是 D’Ambrosio [引理 5.2](https://hexagonmath.org/pdf/2612.07484v1#page=21) 的反射论证。以下把该文的线段容量和 Harnack 方法用于 $S$，只在第一对取相同测试，因而不需要 $S$ 在四个单点上逐项非负。

取三枚非负光滑窗 $h,u,v$，各在一座闭盒中，三盒在第一坐标上的投影互不相交。交换 $u,v$ 后可设 $v$ 的盒在包住 $h,u$ 的最小坐标盒之外，留有正间隙。将 $h$ 沿平行第二轴的直线切片，在横向再用半径 $\epsilon$ 的非负光滑近似单位磨平。对固定一条线 $\ell$，记所得细窗为 $h_{\ell,\epsilon}$。令 $b\in\ell$ 的第二坐标比三个盒的第二坐标都大至少一，取以 $b$ 为心半径 $\epsilon$ 的光滑概率窗 $v_{b,\epsilon}$。考察
$$
 U_\epsilon(x)= S(h_{\ell,\epsilon},h_{\ell,\epsilon};x,v_{b,\epsilon}).
$$
它非负，在一根沿 $\ell$、固定长度、半径 $C\epsilon$ 的圆柱外调和，圆柱覆盖细窗和 $v_{b,\epsilon}$ 的共同坐标盒。由 (5) 它一致有界且在无穷远趋零。确实 $P(y,z)$ 在细窗和 $v_{b,\epsilon}$ 之间有界，余下只需对每个横向切片积分 $|y_2-x_2|^{-1/2}$，该积分在有界纵区间上一致有界。这里使用了两份相同细窗的双线性型。

取 $\ell$ 上覆盖该柱且两端伸出一的线段 $I$。调和势 $\int_I |x-y|^{-1}d y_2$ 在柱面上至少为 $c\log(1/\epsilon)$，在 $u$ 的支撑上一致有界。由最大值原理，
$$
 S(h_{\ell,\epsilon},h_{\ell,\epsilon};u,v_{b,\epsilon})
                                  \lesssim 1/\log(1/\epsilon).
$$
现在让末腿变化。它是包住略扩大的 $h,u$ 两盒的坐标盒之外的非负调和函数，此连通开集同时含 $b$ 的固定邻域和 $v$ 的支撑。Harnack 不等式把上界传给 $S(h_{\ell,\epsilon},h_{\ell,\epsilon};u,v)$。将横向线参数在有界集上积分，按半正定性作 Cauchy，得
$$
   S\left(\int h_{\ell,\epsilon}d\ell,\int h_{\ell,\epsilon}d\ell;u,v\right)
                            \longrightarrow0 .
$$
这里 $d\ell$ 为横向面积，固定盒内常数可统一，或按 (5) 作支配收敛。两枚积分窗均光滑趋于 $h$，故 $S(h,h;u,v)=0$。

再用半正定性得 $S(h,k;u,v)=0$，$k$ 可任取。这样的盒乘积覆盖所有第一坐标互异的四元组，故 $S$ 几乎处处为零。按[两对变量的正性](../summable/average.md#两对变量的正性)中的三式相加减，$a$ 也为零，所有分量的四点都取 Wick 值。更高矩可直接用[实铁磁图锥管](../../continuity/cone-source.md)。有限图在轴向非负且逐点支配横向虚部长度的复源上，偶整函数的纯虚零点乘积把各高阶累积量控制在四阶绝对值的相应幂。用有限个参数在严格锥内插值取混合系数，见[六阶的证明](../summable/average.md#六阶)，任意固定阶同理。故所有混合矩均取高斯值，矩确定性完成 (2)。

## 反向使用

固定非负非零光滑体积窗 $f$ 和 $\delta>0$。设 $d_j$ 是 $R=2^j$ 时 $\Psi_R^1(f)$ 的自身方差单位四阶亏损。则
$$
    \#\{1\le j\le J:d_j\ge\delta\}
        \lesssim_{f,\delta} 1+\log(k_1/k_{2^J}).
$$
确实对充分大的坏点必有 $\kappa(2/R)/k_R\ge1+c_{f,\delta}$，否则用 (1) 反证。取对数相加即得。若沿 $J\to\infty$ 有 $\log X_{2^J}^{\rm box}/(J\log2)\to2$，则这些坏点为 $o(J)$。仍可能有稀疏的严格亏损尺度。此计数也没有给出可积二荷纪录的密度或任一尺度上的严格亏损。
