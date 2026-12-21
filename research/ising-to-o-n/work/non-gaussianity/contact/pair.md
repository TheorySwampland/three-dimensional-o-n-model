# 每个可见磁质量强制的连续角流谱

**研究稿，待复核。** 沿一列取[角流质量测度 (2)–(3)](profile.md#归一的角流测度)，假设
$$
                         Y_R=R b(R)\to Y<\infty,\qquad
                         \nu_R\Rightarrow\nu .
$$
以下两种情形均适用。

* 磁二点按实际轴值定标，有[有限质量极限](residue.md)，$S$ 为出现的全部质量。允许任意磁接触项，无需 W。
* 或者有[逐质量角流投影](../angular/weight.md)的全部输入，包括那里的尺度比较及磁高斯性，$S$ 为磁质量原子的集合。

则 $Y>0$，在整个有限质量轴上有测度不等式
$$
 \boxed{\qquad
      Y\,d\rho(M)=Y(1+M^2)d\nu(M)\ \ge\
                 \sum_{m\in S}
                    \frac1{8\pi}
                       \left(1-\frac{4m^2}{M^2}\right)_+\,dM .
 \qquad}                                                           \tag{1}
$$
右边在 $M=0$ 没有原子。任意一枚 $m$ 都要求**每个**高于 $2m$ 的开质量区间获得绝对连续的谱权，与该磁原子的大小无关。若沿此列只有单一无质量磁核，仍有 $Y\,d\rho\ge dM/(8\pi)$。这里的测度结论比逐时距检验保留了更多信息。

## 从任意时刻线性组合读取

取法向为第零轴，切向动量 $\mathbf k\ne0,\ k=|\mathbf k|$。由[角流极限核 (3)](profile.md#归一的角流测度)沿切向 Fourier 变换，正时间 $t$ 的法向量为
$$
             Y\int \frac{k^2}{2\Lambda}e^{-t\Lambda}\,d\rho(M),
                      \qquad \Lambda=\sqrt{k^2+M^2}.               \tag{2}
$$
此处按 $R^4$ 乘格点单键协方差，已乘回 $Y$。取任意多个正深度 $t_j$ 的法向流及实系数 $\alpha_j$，在时间零反射面算平方，所得允许对 (2) 中的 $e^{-t\Lambda}$ 代入
$$
                     W(\Lambda)=\left|\sum_j\alpha_j
                                                e^{-t_j\Lambda}\right|^2.
$$
磁二色张量投影给下界，任意有限 $S_0\subset S$ 都有
$$
 Y\int \frac{k^2}{2\Lambda}W(\Lambda)\,d\rho(M)
 \ \ge\  \sum_{m\in S_0}\int\frac{d^2\mathbf p}{(2\pi)^2}
         \frac{(E_p-E_q)^2}{4E_pE_q}W(E_p+E_q),                    \tag{3}
$$
其中 $\mathbf q=\mathbf k-\mathbf p,\ E_p^2=m^2+|\mathbf p|^2,\ E_q^2=m^2+|\mathbf q|^2$。

具体先给各时层取同一个切向实窗，按[光滑体积窗到单层](residue.md#格点反射范数的下极限)取限。不同 $t_j$ 的投影均在时间零反射空间，投影核因时间平移恰多乘 $e^{-t_j(E_p+E_q)}$，故可在求平方前相加。第二种情形直接用[同侧壳核 (1)](../angular/shell.md#同侧)及[电荷识别 (3)](../angular/charge.md#每个原子都要承担一份完整电荷)。所得不等式在两边切向动量积分并乘窗 Fourier 模方时成立。两端均为动量模长的连续函数于 $k>0$，见下式，取实窗逼近 $\pm\mathbf k$ 即得 (3)。这里 $Y>0$ 也由[实相位下界](phase.md#结论)成立。

## 两腿的相对能量

取 $\mathbf k=(k,0)$，令
$$
         \Lambda=E_p+E_q,\quad d=E_p-E_q,\quad
         M=\sqrt{\Lambda^2-k^2}.
$$
于是
$$
        p_1=\frac{k^2+\Lambda d}{2k},\qquad
        p_2^2=\frac{M^2}{4k^2}\left(d_*^2-d^2\right),\qquad
        d_*^2=k^2(1-4m^2/M^2).
$$
积分范围为 $M>2m,\ |d|<d_*$，退化边界为零测。两支 $p_2$ 计入后，面积元为 $E_p E_q\,d\Lambda\,dd/(k|p_2|)$，由 $(E_p,E_q)$ 的 Jacobian 直接得到。因
$\int_{-d_*}^{d_*}d^2(d_*^2-d^2)^{-1/2}\,dd=\pi d_*^2/2$，且 $d\Lambda=(M/\Lambda)dM$，(3) 右边每一项就是
$$
             \int_{2m}^\infty
                    \frac{k^2}{2\Lambda}W(\Lambda)\,
                       \frac1{8\pi}(1-4m^2/M^2)\,dM .
$$

取 $t_j=t_0+j,\ j=0,1,\ldots,\ t_0>0$。将公因子
$e^{-2t_0\Lambda}k^2/(2\Lambda)$ 乘到两测度上后得到有限测度。对 $e^{-\Lambda}$ 的每个实多项式的平方，左测度积分不小于右测度。由紧区间上的一致逼近，可测任意连续非负函数。故在有限质量轴上扣掉严格正的公因子即得 (1) 的有限和版，再增大 $S_0$。

## 单步检验

记
$$
       B_m(u)=\frac1{2\pi}\int_0^1
                     \big(\sqrt{m^2+x(1-x)u^2}-m\big)\,dx .
$$
将 (1) 两边对 $u^2/(u^2+M^2)$ 积分，右边逐项就是 $B_m(u)$，也可从 (2) 对正时间积分并乘二用[横向频率](../angular/weight.md#横向频率)。还可直接比较**差值**，有
$$
 \begin{aligned}
  \liminf_R R\big(b(R)-b(2R)\big)
                &\ge \sum_{m\in S}\big(B_m(1)-B_m(1/2)\big),\\
  \liminf_R R\big(b(2R)-b(R)/4\big)
                &\ge \sum_{m\in S}\big(B_m(1/2)-B_m(1)/4\big).
 \end{aligned}                                                      \tag{4}
$$
两种差的积分权均非负，位置接触二次项的贡献分别为 $3Yc/4$ 和零。若 $0\in S$，两式右边分别至少 $1/32,1/64$。因此当 $Y_R$ 有界时，两种单步退化均不能与有限非空磁谱并存。不再要求 $Y_R,\nu_R$ 的极限事先存在，取实现下极限的再取列即可。

若仅有单个无质量且 $Y_R\to1/16$，则 $c=0$、(1) 恒等，因右端对 $(1+M^2)^{-1}$ 的积分已是 $1/16$。于是 $R b(R/u)\to u/16$，且 (2) 型[轴值下界](residue.md#结论)在全部正时距取等。此处的等号只涉及当前角流协方差，不识别角流的全阶联合律。
