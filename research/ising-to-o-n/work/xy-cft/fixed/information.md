# 从两端协方差到有限量子输出的互信息

**研究推导，待复核。** 接[任意物理帽的有限输出 (5)–(6)](../pulse/cap.md#任意两个有限量子输出)和[完整物理荷的正场热迹 (1)](../pairball/heat.md#结论)。本页只处理最后的矩阵估计。所有常数均与两端输出维数、参考矩阵最小正特征值无关。不要求两端分别有一致的绝对熵上界。

## 结论

令 $\rho$ 为任意两份有限矩阵代数上的联合态，$\rho_1,\rho_2$ 为其边缘。取两份参考态 $a_1,a_2$，$Q=a_1\otimes a_2$，假设 $\rho$ 支在 $Q$ 的支撑内。置
$$
       P=Q^{-1/4}\rho Q^{-1/4},\qquad
       \delta=\sup_{\|A\|,\|B\|\le1}
               \left|\operatorname{Tr}
                 \big[(\rho-\rho_1\otimes\rho_2)(A\otimes B)\big]\right|.
$$
逆均在支撑上取。$\sigma_j(P)$ 指将 $P$ 在两槽 Hilbert–Schmidt 正交基上展开成矩阵后的奇异值。假设某个固定 $s>0$ 和非负自伴 $H_T$ 满足
$$
         \sigma_j(P)\le C_0\,\sigma_j(e^{-s H_T}),\qquad
         \log\operatorname{Tr} e^{-aH_T}\le C_1 a^{-2}
                                              \quad(0<a\le1).       \tag{1}
$$
则 $0<\delta\le1/2$ 时
$$
       \boxed{\quad
            I_\rho(1:2)\le C\delta
                   \exp\!\left(C|\log\delta|^{2/3}\right).
              \quad}                                                 \tag{2}
$$

$\delta=0$ 时互信息为零。若只知每个固定正时间的热迹一致有界，仍有 $I_\rho(1:2)\le C_\alpha\delta^\alpha$ 对每个 $0<\alpha<1$ 成立。在物理帽的应用中，只要两端参考归一后的剩余标量 $N$ 一致远离零，中段为 $e^{-sH_T}$，即可用 (1)。因而若协方差对所有 $m>0$ 都是 $O(T^{-m})$，则取遍有限输出后的互信息也对所有 $m>0$ 都是 $O(T^{-m})$。这里协方差的常数也须与输出无关。

## 有限张量秩和迹范数

用 $P_r$ 表按上述两槽展开保留前 $r$ 个奇异值所得的张量，令 $\rho^{(r)}=Q^{1/4}P_r Q^{1/4}$，允许它不正且迹不为一。由 Schatten Hölder，
$$
             \|\rho-\rho^{(r)}\|_1
                 \le\|Q^{1/4}\|_4^2 \|P-P_r\|_2
                 =\Big(\sum_{j>r}\sigma_j(P)^2\Big)^{1/2}=:b_r .
$$
任一两槽张量 $W$ 的展开秩不超过 $l$ 时，
$$
           \|W\|_1\le l\sup_{\|A\|,\|B\|\le1}
                                      |\operatorname{Tr}W(A\otimes B)|.
                                                                    \tag{3}
$$
确实在其第一槽的系数空间中，以迹范数取 Auerbach 基 $X_i$。可在单位球的基中最大化体积行列式的模，此时对偶坐标范数均为一，否则替换一根基向量就能增大体积。由 Hahn–Banach 把坐标延到整个迹类，写成与范数一矩阵 $A_i$ 的迹配对。于是 $W=\sum_i X_i\otimes Y_i$，每个 $Y_i$ 的迹范数由固定 $A=A_i$ 后的右端上确界控制。

因 $Q$ 是乘积，$\rho^{(r)}-\rho_1\otimes\rho_2$ 的展开秩至多 $r+1$。用 (3) 并加回尾部得
$$
              \epsilon:=\|\rho-\rho_1\otimes\rho_2\|_1
                    \le(r+1)\delta+(r+2)b_r .                      \tag{4}
$$
若协方差只对两份自伴收缩给出，将每一槽拆成实部和虚部，仅多四倍。

令 $E_j$ 按递增次序计 $H_T$ 的谱，含重数。由 $j e^{-a E_j}\le e^{C_1/a^2}$，对大 $j$ 取 $a=(2C_1/\log j)^{1/2}$，可令 $C_1\ge1$，得 $E_j\ge c(\log j)^{3/2}$。因此
$$
                  b_r\le C\exp\!\left(-c_s(\log(r+1))^{3/2}\right).
$$
这里在平方尾中只对一个热因子用第 $r+1$ 层的界，另一因子求迹即可。选 $r$ 为 $\exp(C_s(1+|\log\delta|)^{2/3})$ 的上取整，使 $b_r\le\delta$，得
$$
             \epsilon\le C\delta\exp(C|\log\delta|^{2/3}) .         \tag{5}
$$
若只有各正时热迹的共同界，用任意固定小 $a$ 就有 $e^{-s E_j}\le C_{a,s}j^{-s/a}$，从而 $b_r\le C_m r^{-m}$ 对每个固定 $m$ 成立。在 (4) 中取 $r=\lceil\delta^{-1/m}\rceil$，得任意小于一的幂。

## 共同参考态下相对熵的连续性

本节无需张量分解。对任意两个密度矩阵 $R,S$ 和一份覆盖二者支撑的参考密度矩阵 $Q$，用
$$
          M=\max\big(\|Q^{-1/4}R Q^{-1/4}\|_2,\,
                         \|Q^{-1/4}S Q^{-1/4}\|_2\big)\ge1,\qquad
          u=\|R-S\|_1>0 .
$$
下界一由与 $Q^{1/2}$ 配对得到。则
$$
       \boxed{\qquad
          |D(R\Vert Q)-D(S\Vert Q)|
                    \le C u\big(1+\log(2M/u)\big).
                   \qquad}                                        \tag{6}
$$

限在 $Q$ 的支撑。置 $Z=S-R$，$\tau=(1-t)R+tS$，$0<t<1$，$m=\min(t,1-t)$。$\tau$ 的支撑是固定的 $P_0=\operatorname{supp}(R+S)$。在这份支撑内求导，
$$
             \frac{d}{dt}D(\tau\Vert Q)
                        =\operatorname{Tr}Z(\log\tau-\log Q).
$$
第一份对数在零空间任意赋有限值，取零即可。又 $-m^{-1}\tau\le Z\le m^{-1}\tau$，所以
$$
           Z=\tau^{1/2} B\tau^{1/2},\qquad \|B\|\le m^{-1}.
$$

分别用 $\tau_i,E_i$ 及 $q_j,F_j$ 表 $\tau,Q$ 的谱值与谱投影，以下的 $i$ 只取正谱。以 $\tau_i\operatorname{Tr}(E_iF_j)$ 作概率，置 $x_{ij}=\log\tau_i-\log q_j$。有

$$
  \begin{aligned}
      E e^{-x}&=\operatorname{Tr}P_0 Q\le1,\\
      E e^{x/2}
         &=\operatorname{Tr}\tau^{3/2} Q^{-1/2}\\
         &\le\|\tau^{1/2}\|_2
                      \|\tau^{1/2}Q^{-1/2}\tau^{1/2}\|_2
          =\|Q^{-1/4}\tau Q^{-1/4}\|_2\le M .
  \end{aligned}                                                       \tag{7}
$$
第二行用循环迹后取 Cauchy，最后一个等式可展开两边平方核对。这里的 $x$ 正是相对模对数在 $\tau^{1/2}$ 上读出的实变量。

取固定光滑紧支函数 $0\le\chi\le1$，在 $[-1,1]$ 恒为一，对 $L\ge1$ 令 $f_L(x)=x\chi(x/L)$。为标量函数 $f$ 写
$$
                      K(f)=\sum_{i,j} f(x_{ij}) E_i F_j .
$$
因 $\operatorname{Tr}Z K(x)=\operatorname{Tr}Z(\log\tau-\log Q)$，可在导数中切开这份谱。对中间部分，
$$
                 \|K(f_L)\|\le C L .
$$
这是将 $\tau^{iv}Q^{-iv}$ 对 $f_L$ 的 Fourier 核积分，$\tau^{iv}$ 在核上置零，两个因子都是收缩；核的一阶范数按伸缩为 $C L$。故中间部分对导数至多贡献 $C u L$。

写 $k_L(x)=x-f_L(x)$。两层谱投影的正交性给
$$
          \|\tau^{1/2}K(k_L)\|_2^2
                 =E |k_L(x)|^2
                 \le C M e^{-L/4},
$$
其中末项用 (7) 及 $x^2\mathbf1_{\{|x|>L\}}\le C e^{-L/4}(e^{x/2}+e^{-x})$。

因此尾部对导数至多贡献
$$
      |\operatorname{Tr}Z K(k_L)|
        \le \|\tau^{1/2} B\|_2\,\|\tau^{1/2}K(k_L)\|_2
                    \le C m^{-1}\sqrt M\,e^{-L/8}.
$$
取 $L=8(1+\log(2\sqrt M/(m u)))$，右端至多 $C u$。中间部分关于 $t$ 也可积，因为 $\int_0^1|\log m|\,dt<\infty$。有限维中两端的相对熵连续到 $t=0,1$，故积分得 (6)。

## 代入两端输出

回到 (1)。$\|P\|_2$ 有共同上界。将其中一槽缩并 $a_i^{1/2}$，得到另一边缘的加权矩阵，因此
$$
          \|Q^{-1/4}(\rho_1\otimes\rho_2)Q^{-1/4}\|_2
                          \le\|P\|_2^2 .
$$
直接展开对数有
$$
              I_\rho(1:2)=D(\rho\Vert Q)
                             -D(\rho_1\otimes\rho_2\Vert Q).
$$
于是以 (6) 和 (5) 得到 (2)，多出的一次对数可吸收到指数的常数。定性热迹版本中先取略大的迹范数幂，再吸收对数即可。未使用真实边缘的任何逆矩。

具体地，在[完整物理帽 (6)](../pulse/cap.md#任意两个有限量子输出)中，将中段热步和 $Z/\sqrt{Z_1Z_2}$ 乘同一正数，若结果为 $e^{-s H_T}$ 和 $N\ge c>0$，则 (1) 的第一项可取 $C_0=1/c$。对 $H_T=A_T+p_0(T)$，第二项是[全部物理荷的热迹](../pairball/heat.md#结论)。非负性亦由[各荷基态下界](../pairball/gap.md#结论)得到。

若协方差估计已在两个完整帽上成立，则直接在输出上成立，因为保幺完全正映射压低算子范数，反线性共轭同样保持范数。以上各项均可在对输出取上确界之前使用，特别不需让输出维数与 $T$ 有任何关系。本文没有证明所需的协方差衰减及归一标量下界。

## 中段强度可以变化

取[非齐次热步 (4)](../pairball/heat.md#非齐次段)，每段所扣的压强按该段自身选取。若总时长 $s>0$ 固定且 $N\ge c>0$，结论 (2) 仍成立，与阶梯段数无关。证明只需用到加压后每段 $H_i$ 满足 (1) 的同一热迹界。令第 $i$ 段长度为 $s_i$，$U$ 为这些热步的有序乘积。由外幂的范数和次乘性，
$$
    \sigma_j(U)^j\le \|\wedge^j U\|
       \le \prod_i\|\wedge^j e^{-s_i H_i}\|
       =\exp\left(-\sum_i s_i\sum_{k=1}^j E_k(H_i)\right).
$$
对 $j$ 充分大，$k\ge j/2$ 上按 (5) 之前的热迹反推得到 $E_k(H_i)\ge c_1(\log j)^{3/2}$，其余层非负。因此 $\sigma_j(U)\le\exp(-c_2s(\log j)^{3/2})$。这正是 (5) 所需的界。对有界连续的时间强度，按[中段的算子范数传递](../pulse/cap.md)用阶梯逼近，或对每个固定外幂的矩阵元按有限行列式取弱极限，仍有同一结论。
