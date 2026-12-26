# 带荷楔实子空间的模群几何作用于中性观测

**研究推导，待复核。** 固定普通 GG 配平点。由[中性真空的楔对偶](wedge.md#楔上的模群)、[全部点场的类空交换](spacelike.md#结论)及[带荷实子空间的推进](boost.md#楔区的实子空间)推出下述作用。关键在于把真空上一次**右乘**的有界延拓，传给稠密的带荷场词。只需中性观测的强局域性。

## 结论

令 $W=\{x_1>|t|\}$，$W'$ 为相反楔。全点词空间记为 $\mathcal H$，真空中性循环空间为 $\mathcal V$。在 $\mathcal H$ 中取 $W$ 内所有形式自伴场词作用真空所得的实闭包 $K$，包含全部荷的点单极。写
$$
             S=J\Delta^{1/2}\qquad
           (S|_{K+iK}:u+iv\longmapsto u-iv).
$$
在 $\mathcal V$ 中用 $S_v,J_v,\Delta_v$ 表 $\mathfrak A_v(W)$ 的真空模数据。$X\in\mathfrak A_v(W)$ 或 $\mathfrak A_v(W')$ 时，以 $\widehat X$ 表它在 $\mathcal H$ 中的原观测，这是[忠实正规限制](localization.md#整个外部)的逆映射。则
$$
 \boxed{\quad
    \Delta^{is}\widehat X\Delta^{-is}
                       =\widehat{\Delta_v^{is}X\Delta_v^{-is}},\qquad
            J\widehat X J=\widehat{J_v X J_v}
                         \qquad(X\in\mathfrak A_v(W)).
      \quad}                                                       \tag{1}
$$
右侧第一式在原楔取提升，第二式在相反楔取提升。特别 $V_1(\theta)=\Delta^{-i\theta/(2\pi)}$ 在**所有整数扇区**同时实现磁流、热场的几何 boost。$J$ 同时反射 $t,x_1$，把整数扇区 $b$ 送到 $-b$。沿空间任一方向也有相应结论。下面说明这些实施对任意有界局部中性观测乃至[对偶网](dhr.md#结论)的含义。


## 右乘的有界延拓

记 $\sigma_s(X)=\Delta_v^{is}X\Delta_v^{-is}$。先取 $\mathfrak A_v(W)$ 中整个解析的 $X$，在每个有限水平条带上 $\sup\|\sigma_z(X)\|<\infty$。例如对任意有界 $X_0$ 以高斯核作 $\sigma_s$ 的弱积分即可。令
$$
                      B(X)=J_v\sigma_{-i/2}(X)J_v
                                 \in\mathfrak A_v(W').
$$
最后的归属由真空楔对偶。注意
$$
                          X^*\Omega = B(X)\Omega ,
\tag{2}
$$
因 $S_v X\Omega=X^*\Omega$，且 $\Delta_v^{1/2} X\Omega=\sigma_{-i/2}(X)\Omega$。要证明在全空间中有
$$
       \widehat X\operatorname{Dom}S\subset\operatorname{Dom}S,
              \qquad S\widehat X\xi=\widehat{B(X)} S\xi
                        \qquad(\xi\in\operatorname{Dom}S).
\tag{3}
$$

设 $P$ 为右楔中紧支的任一有限场多项式，允许带荷。$\mathscr E_\alpha$ 上的形式伴随记作 $P^\dagger$，$S P\Omega=P^\dagger\Omega$，且这些向量给出 $S$ 的图核心，因为图范数平方在 $u+iv$ 上为 $2(\|u\|^2+\|v\|^2)$。令 $Y$ 是右楔内线性磁流、热场酉群的有限乘积的有限线性组合，则
$$
                    S YP\Omega=P^\dagger Y^*\Omega .
\tag{4}
$$
确实先用有限阶多项式，逐枚酉因子按[共同域的整级数](real.md#线性场的指数)恢复。递归时也可把单个指数先插到一份多项式的任意两个因子之间，正反两种次序都在共同域收敛，闭性给 (4)。


现在以一致有界的这类 $Y$ 在强星拓扑下逼近 $\widehat X$。直接把 (4) 的右侧传极限没有依据，因为 $P^\dagger$ 可无界。选实非负的光滑近似单位 $\chi_\delta(a)$，质量一，支在 $W\cap\{|a|<\delta\}$ 中，时间上 Gevrey 阶 $\beta$。记全空间平移为 $U(a)$，对算子的平移为 $\alpha_a$。以
$$
                    Y_\delta=\int\chi_\delta(a)\alpha_a(Y)\,da
$$
代替 $Y$，(4) 仍成立。因 $W+a\subset W$，逐项可用 (4)，用闭算子图上积分即可。两侧的连续性可先在共同域中由 $U(a)$ 的连续性验证。

固定 $\delta$ 时，$Y_\delta P\Omega$ 强趋于 $\widehat X_\delta P\Omega$。另一侧有
$$
         Y_\delta^*\Omega =
           \left(\int\chi_\delta(a)U(a)\,da\right)Y^*\Omega
                   \longrightarrow
           \left(\int\chi_\delta(a)U(a)\,da\right)\widehat X^*\Omega
                    \quad\text{在 }\mathscr E_\alpha\text{ 中}.
$$
因为积分算子从 Hilbert 范数连续到每个共同域半范数，时间 Fourier 衰减为 $C_\delta e^{-c_\delta E^{1/\beta}}$，$1/\beta>\alpha$。故 (4) 可以先传到 $\widehat X_\delta$。

最后由 (2) 把平滑输入中的 $\widehat X^*\Omega$ 换成 $\widehat{B(X)}\Omega$。若 $\delta$ 足够小，$P^\dagger$ 的紧支撑对所有 $W'+a$ 仍严格类空。[闭包的图交织](localization.md#整个外部)给
$$
  \overline{P^\dagger}\,\alpha_a(\widehat{B(X)})\Omega
                         =\alpha_a(\widehat{B(X)})P^\dagger\Omega .
$$
对此式取相同 $\chi_\delta$ 平均，仍用图上积分。因平均后的输入已在共同域，左侧正是刚才 (4) 延拓后的右侧。令 $\delta\downarrow0$，右侧趋 $\widehat{B(X)}P^\dagger\Omega$，而 $\widehat X_\delta P\Omega\to\widehat X P\Omega$。这就得到 (3) 在图核心上的恒等式，再用闭性延拓。


## 从对合到推进

对 (3) 取伴随，得到 $\widehat{B(X)}^*$ 保持 $\operatorname{Dom}S^*$，且
$$
                    S^*\widehat{B(X)}^*=\widehat X^* S^*
$$
在该域上成立。也可直接把 (3) 与任意 $\operatorname{Dom}S^*$ 向量配对。取 $Y=\sigma_{-i}(X)^*$，则
$B(Y)^*=B(X)$。结合 (3)，得
$$
              \Delta\,\widehat X\xi
                   =\widehat{\sigma_{-i}(X)}\,\Delta\xi
                               \qquad(\xi\in\operatorname{Dom}\Delta)
\tag{5}
$$
且 $\widehat X$ 保持此域。

取 $\log\Delta$ 有界谱段内的 $u,v$，把
$$
                    (u,\Delta^{iz}
                              \widehat{\sigma_{-z}(X)}
                                              \Delta^{-iz}v)
$$
按两端能带解释为整函数。由 (5) 对 $\sigma_{-z}(X)$ 使用，函数在 $z\mapsto z-i$ 下不变。它在 $|\Im z|\le1$ 内一致有界，故为常数。实轴上即得 (1) 第一式。把 $z=-i/2$ 的恒等式用于 $\sigma_{-i/2}(X)$，以谱截断撤去第一端，得
$\Delta^{1/2}\widehat X\,\xi
 =\widehat{\sigma_{-i/2}(X)}\Delta^{1/2}\xi$
在有界谱段内成立。代回 (3) 得 (1) 第二式，先对 $\sigma_{-i/2}(X)$，再将 $X$ 换成 $\sigma_{i/2}(X)$。高斯卷积随宽度趋零强星逼近任意有界观测，所用提升均正规，故 (1) 对整个楔代数成立。


## 从一只楔到全网

任一有界开区 $D$ 可平移至 $W$ 内。[实标准子空间的平移关系 (1)](boost.md#楔区的实子空间)将其平移算子共轭成几何 boost 后的平移。模共轭 $J$ 对两条光射线的平移取逆，对沿棱平移保持，由[同一 Borchers 关系 (4.1)](https://arxiv.org/pdf/2010.07128#page=34)。所以 (1) 的两式也对 $D$ 中任一中性观测成立，右侧提升用对应的变换后开区。对热场、磁流的时空 Gevrey 测试取自伴生成元，便得在各扇区上的几何变换。$V_1(\theta)$ 与整数荷旋转交换，$J$ 是反酉且与该旋转交换，故后者反转荷数。任一其它空间方向的楔也一样，因有[完整正能谱锥](boost.md#质量曲面)及[完整类空交换](spacelike.md#结论)。这里不必假设绕空间的转动已经作用在带荷场上。

对[对偶网的表示](dhr.md#由外部等价延到对偶网)也可用同一结论。具体地，若 $T$ 为一个上述实施或若干个的乘积，$T_v$ 是相应真空实施，$L_{b,P}$ 是 $P$ 外的酉等价，则
$$
                         L'=T L_{b,P} T_v^{-1}
$$
在变换后 $P$ 的外部仍交织中性观测，且是线性酉算子，值在相应的扇区。对 $X\in\mathfrak B(D)$，取充分大的直立双锥 $D_1$ 包住变换后的 $D$，于是 $X'=T_v X T_v^{-1}\in\mathfrak B(D_1)$。可在 $D'$ 选充分小的直立 $P$，使其变换像含在 $D_1'$ 内一只直立双锥里，例如在远处取与推进方向正交的一次空间平移并缩小支撑。一般变换亦只需在足够远的类空射线上取小支撑。于是 (4) 型[外部定义](dhr.md#由外部等价延到对偶网)给
$$
                   T\,\pi_b(X)\,T^{-1}=\pi_{b'}(X').
\tag{6}
$$

这些实施的有限乘积若在时空上给出相同变换，且真空上作用也相同，它们的比值在各磁荷扇区与全局对偶网及平移交换。对于中性观测，因而已经得到不依赖分解的作用。尚未从该结论排除带荷空间中的额外交换子，更未将 $\mathcal M_d$ 自身认作该作用下的 Lorentz 标量。
