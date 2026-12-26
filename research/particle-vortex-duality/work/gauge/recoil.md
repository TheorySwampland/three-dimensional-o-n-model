# 换扇区而保留观测时的全部能动量代价

**条件定理，研究推导待复核。** 采用原 GG 齐次质量的可微点或任一指定的单侧真空，使用[单侧中性等式](../wallfield/neutral.md#结论)、[全轴楔对偶及强交换](../lattice/wedgeall.md#结论)和[局部换荷](../lattice/shifter.md#结论)，因而保留直管比较的待复核输入。记 $\mathcal H_b$ 为总磁荷 $b$ 的扇区，$\Omega$ 为真空，$U(y)=e^{i(Hy^0+P\cdot\mathbf y)}$，$\mathscr S_b$ 为[该扇区的联合闭谱](../mass/addition.md#结论)，$m_b$ 为其能量下端。记 $\mu_\psi$ 为单位向量的能动量概率。

## 一组只读磁通的观测

取 $W_n=\{x_1>|x^0|-n\}$，$n=1,2,\ldots$。令 $\mathfrak J(W_n)$ 是楔内实时间线性磁通酉群生成的 von Neumann 代数，允许各分量和所有实紧支 Gevrey 测试，作用于全直和。不需要先给热场。这里“保留观测”指对每个固定 $n$ 和每个固定 $A\in\mathfrak J(W_n)$ 期望收敛。这比只读一张等时面强。以下存在性可读作网极限，即同时给任意有限列观测和任意精度。

固定 $b,c\in\mathbb Z$，$\psi\in\mathcal H_b$ 是任一单位向量。考虑单位向量 $\xi_i\in\mathcal H_c$ 满足
$$
          (\xi_i,A\xi_i)\longrightarrow(\psi,A\psi)
                         \qquad\big(A\in\textstyle\bigcup_n\mathfrak J(W_n)\big).
$$
则其能动量概率的所有可能的弱概率极限恰为
$$
 \boxed{\qquad
               \mu_\psi*\nu,\qquad
            \nu\ \text{为支在 }\mathscr S_{c-b}\text{ 的任意概率}.
       \qquad}                                                     \tag{1}
$$
尤其
$$
    \inf_{(\xi_i)}\liminf_i(\xi_i,H\xi_i)
                   =(\psi,H\psi)+m_{c-b}.                          \tag{2}
$$
若 $\psi$ 的谱在 $H\le E$，则右侧的模拟可用 $H\le E+m_{c-b}+\delta$，$\delta>0$ 任意。若 $E$ 是 $\psi$ 实际的能量支撑上端，任何严格小于 $E+m_{c-b}$ 的截断都不行。不要求质量壳孤立，也不要求有界能量的态在任何整体 Hilbert 空间中紧。

## 楔内的中性读数

由[单侧中性等式](../wallfield/neutral.md#结论)，真空限制下只用磁通已有整个 $\mathcal H_0$。于是在[识别中性真空](../lattice/wedge.md#识别中性真空)和[楔的模群证明](../lattice/wedge.md#楔上的模群)中只保留向量场的词即可。具体地，严格分时的纯磁通欧氏词稠密，其实时间词的闭包相同，用[分时延拓](../lattice/wedgeall.md#真空楔对偶)；有序的互为类空的磁通词由同样的开集延拓给稠密集。虚快度 $i\pi$ 的向量矩阵、反射和图核心论证均未用标量槽。因此 $\mathfrak J_v(W)'=\mathfrak J_v(W')$，下标 $v$ 取真空限制。令 $\mathfrak A$ 为原热磁线性场代数，真空中由局域性有
$$
         \mathfrak J_v(W)\subset\mathfrak A_v(W)
                                      \subset\mathfrak J_v(W')' .
$$
两端相同，在[忠实提升](../lattice/wedgeall.md#忠实性及不用交织酉元的提升)下 $\mathfrak J(W)=\mathfrak A(W)$。

以 $\mathfrak F$ 表由所有有界双锥内[局域场代数](../lattice/chargefield.md#中性部分)生成的拟局部 $C^*$ 代数。只用它的有确定整数荷的元素及有限和。任何有界双锥内的中性场元属于任一包含它的楔的 $\mathfrak J(W)$。在定荷向量上，一切非零荷的矩阵元期望自动为零。故保留观测给出
$$
                 (X\xi_i,Y\xi_i)\longrightarrow(X\psi,Y\psi)
$$
对所有上述 $X,Y$ 成立。每个 $\mathcal H_j$ 上中性网不可约，每对扇区之间都有局部换荷酉，见[表示的证明](../lattice/invariant.md#表示及平移)。因此 $X\psi$ 的线性包在全直和稠密。亦可把 $X$ 限为平移在范数下连续的局域元，因为用紧支光滑近似单位在平移群上卷积，只略扩大区域，并强收敛。各荷分别如此。

## 任一极限的分解

设 $\mu_{\xi_i}\Rightarrow\lambda$ 为概率。只在上段的平移连续代数上，抽子网同时取下列复数极限，
$$
                  (X\psi,C(y)Y\psi)
                     =\lim_i (X\xi_i,U(y)Y\xi_i).
$$
乘积紧性即可，Gram 极限和 Cauchy 给整个空间上的收缩 $C(y)$。有
$$
             C(y)B=\alpha_y(B)C(y),\qquad
                    \alpha_y(B)=U(y)BU(-y).
$$
事实上把 $BY$ 与 $\alpha_y(B)^*X$ 分别代入两边即可。不同荷的 $X,Y$ 给零，故 $C(y)U(-y)$ 保荷且与各局域场交换。由逐扇区不可约性它在每个扇区为标量，再与局域换荷酉交换知为同一标量。这里换荷酉允许先作平移卷积再强逼近。得到
$$
             C(y)=\chi(y)U(y),\qquad
             \widehat\lambda(y)=\chi(y)\widehat\mu_\psi(y).         \tag{3}
$$

要防止子网只在不连续的平移特征上留值。对固定平移连续的 $X$，
$$
   \|(U(y)-1)X\xi_i\|\le
       \|\alpha_y(X)-X\|+\|X\|\,\|(U(y)-1)\xi_i\| .
$$
由能动量概率的弱收敛，右端在 $y\to0$ 时最终一致趋零。故 $X\xi_i$ 的谱测度也最终紧。可直接对小立方中的 $y$ 积分模平方，立方外倒数尺度以上的谱点相位差的平均平方有正下界。于是 $(X\psi,C(y)X\psi)$ 是某个通常有限正测度的 Fourier 变换。若 $X$ 荷为 $-b$，该测度支在 $\mathscr S_{c-b}$。取这些 $X\psi$ 逼近 $\Omega$，函数在全部 $y$ 上一致收敛至 $\chi(y)$。极限在零连续且值为一，故 $\chi=\widehat\nu$，$\nu$ 为支在同一闭集上的概率。由 (3) 得必要性。

## 把差荷移远

先取一枚有界局域场元 $Y$，荷为 $c-b$，$\|Y\Omega\|=1$。沿负 $x_1$ 轴平移到 $Y_R$。有
$$
        \|Y_R\psi\|\longrightarrow1,\qquad
        \mu_{Y_R\psi/\|Y_R\psi\|}\Longrightarrow\mu_\psi*\mu_{Y\Omega}.
                                                                    \tag{4}
$$
而且归一向量保留全部规定观测。为此，任何一枚局域中性元 $Z$ 的空间平移在 $\mathcal H_b$ 上弱趋于 $(\Omega,Z\Omega)I$。弱聚点为常量由局域性与不可约性，其值在 $\mathcal H_0$ 用平移不变性，再以固定局部换荷酉搬到 $\mathcal H_b$。对 $Z=Y^*Y$ 即得范数结论。任意固定 $A\in\mathfrak J(W_n)$ 在 $R$ 充分大时与 $Y_R$ 交换，因此同一弱极限也给该观测的收敛。对 $Z=Y^*\alpha_y(Y)$ 得到 (4) 的特征函数，因为
$$
       (Y_R\psi,U(y)Y_R\psi)
              =(\psi,(Y_R^*\alpha_y(Y_R))U(y)\psi) .
$$
注意这里不用对 $y$ 在无界集上一致。

任意 $\nu$ 可由 $\mathscr S_{c-b}$ 中有限点原子概率逼近。在各点互离小邻域取非零谱投影下的单位向量，按权重的平方根叠合，就得到逼近该概率的向量。再用局域场元作用真空的稠密性和归一，让 $\mu_{Y\Omega}$ 作同样逼近。逐一用 (4)，按有限读数和概率的弱邻域取网，得充分性。

## 能量下界与逼近

若有有限的能量下极限，取实现它的子网，由 $|P|\le H$ 及能量紧性再取弱概率极限。(1) 与能量的下半连续性给 (2) 的下界。上界在 (1) 中选 $m_{c-b}$ 处的谱点，动量为零由[谱的下边界](../mass/addition.md#结论)或正锥及旋转选择。若只求能量则取任一底部谱点即可。$\psi$ 有上截止时，截去模拟向量中高于 $E+m_{c-b}+\delta$ 的部分再归一，改动范数趋零，保留全部极限和有界能量的均值。一般有限平均能量的 $\psi$ 先作固定上截止再逼近。反向截止的严格障碍由卷积的支撑直接得到。

更一般地，若 $c=c_i$ 变化，给每个向量的平移乘一个标量特征 $e^{-ip_i\cdot y}$，只要求移过的谱测度有弱概率极限，则必要性证明逐字成立，$\nu$ 支在
$$
            \bigcap_{i_0}\overline{
                    \bigcup_{i\ge i_0}(\mathscr S_{c_i-b}-p_i)} .
$$
因为协变式不改，且每个固定尾的闭集都支持极限。此处 $p_i$ 是完整能动量位移；不把其时间分量当作共同哈密顿量的平移。
