# 深 Higgs 长波四阶系数

**研究推导，待复核。** 固定 $\kappa>0$ 和充分小的 $d>0$。按[末层展开](expansion.md)的参数选择取共同反项，每个 $\ell$ 先取任意允许的层族和连续聚点，再令 $\ell\to\infty$。记 $e=e^{-\ell}/\sqrt d$，$c_e=e/(2\pi)$，$J$ 按单位磁通定标，$Y=J/c_e$。用 [GG 全旋转](../diagonal/rotation.md#结论)及[长波首项的分类](quartic.md#总次数四时的局部形式)，$\chi$ 为 $J$ 的横向二次系数，$a_4$ 为四阶核总次数四的旋度四次型系数，若总次数更高暂令 $a_4=0$。

## 结论

存在固定有限数 $K$，有
$$
\boxed{\begin{aligned}
\chi/c_e^2&=1+O\big(e^2(1+\ell)^5\big),\\
a_4/c_e^4&=\frac{3e^2}{2\kappa}+O\big(e^3(1+\ell)^K\big).
\end{aligned}} \tag{1}
$$
特别地，对充分弱的电荷，$a_4>0$，[四阶定阶中的 $s$](quartic.md#定阶的两次不等式) 恰为一。每个非梯度实光滑紧支测试均有
$$
\kappa_4\!\left(\frac{J(h(\cdot/L))}{\sqrt{\chi L}}\right)
=\frac{1}{L^3}
\left[
\left(\frac{3e^2}{2\kappa}+O(e^3(1+\ell)^K)\right)\int|\operatorname{curl}h|^4
+O_h(L^{-2})
\right].
\tag{2}
$$
误差常数可依赖 $\kappa,d$，对聚点和充分大的 $\ell$ 一致。因而同时取 $e\to0$ 和 $L\to\infty$ 时，若 $eL\to\infty$，(2) 仍看得见四阶主项。

## 粗格动量

仅用[平面为 $(0,1)$ 的帐篷窗](axis.md#有限个面上的下界) $h_z=h_{z,01}$，记 $X_z=Y(h_z)$。对 $j=2,4$ 令 $\sigma_i=(-1)^{i-1}$，$z_1=0$，定义粗格轴向读数
$$
A_j(u)=\sum_{z_2,\ldots,z_j}
\operatorname{cum}(X_0,X_{z_2},\ldots,X_{z_j})
\exp\left(iu\sum_{i=2}^j\sigma_i (z_i)_0\right).
$$
用 $A_{\rm P}$ 表示把二阶核换成质量一的 Proca 协方差的读数，$A_{\rm T}$ 表示把四阶核换成[径向交换式 (4)](classical.md#连续极限)的极化所得读数。写 $[u^k]$ 为原点 Taylor 系数。则
$$
\begin{aligned}
[u^2](A_2-A_{\rm P})&=O\big(e^2(1+\ell)^5\big),\\
[u^4](A_4-e^2A_{\rm T})&=O\big(e^3(1+\ell)^K\big).
\end{aligned} \tag{3}
$$

事实上，$Y$ 具有一致的[次高斯界](source.md#极限和全阶界)和[隙](family.md#共同结论)，故由[分组聚簇](infrared.md#两组分离时直接用净流的矩)，二阶与四阶系数均以四窗或两窗中心直径指数衰减。$A_{\rm P}$ 同理，也可直接使用有质量 Green 核。对 $A_{\rm T}$，$B_{h_z}$ 是有界紧支窗与质量一 Green 核的梯度卷积，后者绝对可积且有小指数矩。所以 $|B_{h_z}(x)|\le C e^{-c|x-dz|}$，再与质量 $\sqrt{8\kappa}$ 的 Green 核卷积并用三角不等式即得所需的直径衰减。常数与 $\ell$ 无关。

因此只需在直径 $\le C_0\ell$ 处比较，取固定 $C_0$ 足够大，超过此直径的项即使乘四次位置权仍只付 $O(e^{-4\ell})$。所留组在充分大 $\ell$ 时直径小于 $\ell^2/100$，适用[真实聚点粗面展开 (5)](classical.md#对真实聚点的推论)。二阶的项数与位置权共付 $O((1+\ell)^5)$，四阶共付 $O((1+\ell)^{13})$，得到 (3)。

## 倒格像不改首项

记 $F_j$ 为 $Y$ 的连续截断核在动量和零上的每单位体积 Fourier 变换，每槽取实方向 $e_2$。$j=2$ 用协方差乘子，$j=4$ 用[核的定义 (2)](quartic.md#守恒与四动量)。只取 $e_0$ 轴动量，故以下省去方向记号。令
$$
\phi(v)=e^{-iv}\operatorname{sinc}^2(v/2).
$$
有精确公式
$$
A_j(u)=d^{3-3j/2}
\sum_{\substack{n_i\in\mathbb Z\\\sum n_i=0}}
\left(\prod_{i=1}^j\phi(\sigma_i u+2\pi n_i)\right)
F_j\left(\frac{\sigma_1 u+2\pi n_1}{d},\ldots,
         \frac{\sigma_j u+2\pi n_j}{d}\right).
\tag{4}
$$
确实，第二切向坐标的帐篷平移和为一，法向指标的平移和也几乎处处为一。第一坐标的平移叠加为
$$
\sum_z e^{i v z_0}h_z(x)
=d^{-3/2}e_2\sum_{n\in\mathbb Z}\phi(v+2\pi n)e^{i(v+2\pi n)x_0/d}.
$$
这是除去频率 $v$ 后的周期 Fourier 级数，系数由单个帐篷的变换给出。对后 $j-1$ 个槽代入此式，第一槽保持 $h_0$，其 Fourier 积分恰给余下的 $d^{3/2}\phi(\sigma_1 u+2\pi n_1)$。级数绝对可和，用指数聚簇和单位盒 $L^2$ 界即可交换，第一槽的指标可按 $L^2$ 逼近。$A_{\rm P}$、$A_{\rm T}$ 同样适用。

当 $|u|\le1$，各非零 $n$ 付 $C u^2/n^2$。任何非零倒格组至少有两枚非零指标，故对 $A_2$ 不贡献二次项。对 $A_4$，至少三枚非零指标时总和为 $O(u^6)$。恰有两枚时，另两枚动量趋零，连续核因逐槽守恒趋零，见[逐槽消失](quartic.md#定阶的两次不等式)。核全局有界，故除 $u^4$ 后由主收敛知该部分趋零。于是全零倒格组单独确定所需 Taylor 系数。由 $\phi(0)=1$ 及旋度形式得
$$
[u^2]A_2=d^{-2}\chi/c_e^2,\qquad [u^4]A_4=d^{-7}a_4/c_e^4.
$$
第二个等式中，四个旋度乘子 $i(\sigma_i u/d)e_0\times e_2$ 的标量系数相乘给正的 $(u/d)^4$。

质量一的 Proca 乘子在所取方向为 $p^2/(1+p^2)$。对 $\mathcal T$ 则每个矢量因子为 $ip(e_0\times e_2)/(1+p^2)$，极化后有三种配对，每种乘 $4/(8\kappa+(p_i+p_j)^2)$。故
$$
[u^2]A_{\rm P}=d^{-2},\qquad
[u^4]A_{\rm T}=d^{-7}\cdot\frac{12}{8\kappa}.
$$
代入 (3) 得 (1)。对 $Y$ 的连续四阶核，单位盒分片及一致隙还给一致的六阶导数界。用[伸缩展开](quartic.md#定阶的两次不等式)及 (1) 第一行，得 (2)。

## 单位电荷下的比较量

对坐标长度换算 $L$，取源 $L^{-1}h(\cdot/L)$。二阶旋度系数变成 $\Xi/L$，四阶旋度四次型变成 $\mathcal P/L^5$。所以在不改电荷单位时，$\mathcal P/\Xi^5$ 是与长度换算无关的量。若在[共同涨落极限](infrared.md#共同极限)中取 $L=\lambda\Xi$、两侧同放大 $\sqrt\lambda$，则它给 $\lambda^{-3}$ 阶的四点修正。在深 Higgs 侧，
$$
\boxed{\quad
\frac{a_4}{\chi^5}
\sim\frac{3(2\pi)^6}{2\kappa}\,e^{-4}
\quad(e\downarrow0),
\quad} \tag{5}
$$
这里 $e^{-4}$ 表示电荷的负四次幂。固定无序 XY 的 $\mathcal P/\Xi_\beta^5$ 为有限且正的立方不变量。若 $\beta\uparrow\beta_\chi$，由[高阶误差 (2)](infrared.md#共同极限)先在每一温度固定参数、乘 $L^3$ 取极限，有
$$
\|\mathcal P/\Xi_\beta^5\|\lesssim B_\beta (r/\Xi_\beta)^3.
$$
用[伸展尾窗口](infrared.md#用伸展尾缩短窗口)可将右端改为 $r^{1-\varepsilon+o(1)}$，这里 $\varepsilon$ 为严格磁幂增益。任取一个固定非梯度光滑窗即可比较积分形式。若要比较整个系数表，由[局部形式的唯一性](quartic.md#总次数四时的局部形式)，有限个这种窗的读数给四次多项式空间上的范数。若另用[较短窗口的条件](infrared.md#较短的条件窗口)，右端一致有界。

因此固定 $\beta$、$e\to0$，或在这些上界远小于 $1/e^4$ 的相应列，不能把两侧的首个非高斯长波修正也用同一单位电荷和长度换算匹配。这一结论先在各温度与电荷取低频 Taylor 系数。它不交换任意双极限，也不排除其它标量 QED₃ 参数区间。
