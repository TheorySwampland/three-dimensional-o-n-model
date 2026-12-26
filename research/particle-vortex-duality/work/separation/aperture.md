# 两倍阈值上方的质量矩阵，阈宽只损失平方根

**条件推导，待复核。** 取[单窗流阈值](front.md#结论)的正质量列。用该页 (2) 的真空法向谱尾和离点 Yukawa 表示的正质量测度 $\rho$，不需要柱曲率上界。特别适用于[两倍率方差差](../current/subtraction.md#只读同一窗的两个倍率)有上界的列。记 $0<\mu_0\le\mu\le\mu_1$。任意 $0<\delta\le1,\ D=2\mu+\delta$，有
$$
    \boxed{\quad
       \int_{[2\mu,D]}\left|\sum_{l=0}^n a_l M^{2l}\right|^2d\rho(M)
          \ \ge\
          \exp\!\left[-C(n+1)\delta^{-1/2}\log(e/\delta)\right]
                                \sum_{l=0}^n |a_l|^2 .
      \quad}                                                       \tag{1}
$$
这同时放宽[先前的阈值端质量矩阵](../bound/edge.md)的输入和阈宽损失。常数只依赖两质量界和谱尾常数。正对数容量及删掉有限多个窄区间的推论用[对数能估计](../bound/capacity.md#从多项式到质量分布)，代入新指数即可。紧段总质量由法向能量谱的稍大固定区间控制。

## 在真空局部荷上作质量微分

给定空间间距 $L$，沿用[两片与空间切口](front.md#取空间分隔的两片)的 $A,B,\chi_L$。固定 $n$，先只考虑
$$
             P(s)=\prod_{j=1}^n(1-s/s_j),\qquad
                         4\mu^2\le s_j\le D^2 .
$$
允许空乘积。取中心平移量 $y\in\mathbb R^2$，将 $\chi_L(x)$ 换成 $\chi_L(x-y)$。对 $|y|\le1/4$，时间 $|t|\le L/2-4$，仍有[真空局部荷 (1)](causality.md#真空交换子)，右端与 $t,y$ 无关至快速误差。令 $g(t)$ 为支在该时间段内部的实偶光滑窗，积分一，满足[真空端 (4)](front.md#取空间分隔的两片)所用的快降。$k(y)$ 取非负实偶光滑、积分一、支在 $|y|<1/4$。用下面的实测试积分该恒等式，
$$
              P(-\partial_t^2+\Delta_y)\,[g(t)k(y)] .
$$
积分值为一，故右端的主项不变。对每个固定的 $L,n,\delta,g,k$，上述测试一阶绝对可积，因此格距极限消去原文的全部快速误差。

令 $d\Sigma_R(E,p)$ 为 $R^2B_t\Omega$ 的物理能量动量谱。其能量边缘为 $\sigma_R$，紧能量段上动量支撑一致有界且极限满足 $|p|\le E$，见[原格谱锥](../thermal/cone.md)。沿任一进一步聚点，法向离点核给出
$$
          d\Sigma = \frac{|p|^2}{2E}
                     \frac{d^2p}{(2\pi)^2}\,d\rho(M),
                \qquad E=\sqrt{M^2+|p|^2}.                         \tag{2}
$$
确实在正时间留出空带，格距高能尾可由真空谱尾一致略去，联合 Laplace 和 Fourier 唯一性给出该式，和[阈值窗测度 (2)](../bound/edge.md#交换子与读数窗)相同。不用连续极限的带间流算子。

由真空 Cauchy，(4) 的右端现在可以写成
$$
          C L^2\left(\int |\widehat g(E)|^2
                                   |P(E^2-|p|^2)|^2\,d\Sigma\right)^{1/2}.
                                                                    \tag{3}
$$
说明格点空间平移的处理。在 $y$ 上为固定微分阶数时，按光滑函数的格点体元求和，
$$
        R^{-2}\sum_x \chi_L(x/R-y)
                e^{\mathrm i p\cdot x/R}
               \longrightarrow e^{\mathrm i p\cdot y}\widehat\chi_L(p)
$$
于动量紧集一致，Fourier 符号取正。可直接把这个极限代入对微分后测试的积分，空间因子至多 $C L^2$，$\widehat k$ 模至多一。时间上微分产生有限次能量幂，空间微分保留在测试上时只付该固定测试的一阶绝对范数。故在送格距时高能尾仍由 $\widehat g$ 及 (2) 号[谱尾上盖](front.md#结论)一致吸收。极限后才把固定微分组合成 $P(E^2-|p|^2)$。由此 (3) 上盖 $c e^{-\mu L}/L$。

## 同时保持次数和阈宽

取[余弦窗](front.md#固定时间宽度的余弦)的同一 $v$，改成
$$
         U=L/2-6-2n,\qquad
         \widehat g(E)=\widehat v(E)^{2n+1}
                      \frac{\cos(U\sqrt{E^2-D^2})}{\cosh(UD)} ,
$$
$L$ 取到 $U>1$。初值是 $2n+1$ 份 $v$ 的卷积，有限传播给所需时间支撑。实轴上 $|\widehat v|\le1$ 且 $(1+E)|\widehat v(E)|\le C$。于是对 $M\le E$，
$$
              |P(M^2)|\,|\widehat v(E)|^{2n+1}
                                    \le C^{n+1}|\widehat v(E)| .
$$
先对 $E\ge D$ 使用此式，支付任意质量的高次幂，只损失 $C^{n+1}$。其余 $2\mu\le E\le D$ 处保留原来的 $P$，因 $|p|\le D$ 且 $\rho$ 的谱底是 $2\mu$，由 (2) 得
$$
          \int_{E\le D}|P(M^2)|^2\,d\Sigma
                \le C_{\mu_1}\int_{[2\mu,D]} |P(M^2)|^2d\rho(M)
                =: C_{\mu_1}\lambda_P^2 .
$$
余弦在低能段只需 $2\exp[-UD+U\sqrt{D^2-4\mu^2}]$，在高能段只需 $2e^{-UD}$。代回 (3)，得
$$
           c\ \le\
           C^{n+1} L^3 e^{-\delta L/2}
                     \big(1+e^{C L\sqrt\delta}\lambda_P\big).
$$
选 $L=C_1(n+1)\delta^{-1}\log(e/\delta)$，第一项至多为左边一半。故
$$
             \lambda_P\ge
                      \exp[-C_2(n+1)\delta^{-1/2}\log(e/\delta)] .
$$
这里使用 $\log(n+1)\lesssim n+1$，没有另乘随次数增长的对数。

## 从指定根到全矩阵

把测度限制到 $[2\mu,D]$ 后按 $M\mapsto M^2$ 推前。上式对所有次数成立，故测度的支撑不是有限集。在相应的 $L^2$ 中将每个正交多项式归一到零点取值一。其所有根都在 $[4\mu^2,D^2]$ 内，因而其范数有上节下界，系数向量的二阶范数至多 $(1+(4\mu_0^2)^{-1})^n$。把任意 $\sum_{l=0}^n a_l s^l$ 在这组正交基上展开，先用系数向量的三角不等式及 Cauchy，再用 $L^2$ 正交性，至多额外损失 $C^{n+1}$。这给出 (1)。
