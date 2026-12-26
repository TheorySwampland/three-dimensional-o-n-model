# 所有原格剂量的熵、预测和删片代价

三维 $\beta_\chi$ 全格零场自由 XY，$G(x)=\mathbb E(s_0\cdot s_x)$，$X_r=\sum_{Q_r}G$。只假设标准柱曲率一致有界。$H$ 为格边与 $L$ 同阶的长方体或固定比例立方壳，$N=|H|\asymp L^3$。给定两端时，$E$ 表离 $H$ 至少 $cL$ 的内外真角表或其任意粗化。以下为研究推导，待复核。

## 全部剂量的同一个量

在 $H$ 上给 $Y_i=\sqrt\lambda\,s_i+W_i$，$W_i$ 为独立二维标准高斯，$0<\lambda\le1$。令
$$
       d_\lambda=N\sum_{\substack{r=2^j\le L\\j\ge0}}
                \frac1{r^3}\frac{(\lambda X_r)^2}{1+\lambda X_r}.
                                                                    \tag{1}
$$
记 $\Sigma$ 为原格真表 $s_H$ 的协方差，$P_i=\mathbb E[s_i\mid Y]$，$M_i=\mathbb E[s_i\mid E,Y]$。有
$$
 \boxed{\begin{aligned}
         D(\mathcal L(Y)\Vert\gamma)&\asymp d_\lambda,\\
         \lambda\,\mathbb E|P_i|^2&\asymp d_\lambda/N
                                      &&(i\in H),\\
         \operatorname{Tr}\!\left[
         \left(\Sigma^{-1/2}\mathbb E[PP^{\mathsf T}]\Sigma^{-1/2}\right)^2
                                                   \right]&\asymp d_\lambda .
 \end{aligned}}                                                     \tag{2}
$$
$\gamma$ 表标准高斯。若 $\lambda X_L\ge c_0>0$，三项分别改成给定 $E$ 后的平均相对熵、$M_i$、$M$，仍有相同结论。取任意确定位置 $D\subset H$，有
$$
 \boxed{\quad
       \mathbb E D_{\rm KL}\left(
            \mathcal L(Y_D\mid E,Y_{H\setminus D})\Vert\gamma_D
                                \right)
                  \asymp \frac{|D|}{N}\,d_\lambda .
      \quad}                                                       \tag{3}
$$
不给 $E$ 时 (3) 对全部 $0<\lambda\le1$ 成立。给 $E$ 时取 $\lambda X_L\ge c_0$。常数不依赖剂量和格距，允许依赖几何及 $c_0$。这里是**相对纯噪声**的代价，实际内端信息损失只有同一上界，不自动有下界。

## 原格协方差的每个特征值

将 $\Sigma$ 的特征值降序排列，有
$$
                 \lambda_j(\Sigma)\asymp X_{\lceil(N/j)^{1/3}\rceil}
                                  \qquad(1\le j\le2N).              \tag{4}
$$
只须处理单色矩阵 $G(x-y)/2$。按[格点真频谱 (4)](../smoothing/signed.md#真二阶估计)，
$$
       \widehat G(p)\asymp X_{r(p)},\qquad
       X_R/X_r\lesssim(R/r)^\nu,\qquad \nu<2 ,
$$
其中 $r(p)=\max(1,\lfloor |p|_\infty^{-1}\rfloor)$。对任意 $r\ge1$，把频谱拆为 $|p|_\infty\le1/r$ 与其余。在 $H$ 的压缩上，前项的迹由二进分壳至多 $C N X_r/r^3$，因为 $\nu<3$。后项的算子范数至多 $C X_r$。取 $r\asymp(N/j)^{1/3}$ 得所需上界。

反向在 $H$ 内的固定比例立方体中取边长 $r$ 的互不交格胞，左下角在同一 $r\mathbb Z^3$ 平移上。若 $r\le c_1L$，有至少 $c_2 N/r^3$ 个。对格胞归一指标的任意线性和 $f$，有
$$
       \int_{|p|_\infty\le\pi/r}|\widehat f(p)|^2
                             \frac{dp}{(2\pi)^3}\ge c\|f\|_2^2 .
$$
确实在该区间内单胞归一指标的 Fourier 变换模平方至少 $cr^3$，由逐轴几何和得到。其余因子是平移位置给出的三角和，在这整个周期上正交。该区间内 $\widehat G(p)\gtrsim X_r$，由极小极大原理即得至少 $c_2N/r^3$ 个特征值不小于 $c X_r$。对小于固定比例的 $j/N$ 取足够小常数乘 $(N/j)^{1/3}$ 再取整即可，其余 $j$ 只须 $\widehat G\gtrsim1$。这证明 (4)。

## 谱求和和逐点下界

由 (4) 作二进求和，
$$
   \operatorname{Tr}\frac{(\lambda\Sigma)^2}{1+\lambda\Sigma}
      \asymp d_\lambda
      \asymp\operatorname{Tr}\left(\frac{\lambda\Sigma}{1+\lambda\Sigma}\right)^2
      \asymp\operatorname{Tr}\log(1+(\lambda\Sigma)^2).
                                                                    \tag{5}
$$
说明大特征值的一端。若 $r_0$ 是第一个满足 $\lambda X_{r_0}\ge1$ 的二进半径，则 $\lambda X_{r_0}\le C$，即使 $r_0=1$ 也如此。$r\ge r_0$ 部分的贡献均与 $N/r_0^3$ 可比，用 $X_r/X_{r_0}\lesssim(r/r_0)^\nu$。其余逐项可比。求和尾部若仅有固定个数的特征值，最上面的有界多个二进半径可合为一项。(1) 未要求 $r_0$ 必定存在。

用[报告熵与线性预测谱 (2)、(3)](spectrum.md)得 (2) 的第一、三项，且有 $\lambda\sum_i\mathbb E|P_i|^2\asymp d_\lambda$。若给 $E$，[扭转分片](layer.md#次线性熵)与柱曲率界给 $I(E:s_H)\le C$。故所给资料在两种谱估计的上界中只增加常数，第一项用条件相对熵等于原相对熵加互信息，总和上界用相对熵在精度加倍时的弦。下界都由预测资料增加而保持。$\lambda X_L\ge c_0$ 时 $d_\lambda\gtrsim1$，可吸收常数。按[整组平移](thin.md#逐点而非体积均值)，同时扩大两端及报告区，仍保留正比例间隙，即得各项的逐点上界。

对逐点下界固定 $i\in H$。对每个 $r\le c_3L$ 的二进半径，可在 $H$ 内取以 $i$ 为顶点、边长 $r$ 的整八分体 $D_r$，由几何取 $c_3$ 足够小。取第一分量，令
$$
                 Z_r=\frac{\sum_{x\in D_r} Y_x^1}
                                  {\sqrt{r^3(1+\lambda X_r)}} .
$$
八分体的行和至少 $c X_r$，用二点非负、立方反射及取整半径可比。因此
$$
       \mathbb E[s_i^1 Z_r]\ge
             c\,\frac{\sqrt\lambda X_r}{\sqrt{r^3(1+\lambda X_r)}} .
$$
若 $r\le R$，
$$
    |\mathbb E Z_r Z_R|\le
         C(r/R)^{3/2}\sqrt{\frac{1+\lambda X_R}{1+\lambda X_r}}
                         \le C'(r/R)^{(3-\nu)/2}.
$$
第一步只需将小盒各点到大盒的二点行和控制在 $C X_R$，噪声交项至多重叠点数。故 $\{Z_r\}$ 的 Gram 矩阵算子范数一致有界。按 Bessel 界
$$
       \mathbb E|P_i|^2\ge c\sum_r|\mathbb E s_i^1 Z_r|^2
                                         \gtrsim d_\lambda/(N\lambda).
$$
只取 $r\le c_3L$ 不损失固定倍数，因余下的二进层数有界且 $X_L/X_{\lfloor c_3L\rfloor}$ 有界。此证还说明逐点的下界完全由线性预测给出。

## 删片

固定 $E,Y_{H\setminus D}$，在 $D$ 上从零增加至精度 $\lambda$，中间精度为 $u\lambda$。以 $\widehat s_{i,u}$ 表使用这些资料的条件均值。则 (3) 左侧恰为
$$
                    \frac\lambda2\int_0^1\sum_{i\in D}
                                  \mathbb E|\widehat s_{i,u}|^2 du .
$$
逐点上界用精度 $\lambda$ 的全表及 (2)。下界只取 $1/2\le u\le1$，可逐点降级成整张 $\lambda/2$ 表，再用 $d_{\lambda/2}\gtrsim d_\lambda$ 即得。特别只要 $|D|d_\lambda=o(N)$，删除该组读数后保留其余报告和全部远端的联合总变差趋零，按相应互信息定义的代价也趋零。

## 全格距极限下的尺度

若另有非零全格距极限，$X_r$ 正则变化指数 $p=3-2\Delta$ 满足 $3/2<p<2$，见[严格端点](../endpoint/strict.md)。故在 $r\le R$ 时 $X_r/X_R\lesssim (r/R)^{p'}$ 对某个 $p'>3/2$ 成立。因此 (1) 给
$$
     d_\lambda\asymp
       \begin{cases}
           (\lambda X_L)^2,& \lambda X_L\le1,\\
           (L/r_\lambda)^3,& \lambda X_L\ge1,
       \end{cases}
       \quad r_\lambda=\min\{r\le L:\lambda X_r\ge1\}
                 \quad\text{在第二种情形}.
$$
取 $\lambda=t/X_L$，每个固定 $t>1$ 有 $r_\lambda/L\to t^{-1/p}$。因而 $d_\lambda$ 在先送格距后与 $t^{3/p}$ 可比，常数不依赖 $t$。给定有隙两端后的预测平方与删片代价都服从这个尺度，尚未控制两端与报告条件化以后的残余互信息。
