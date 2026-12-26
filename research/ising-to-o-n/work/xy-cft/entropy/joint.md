# 不用柱曲率的随机原角后验双抽样

三维最近邻零场自由 XY，$\beta_\chi$。只假设[非零全格距极限](../normalization.md)，使用[严格端点](../endpoint/strict.md)。令 $a=L^{-1}$，$c_a=L^3 b(a)^2$，$D$ 是有界长方体或立方壳的全格点表。用 $E$ 表 $D$ 外的**全部真自旋**，允许紧贴到下一格。比较

* $Y_t$ 在 $D$ 逐点读 $\sqrt{t/c_a}\,s_i+N_i$。
* $Z_t$ 在 $D$ 各点独立以 $1-\exp(-t/(2c_a))$ 的概率保留**完整真角及其位置**。

记 $\mathcal Q_B$ 为按真实报告 $B$ 取两份条件独立的 $E$，再将报告平均掉所得的联合律。存在 $\eta,\delta>0$ 使

$$
       \boxed{\qquad
           \sup_{0\le t\le L^\eta}
                 \|\mathcal Q_{Z_t}-\mathcal Q_{Y_t}\|_{\rm TV}
                          \le C L^{-\delta}.
                 \qquad}                                            \tag{1}
$$

因而[有号屏蔽 (S)](../pressure/kernel.md)可以等价地用随机原角 $Z_t$ 检验。两真端都在 $E$ 内时，条件边缘相乘再对报告积分，正是从 $\mathcal Q$ 的两份样本各读取一端。也可在一份完整外部表上用任意同一个模至多一的 Hilbert 空间值函数 $F$，两个报告下预测平方均值之差至多 $2 C L^{-\delta}$，直接对双抽样取内积即可。对不离开 $D$ 的报告区内部真角不作 (1) 断言，因为读到一个真角就使该坐标在两个条件样本中严格相等。

这里沿用[稀疏原角分块](location.md)的 Poisson 和分组，$\lambda=t/(2c_a)$。与[原格交错符号](../risk/power.md)不同，所有位置都可以出现，报告没有角度量化和额外角噪声。以下先去掉控制高谐波时用的曲率，再处理任意外部记录的条件归一化。

## 以有限荷和局部余项替代强一臂

全格距给 $p_0=2\Delta\in(1,3/2)$ 及某个弱一臂 $W_s\le C s^{-b_0}$，$b_0>0$，见[排序估计 (7)](order.md)。选固定整数 $M$ 使 $M b_0>3/2$。单点条件密度 $p_i(\theta)$ 为所有邻点给定后的 von Mises 密度。沿用 $u_i=p_i-1$、$v_i=u_i-2m_i\cdot e$。把 $u_i$ 分成 $1\le |j|<M$ 的有限 Fourier 和及余项 $w_i$。由[高谐波的盒外预测](harmonic.md#偶点的真角密度)，给定半径 $s$ 盒外，$w_i(\theta)$ 的预测上界为 $C s^{-M b_0}$，对所有 $\theta$ 一致。用[局部和 (1)](harmonic.md)，$l$ 块上的 $w_i$ 均值在每个固定角度有 $\psi_2$ 范数 $O(l^{-3/2})$。两独立样本的局部乘积，只要至少一个因子是余项，给定两份盒外后其预测也有同样的幂，故结论不变。角上确界至多再付 $C\sqrt{\log(2l)}$，因为 $M$ 固定且有一致的一阶角导数界。

每个固定非零 $j$ 的系数是 $z_i^j$ 对其余全部真角的预测，其中 $z_i=e^{\mathrm i\theta_i}$，Fourier 号可以同时反转。按奇偶类分别处理每一类位置，给定另一类的全部真角即可同时实现这些预测。因此

* 对一份样本各点的固定系数之和应用条件 Jensen 后，可用[随机排序 (2)](order.md)的 $h=|j|$。
* 对两份独立样本的逐点系数乘积，取 $h=|j|+|j'|$，在两份样本上都给出互补类即可。

固定 $1<p<p_0$ 和 $0<\vartheta<1/2$ 使 $3\vartheta>p$，再取 $1/2<b<p/2$。则单个块 $g$ 的平均满足对所有 $n\ge1$
$$
 \begin{aligned}
    \||\bar m_g|\|_n+\|\|\bar u_g\|_\infty\|_n
           &\le C\sqrt n\,l^{-b}+C n\,l^{-2b},\\
    \|\|\bar v_g\|_\infty\|_n+
        \|\|\overline{u u'}_g\|_\infty\|_n
           &\le C n\,l^{-2b}.                                      \tag{2}
 \end{aligned}
$$
式中外层为样本的矩范数，内层是角上确界。对数损失由 $2b<p$ 吸收。对 $n>l^p$ 还可用每点的一致上界。故[位置估计 (3)](location.md)中涉及块内上确界的部分仍按伸缩指数成立，只须把 $n$ 取为 $L$ 的充分小正幂。

对全表角重叠 $O$，二次及更高谐波部分为
$$
          O_{\ge2}=c_a^{-1}\sum_{i\in D}\int v_i v'_i\,d\omega .
$$
其中 $2\le|j|<M$ 的各项有 $h=2|j|\ge4$，用[排序高阶 (6)](order.md)。$|j|\ge M$ 的整个余项按 $w_iw'_i$ 积分，仍可按 $O(L^{3/2}/c_a)$ 的 $\psi_2$ 界处理。于是
$$
                \|O_{\ge2}\|_n\le C n L^{-\epsilon},\qquad n\ge1.  \tag{3}
$$
不必有一致的全阶高斯尾。一次谐波对每一奇偶类用真自旋的[阶乘增益](../arm/moment.md)，与[位置估计](location.md#原角的重叠)相同。故存在 $\rho<\infty$ 使在 $1\le s\le c L^\epsilon$ 有
$$
          \mathbb E_0 e^{s|O|}+\mathbb E_0 e^{s|O_0|}
                        \le C e^{C s^\rho},                         \tag{4}
$$
$P_0$ 表两个独立先验，$O_0=c_a^{-1}\sum_g n_g\int \bar u_g\bar u'_g\,d\omega$。对 $O_0$ 用的是正交投影后的独立重叠偶矩不增。具体地，在点表张量 $L^2(d\omega)$ 中，第 $2k$ 阶重叠矩等于单份样本的 $2k$ 阶矩张量范数平方，逐槽取块平均是压缩。再合用 (2)、(3) 及位置估计中一次谐波的差，得到
$$
        |O-O_0|\le L^{-c},\qquad
        \max_g\|\overline{pp'}_g-\bar p_g\bar p'_g\|_\infty
                                            \le L^{-4/5}              \tag{5}
$$
除去 $P_0$ 概率至多 $Ce^{-L^c}$ 的样本对。至此未给出任何实际外角。

## 位置平均后处理后验分母

先考虑一般完整先验 $\mu$ 及两组报告。较细的报告对无信号参考 $\gamma$ 的条件似然为 $L_x(z)$，样本为 $x$。粗报告 $z_0$ 是其确定函数，按参考条件律补回其它坐标后，似然为 $L^0_x(z_0)=\mathbb E_\gamma[L_x(z)\mid z_0]$。记
$$
 \begin{aligned}
       p(z)&=\int L_x(z)d\mu(x),\qquad p_0(z_0)=\int L_x^0(z_0)d\mu(x),\\
       \mathcal A_{x,x'}&=\mathbb E_\gamma[L_x L_{x'}\mid z_0],
       \qquad \mathcal B_{x,x'}=L^0_x L^0_{x'} .
 \end{aligned}
$$
本节的 $p_0$ 是报告密度。假设对某个 $\varepsilon\le1$ 及非负 $b(z_0)$ 有
$$
        \int|\mathcal A-\mathcal B|\,d\mu^2
            \le\varepsilon p_0(z_0)^2+b(z_0),\qquad
                       \int b\,d\gamma_0\le\varepsilon^2.            \tag{6}
$$
则两种报告下对**完整先验**作后验双抽样，所得律的总变差至多 $C\sqrt\varepsilon$。

事实上，先略去 $p_0<\varepsilon$ 的粗报告，在两种真实报告下都只付 $\varepsilon$ 的质量。余下集合上，双抽样的积分分别使用 $L_xL_{x'}/p$ 及 $L_x^0L_{x'}^0/p_0$，在 $p=0$ 处取零。把第一项的分母换成 $p_0$ 后，积掉参考的补充坐标再用 (6)，一范数误差至多 $2\varepsilon$。换分母的费用至多
$$
      \int_{p_0\ge\varepsilon}
              \left(|p-p_0|+(p-p_0)^2/p_0\right)d\gamma .
$$
因为 $\mathbb E_\gamma[(p-p_0)^2\mid z_0]=\int(\mathcal A-\mathcal B)d\mu^2$，右端第二项至多 $2\varepsilon$，第一项以 $p_0$ 作 Cauchy 权后至多 $\sqrt{2\varepsilon}$。这就证明了该断言。

## 应用到原角与高斯

取 $\mu$ 为原来的全格先验。在 $D$ 各点先作[独立条件刷新](location.md)，得到完整位置的 Poisson 角实验，再以块位置为粗报告。此时 $\mathcal A,\mathcal B$ 正是该文 (4) 的两个乘积。在 $|\log(\mathcal A/\mathcal B)|\le L^{-\xi}$ 上，两者之差模至多 $2L^{-\xi}\mathcal B$。其余部分的 $\mathcal A+\mathcal B$ 取作 (6) 中 $b$ 的被积式。

$\mathcal A$ 一侧用该文 (5) 的 Poisson 对数矩估计，上下两尾一起用，因均值模至多 $\lambda c_a |O-O_0|+C\lambda\sum n_g\int D_g^2$。$\mathcal B$ 一侧交换两份强度测度 $A_g,B_g$，同一计算成立，正规化质量改为 $e^{\lambda c_a O_0}$。用 (4)、(5) 并把 $\eta$ 取到充分小，$\int b\,d\gamma_0$ 小于任意固定负幂。故 (6) 适用于相应的负幂 $\varepsilon$。

在全格点高斯实验及其块压缩之间，同样用 (6)。此时两乘积的比为 $\exp(t O_h)$，$O_h$ 为[格块正交补的重叠](block.md#仅对坏的样本对使用整份指数)。在 $|O_h|\le L^{-c/2}$ 上比值距一为幂次小量，余下两乘积分别积分给完整与投影重叠的指数，两种都有相同矩界。亦可直接用[高斯后验压缩](../risk/power.md)。

现在只剩两种块实验。由[块内角和与正态近似](angle.md#从原角到块内角和)，给定配置的通道可各自提升到相同空间，使联合律的总变差按幂消失。该证明此处一律在真实先验 $\mu$ 中计算平均，原来用自由参考的局部矩处只用 (2) 的固定阶版本。将报告和全体自旋一起比较时，更新的细核是单点条件刷新，使用真配置作为产生报告的输入。保留次数、在给定和后补资料的等价提升都不改变后验双抽样。若两联合律相差 $\epsilon'$，报告边缘至多差 $\epsilon'$，相对于第一边缘积分的两套后验平均总变差至多 $2\epsilon'$，故双抽样律相差至多 $5\epsilon'$。

对于 $0\le t<L^{-1/10}$，也可直接比较无信息的报告。刷新与高斯报告各自的 $p-1$ 二阶积分为 $O(t)$，但单凭边缘接近不够。这里可在 (6) 中直接取粗报告平凡。刷新一侧 $\mathcal A=e^{\lambda c_a O}$，高斯一侧 $\mathcal A$ 为普通重叠的指数，$\mathcal B=1$，由固定指数矩和一阶矩，误差均为 $O(t)$。

最后把两份全格先验样本只留 $E$。在无重复、无相邻的 Poisson 次数表上，原角实验的外部和读数的联合律与刷新实验精确相同。坏表概率至多 $CL^3(t/c_a)^2$，由 $2\Delta<3/2$ 是严格负幂。把次数表作为读数，条件平均的双抽样只需付其原概率。故对原角实验本身得到 (1)。包括紧邻层的 $E$ 都保留，未要求两端到读数的空隙。这里的结论是先平均随机选点后的双抽样，不保证给定任一掩膜后的后验接近。
