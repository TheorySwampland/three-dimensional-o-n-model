# 有界局部换荷排除纯二次接触

**研究推导，待复核。** 在原齐次 GG 任意连续可微质量或单侧真空中，取[真实磁通的正谱测度](../gauge/spectrum.md#从法向读数取零横动量) $\rho$，磁通单位为 $J=*F/(2\pi)$。使用[一枚正动量的记号](../critical/crossing.md#只看一枚正动量)
$$
        d\nu_R(M)=\frac{c_e^2 R}{1+M^2}
                      d\big[(m\mapsto Rm)_\#\rho\big]\,(M),
       \qquad
        F_R(v)=\int\frac{v^2(1+M^2)}{v^2+M^2}\,d\nu_R(M).
$$
以下不要求 $\|\nu_R\|$ 有共同上界。质量和真空可随 $R$ 变化，每次先去格距。

## 结论

假设有一枚固定大小的开双锥 $D$，在 $R D$ 中可取一枚[局部换荷收缩](charge.md#结论) $C_R$，荷 $b\ne0$ 固定。只需 $\|C_R\|\le1$、$\|C_R\Omega\|\ge c>0$、$R\|H^{1/2}C_R\Omega\|^2\le C$，以及该页给出的覆盖荷相位和类空磁通交换。则对任意 $0<\alpha<1$ 都存在常数 $c_\alpha>0$，使
$$
              \boxed{\qquad
                  \int e^{-M^\alpha}\,d\nu_R(M)\ge c_\alpha .
              \qquad}                                               \tag{1}
$$
特别地对任一固定 $\lambda>1$，
$$
            \lambda^2 F_R(1)-F_R(\lambda)\ge c_\lambda>0.           \tag{2}
$$
若 $F_R(1)$ 还有共同上界，则每个谱聚点都在 $[0,\infty)$ 的某个固定有界区间上有正质量，故[分离流二点 (4)](../critical/crossing.md#只看一枚正动量)非零。这里没有排除同时存在的零质量原子或二次接触项。

这给[一枚交替正方形](once.md#结论)或[二点的双对数积分](filter.md#结论)条件下的真空流检验。它也可独立用于任何来源的有界局域制备，只需其中一项具有上述性质。

## 空间平移的一个非零配对

按 $R$ 为单位，取一只固定实时间和空间的小开盒 $U$，使 $D+\xi$ 对所有 $\xi\in U$ 都在 $D$ 的同一远处，且彼此与 $D$ 严格类空分离。令 $C_{R,\xi}$ 为平移 $R\xi$ 的算子。则
$$
     \inf_R \sup_{\xi\in U}|(C_R\Omega,C_{R,\xi}\Omega)|>0 .         \tag{3}
$$
确实，这些配对是 $C_R\Omega$ 关于缩放平移的正联合谱测度的 Fourier 变换。质量至少 $c^2$，能量一阶矩有界，[正谱锥](../mass/addition.md#尖锥常数)给紧性。若 (3) 不成立，极限正测度的变换在 $U$ 上为零。在任一未来类时方向有上半平面延拓且实边界连续，故可沿该方向整条直线延伸零值。依次选三根独立的这类方向，从开片传播到原点，与总质量矛盾。

## 真实真空的法向流

固定一枚实空间窗 $f$，在 $D$ 外留出足够大的覆盖区，在所有平移盒附近为零，取实时间 Gevrey 窗 $g$，非负、积分一、支在零附近。可先把 $U$ 选得充分远，使[覆盖条件](../lattice/shifter.md#结论)对 $D$ 成立，窗支与各平移盒类空分离。令
$$
           Q_R=j^0\big(R^{-1}g(\cdot/R)\otimes f(\cdot/R)\big),
           \qquad Y=C_R^* C_{R,\xi}.
$$
由 $e^{i\theta Q_R} Y e^{-i\theta Q_R}=e^{-ib\theta}Y$ 及 (3)，
$$
                  c'|e^{-ib\theta}-1|
                   \le 2\|(e^{i\theta Q_R}-1)\Omega\| .
$$
这里先用两次三角不等式，再取 $\xi\in U$ 的上确界。特别 $\|Q_R\Omega\|\ge c'|b|/2$，无须对两个换荷算子的乘积取任何微分。

用[实时间单流的真空二阶矩 (4)](../lattice/sumcharge.md#固定时间窗的必要性)，按观察单位换元，有
$$
       \|Q_R\Omega\|^2
       =\int (1+M^2)\,d\nu_R(M)
              \int \frac{|p|^2|\widehat f(p)|^2
                                |\widehat g(\sqrt{M^2+|p|^2})|^2}
                            {2\sqrt{M^2+|p|^2}}
                           \frac{d^2p}{(2\pi)^2}.
$$
取 $1<\beta<\min(2,1/\alpha)$ 的 Gevrey 时间窗，则内层积分乘 $1+M^2$ 至多 $C_\alpha e^{-M^\alpha}$，得到 (1)。最后
$$
       \lambda^2 F_R(1)-F_R(\lambda)
           =\lambda^2(\lambda^2-1)
                         \int\frac{d\nu_R(M)}{\lambda^2+M^2}
$$
给 (2)。
