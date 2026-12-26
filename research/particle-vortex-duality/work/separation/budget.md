# 用对数积分控制全部真空法向谱的高能费用

**原格推导，待复核。** 在[两片间的真流阈值](front.md)及[阈值质量矩阵](aperture.md)中，$Rm_{\rm ax}\to\mu$ 在正紧段内。沿用法向正测度 $\sigma_R$ 的单位。本页将该处的真空法向谱尾输入放宽为
$$
     \boxed{\quad
         \sup_R S_R<\infty,\qquad
         S_R=\int_1^\infty
                      \log(2+\sigma_R([0,U]))\,\frac{dU}{U^2}.
                  \quad}                                           \tag{1}
$$
在此条件下，对每个有限能量模糊聚点仍有[阈值窗 (3)](front.md#结论)的完整结论。若另给[离点质量表示](../current/subtraction.md#收敛和一次减除)，仍有[整个质量矩阵 (1)](aperture.md)。只在试验的时间窗中需要改动。这里也允许对数积分的质量跑到任意高能，不要求一致可积。

以下给一个纯原格充分条件
$$
   \sup_R \frac1R\sum_{l=1}^{\lceil R\rceil}
              \log\big(2+\log(2+R^4N_R(l))\big)<\infty.              \tag{2}
$$
即只要求[向内双对数检验](../bound/axis.md#只用较弱的分离二点条件)所用总量有界，改读法向。将 $R^4$ 换成 $l^4$ 不影响条件，因额外费用为可积的 $\log(2+4\log(R/l))$。本页的检验只识别两流分离谱及质量下端，不保证逐点混合核存在。

## 位置读数转到频率

置 $W_R(U)=\log(2+\sigma_R([0,U]))$，$H_R(t)=\log(2+\int e^{-t E}\,d\sigma_R(E))$，$t>0$。由对数内的量单调，(2) 上盖
$$
                \int_0^1\log(2+H_R(t))\,dt .
$$
有限端点处若有无限能量原子，$R^4N_R(1)$ 仍是上盖。由单调性 $H_R(1)$ 一致有界。对 $j\ge0$ 置 $u_j$ 为 $0<t<1$ 中 $H_R(t)>2^{j/2}$ 的长度，取
$$
         W_R(2^j)\le u_j 2^j +2^{j/2}+H_R(1).
$$
事实上对任一 $t>0$，有 $W_R(U)\le t U+H_R(t)$，可令 $t\downarrow u_j$，若 $u_j=1$ 就取一。故
$$
   S_R\lesssim\sum_{j\ge0}2^{-j} W_R(2^j)
       \lesssim 1+H_R(1)+\sum_{j\ge0}u_j
       \lesssim 1+H_R(1)+\int_0^1\log(2+H_R(t))\,dt .
$$
证明了 (2) 的充分性。若只有给定的 $N_R(\lfloor tR\rfloor)$ 在某个 $0<t\le1$ 处乘 $R^4$ 后有界，按 $W_R(U)\lesssim C_t+tU$ 和格点总质量 $O(R^4)$，同一积分还给
$$
                  S_R\le C_t'+t\log\log R .
$$
所以若在所有固定正距离上都有有界读数，则 $S_R=o(\log\log R)$，未必给 (1)。

## 一组移动时间窗

用 $\operatorname{sinc}(x)=\sin(x)/x$，取
$$
     n_j=\big\lceil 10 W_R(2^{j+1})+10(j+1)^2\big\rceil,\qquad
     \widehat v_R(E)=\prod_{j=0}^\infty
                      \operatorname{sinc}(2^{1-j} E)^{2n_j}.
$$
这是实偶非负积分一的光滑时间窗的 Fourier 变换，支撑半宽至多
$$
                    a_R=\sum_{j\ge0}2^{2-j} n_j\le C(1+S_R).
$$
事实上每一因子对应均匀概率的卷积，半宽可和。对 $2^j\le |E|\le 2^{j+1}$ 只用同一项便有 $|\widehat v_R|\le 4^{-n_j}$。所以逆变换光滑，且所有固定阶导数上确界一致有界。另外对任意 $k\ge0$，
$$
         \lim_{B\to\infty}\sup_R
              \int_{E>B}(1+E)^k|\widehat v_R(E)|^2d\sigma_R(E)=0 .   \tag{3}
$$
逐带代入即可。这里的尾部结论不需 (1)，但在 (1) 下还对低频积分及时间支撑有统一上界。

## 回到阈值

沿任一模糊聚点再取列，$v_R$ 在所有固定阶导数上一致收敛于一份实偶、积分一的非负窗 $v$。按[时间余弦试验](front.md#固定时间宽度的余弦)用移动 $v_R$ 代替固定窗，统一半宽记 $a_*$。取 $U=L/2-5-a_*$。仍有单位积分、时间支撑余量、固定 $L,\delta$ 下的一致一阶绝对范数。代入[真空局部荷 (1)](causality.md#真空交换子)后，真空 Cauchy 的高能尾按 (3) 可去，低能乘子在紧段一致收敛。因此原文的 (4) 成立，使用这份极限 $v$。高能段 $E\ge 2\mu+\delta$ 的总费用也仍是 $O(e^{-U(2\mu+\delta)})$，因 (3) 加紧段给 $\int|\widehat v|^2 d\sigma\le C$。这给[法向阈值窗 (3)](front.md#结论)。

处理 $n$ 次质量多项式时，照[时间与空间平滑](aperture.md#同时保持次数和阈宽)使用 $2n+1$ 份 $v_R$，取 $U=L/2-5-(2n+1)a_*$。由 $\sup_{R,E}(1+|E|)|\widehat v_R(E)|\le C$，全部高次幂仍只用 $C^{n+1}$。在极限前每个固定的能量幂都可由 (3) 支付，空间微分只落在固定小平移窗上。故该页的推导仍成立。
