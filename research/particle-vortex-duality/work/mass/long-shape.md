# 大间隔的三个二点读数排除深窗匹配

**条件推导，待复核。** 自旋侧取三维自由 XY，假设临界标准柱曲率一致有界，$R m_{\rm ax}(\beta_R)\to\nu\in(0,\infty)$。读[任一具有质量表示的分离净流二点](../bound/heating.md#结论)。规范侧取[GG 共同反项和深窗](proca.md#结论)，固定任意 $\kappa>0$，$d$ 充分小，物理电荷充分弱。比较的是实整数净流与单位磁通 $J$，允许规范侧有额外的非零实振幅和任意长度比。

## 结论

把自旋坐标调到流隙一，即用 $R'=\lfloor R/(2\nu)\rfloor$ 和流的原定标。取[反射三项](shape.md#一张任意非零法向窗)的任意固定非零法向窗 $h=e_0\eta(t)u(x)$，再要求 $\int u\ne0$。$\eta\ge0$ 支在正侧，两者光滑紧支。记
$$
        A_0(T)=Q(\vartheta h,\tau_T h),\quad
        A_1(T)=Q(\vartheta h,\tau_T\Delta h),\quad
        A_2(T)=Q(\vartheta\Delta h,\tau_T\Delta h).
$$
$\vartheta$ 只反射时间，$\tau_T$ 加入正间隔 $T$，$\Delta$ 为三维 Euclidean Laplace 算子，$Q$ 在各自的比较坐标上读出。置
$$
                 r=A_1/A_0,\qquad D=A_2/A_0-r^2.
$$
存在 $c,C,T_*>0$ 使所有 $T\ge T_*$ 都有
$$
 \boxed{\quad
     |r_{\rm GG}-r_{\rm XY}|\ge 1/4
       \qquad\text{或}\qquad
     D_{\rm GG}\le \tfrac12 D_{\rm XY},
        \quad D_{\rm XY}\ge c\exp(-C\sqrt{T\log T}).
        \quad}                                                     \tag{1}
$$
因此可在固定的一个大间隔只比较三项。与[固定间隔的三项检验](shape.md#自旋侧的一致范围)不同，此处一旦 GG 满足下述轻壳与相对隙条件，选电荷门槛就不再读自旋侧的常数。任意局部二点接触项均无影响。这与临界窗口同时改变电荷和长度的匹配仍是两个问题。

## 自旋侧的质量不能集中成孤立点

上述调节只改变长度与共同的流振幅。新列满足 $R'm_{\rm ax}\to1/2$。在这一单位下[实际单流谱底](../thermal/edge.md#下界与辅助场)为一，[阈值质量矩阵 (1)](../bound/edge.md#结论)可取 $\mu=1/2$，不需要可见磁场保留质量。记质量谱为 $\rho$。由[反射三项公式](shape.md#一张任意非零法向窗)，$A_j$ 是 $M^{2j}$ 在正测度 $w_T(M)d\rho(M)$ 下的积分，$w_T$ 由该页 $w(M^2)$ 的平面被积式多乘 $\exp(-T\sqrt{M^2+|p|^2})$。对 $T\ge1$，
$$
     w_T(M)\le C e^{-TM}\quad(M\ge0),\qquad
     w_T(M)\ge c_K T^{-4} e^{-TM}\quad(0\le M\le K).                \tag{2}
$$
上界直接去掉附加指数中的动量，下界只取 $T^{-1}\le|p|\le2T^{-1}$，必要时缩小内外半径的固定系数，利用平面因子在零处不消失及 $\eta$ 的正性。

[全频比较](../thermal/symbol.md#结论)给 $\rho([0,R_0])\le C R_0$ 对 $R_0\ge1$，所以 $A_0\le C e^{-T}$。另一方面对任意 $a\in\mathbb R$、$0<\delta\le1$，由阈值质量矩阵的一次多项式情形，
$$
   \frac1{A_0}
     \int (M^2-a)^2 w_T(M)\,d\rho(M)
       \ge c T^{-4}\exp[-T\delta-C\delta^{-1}\log(e/\delta)] .
$$
这里对数中的 $e$ 为自然底数。取 $a=r$ 及 $\delta=\sqrt{\log(T)/T}$ 得 (1) 的自旋下界。用零次多项式也得 $A_0\ge c\exp(-T-C\sqrt{T\log T})$。故任一 $M\ge1+\delta_0$ 的固定高端在归一后对 $r$ 的贡献趋于零，并有 $1\le r_{\rm XY}\le2$，只需 $T$ 足够大。

## 真实轻壳与相对空段

由[单流原子和余谱](proca.md#结论)，对全部充分弱电荷，允许的规范测度在去除共同正振幅后具有
$$
     \rho=Z\delta_{m_0}+\rho',\qquad
     Z\ge1/2,\quad\|\rho\|\le1,\quad
     \operatorname{supp}\rho'\subset[(1+\gamma)m_0,\infty),
                       \quad\gamma>0 .
$$
$m_0$ 已乘待选的长度比，$\gamma$ 只依赖固定 $\kappa$。例如可以预取 $\gamma=\min(\sqrt{8\kappa},2)/4$。按[深窗换单位](proca.md#改变深窗的单位)后仍满足这三个条件的族同样适用。

若 $m_0\ge2$，则 $r_{\rm GG}\ge4$。若 $m_0\le1/2$，用 (2) 对低原子下盖分母，对 $M>3/4$ 上盖分子，得
$$
                 r_{\rm GG}\le9/16+C T^4 e^{-T/4}<3/4
$$
对足够大 $T$ 一致。余下 $1/2\le m_0\le2$ 用 $m_0^2$ 作为方差的比较中心。此时分子中只有 $M\ge(1+\gamma)m_0$ 的测度，故
$$
                 D_{\rm GG}\le C T^4 e^{-\gamma T/2}
$$
由 (2) 和总量界直接得到。这就给 (1)。在两侧谱底已对齐时，光由[自旋质量矩阵](../bound/edge.md#结论)和相对空段也能立即排除全谱相同。

## 另外两种带荷或多流检验

若同时识别单位电荷磁场和单极，正磁质量 XY 在[纯磁投影取等](../radial/purity.md)下有流隙与磁隙之比二。GG 弱电荷在同一配平点由[单极主项](vortex.md#结论)和[孤立矢量](proca.md#结论)给
$$
                            \frac{m_J}{m_1}\sim e^2/E_1 .
$$
任意长度比不改此比值。若只用[纯磁守恒流](onset.md#谱底的类型)，其正质量底没有质量原子，也直接不合 GG 的轻壳。两种检查对所有 $\kappa>0$ 都适用。

若 $0<\kappa<1/8$，则 $\sqrt{8\kappa}<1$。由[轻标量的二流可见性](neutral-spectrum.md#读满低能的秩)，GG 的两流乘积减真空在低于单流质量处已有谱。而 XY 的[原格中性谱下界](../thermal/chemical.md#磁流联合空间中的谱隙)与[实际单流阈值](../thermal/edge.md)使任一同列中心化二流态的能量不低于单流隙。故只要识别这两个子空间的自配对，便也得到矛盾。这个检验可在完整联合律上作，若只给互离真流多点则要先确认所用二流态能由互离测试逼近。对 $\kappa>1/8$，[额外的偶部阈下谱](below.md#结论)比较的是 $2m_J$，并不违反 XY 自身的中性谱下界。不能据此替换前面的孤立壳检验。
