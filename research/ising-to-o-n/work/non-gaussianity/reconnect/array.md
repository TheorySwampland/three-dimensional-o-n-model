# 未来平滑窗在整张切向面上的条件累积量

**研究推导，待复核。** 取[逐面报告](../cascade/response.md#设置)的三维最近邻球面 $N=3,4$、周期磁化率端点 $\beta_*$、相同的先验、二荷纪录与时钟。先验也可取[含两枚开关](../cascade/switch.md#两个相反方向的开关)的那一份，按真实报告的后验协方差定时钟。下文估计的是同一时刻后验的累积量，不涉及其创新的平方积分。用 $\|\cdot\|_{\rm HS}$ 表所有张量元的平方和开根。

## 平面与结论

令 $h\in[1/R,1]$ 为二进数，$m=h^{-2}$。同一未来面上放至多 $C m$ 个中心 $x_i$，切向两两至少相隔 $c hR$。取 $0\le\delta<1/20$，$r=Rh^{1+\delta}$，对每个中心取一份非负权 $p_i$，总量至多一，支在中心半径 $c' r$ 内，高度至多 $C(1\vee r)^{-3}$。$c'>0$ 充分小。写
$$
            M=b h^{-(1+\delta)\rho},\qquad A_i=q_{p_i}/M .
$$
假设这些窗口均在所用的加厚盒内。时间限制到中心所在面以前至少 $hR$ 的时刻，若 $hR=1$ 也可包括同面。记 $E_s$ 为给定报告后的条件期望，$\kappa_{d,s}$ 为向量 $A$ 的 $d$ 阶后验联合累积量，$C_s=\kappa_{2,s}$。对 $1<\rho=1+\eta<1.001$，取 $\gamma=1-3\eta$，有绝对常数 $\epsilon_*>0$ 使任意固定整数 $d\ge3$ 满足
$$
 \boxed{\qquad
   \mathbb E\sup_s\|C_s\|_{\rm op}^2\lesssim m^{1-\epsilon_*},
          \qquad
   \mathbb E\sup_s\|\kappa_{d,s}\|_{\rm HS}^2
                           \lesssim_d m^{d/2-\epsilon_*}.
       \qquad}                                                       \tag{1}
$$
下面可取 $\epsilon_*=1/20$。若每个 $p_i$ 允许带号，要求其绝对权仍满足同样条件，两式仍成立。

## 窗口总量

先取非负权。任意固定 $p\ge2$ 和 $\epsilon>0$ 有
$$
         \max_i\|A_i\|_p\lesssim_p1,\qquad
                   \left\|\sum_i A_i\right\|_p
                          \lesssim_{p,\epsilon}m^{1/2+\epsilon}.      \tag{2}
$$
第一式由[二荷盒矩](../../large-charge/tensorhardy.md#结论)及 $2\rho<3$，半径不足一时用 $bR^\rho\gtrsim1$。下面证明第二式，允许 $r$ 远小于中心间距。只在原零场态求充分大的偶数阶即可，实际先验相对它有共同二阶密度界。

在[生成树估计 (1)](../cascade/tree.md#模型和结论)中，对一批 $n\ge2$ 个标号先在各自窗口求平均，再各除以 $M$。以 $D_{ij}=1+|x_i-x_j|/(hR)$ 及 $D$ 为所选中心表的最大 $D_{ij}$。所得累积量的模至多
$$
       C_{n,\epsilon}m^\epsilon D^{-\rho}
                          \sum_{\mathcal T}\prod_{ij\in\mathcal T}
                                                     D_{ij}^{-\rho},
$$
其中 $\mathcal T$ 遍历标号树。确实不同中心的树边直接有该界。同中心的边要在半径 $r$ 内平均 $(r/(1\vee d))^\rho$，$d$ 为两枚标号的实际间距。在原来的根因子处，若全同中心，将它放到任一条边上，若有不同中心，直接取 $C D^{-\rho}$。最短距离的微小损失先提取 $(R/(1\vee r))^{\epsilon'}$，余下放在树上一条最短边，原树可取最小生成树。一条边至多出现 $2\rho+\epsilon'<3$ 次幂的奇性，逐叶求和有界。取 $\epsilon'$ 充分小即可。

按 $D\asymp L$ 的二进档求中心表。每棵树固定根后逐边至多花 $C L^{2-\rho}$，故总和至多
$$
          C_{n,\epsilon} m^{1+\epsilon}
             \sum_{1\le L\lesssim\sqrt m}
                              L^{(2-\rho)(n-1)-\rho}
                     \lesssim_{n,\epsilon} m^{n/2+2\epsilon}.
$$
$L$ 只取二进值。用矩的分拆公式，单点块在零场消失，分摊微小损失便得 (2)。

## 远对与近对

取 $\alpha=1/12$，称 $D_{ij}\ge m^\alpha$ 为远对。对任意固定 $p\ge2$，有
$$
        \max_{i,j\ \mathrm{远}}\left\|\sup_s C_{ij,s}\right\|_p
                                     \lesssim_p m^{-1/6}.            \tag{3}
$$
先看两枚真实位置，应用[还留有空带时的协方差 (1)](../discovery/tilt/delay.md#一份后验)，两位置法向距离至多 $C hR$，切向距离至少 $c hR D_{ij}$。在所用时间以后至少留 $c hR$，有界格距档用同面版本即可。其上界除以 $M^2$ 至多为
$$
      C h^{2\delta\rho}
             \left[D_{ij}^{-2\rho}+\tau h^{\gamma-\epsilon}\right].
$$
再作窗口平均。这条应用对开关先验亦成立。它的[初始两点比较](../cascade/switch.md#两个相反方向的开关)相同，真实过去的单点与双点高矩先在固定切片用磁窗的有界密度矩取得，再取有限加权平均。后验正号及逐段时钟直接在未给出开关真值的联合律上使用，所引证明不变。

后验 $C_{ij,s}\ge0$，由 (2)、条件 Jensen 和 Doob，下面每个非负量的时间上确界在任意固定 $p$ 阶下都为 $O_{p,\epsilon}(m^\epsilon)$：
$$
   \max_i C_{ii,s},\qquad m^{1/6}\max_{i,j\ \mathrm{远}} C_{ij,s},
               \qquad m^{-1}\sum_{i,j} C_{ij,s}.
$$
取最大值时先用足够高的固定阶，再对至多 $C m^2$ 项求和。最后一项至多为 $m^{-1}E_s(\sum_i A_i)^2$。因此远对组成的矩阵的 HS 范数平方至多为 $m^{5/6}$ 乘具有上述性质的因子。其余矩阵按行和的算子范数至多为 $m^{2\alpha}$ 乘同样的因子。这给出 (1) 首式，且左边把期望换成任意固定阶范数仍成立。

## 两份独立的张量及交换量

固定时刻和历史，后验中心化 $X=A-E_s A$，用 $X'$ 表条件独立副本，$S=X+X'$。从这个双份律再独立取一份 $\widetilde S$。对每个固定 $p$ 有
$$
       \|S\cdot\widetilde S\|_{p\mid s}\le
                 C\|\max_i|X_i|\|_{p\mid s}
                           \Big\|\sum_i X_i\Big\|_{p\mid s}.          \tag{4}
$$
给定 $\widetilde S$，对原份 $X$ 上的线性组合用[正关联包络 (2)](../cascade/tree.md#用正关联控制任意局部函数)，系数的绝对值均由 $\max_i|\widetilde S_i|$ 控制。对副本同样处理，再积分即可。由 (2) 和 Doob，(4) 右侧除以 $m^{1/2}$ 后也有上节末尾的高矩性质。只用一份 $X$ 替代 $S$ 亦然。

令 $Z_{ij}$ 为 $\frac12(X_i-X'_i)(X_j-X'_j)$ 在逐点振幅无序对上的投影，必要时给出两枚开关的无序值。由[交换正性](../discovery/gap.md#一张非负密度)，$Z_{ij}\ge0$ 且 $E_s Z_{ij}=C_{ij,s}$。向量 $S$ 在这些资料下已知。为缩短公式，以下 $\Lambda_s$ 表示一份非负因子，每次可换，只要求对任意固定 $p,\epsilon>0$ 有 $\|\sup_s\Lambda_s\|_p\lesssim_{p,\epsilon}m^\epsilon$。可把任何固定多个这样的因子相乘。对每个固定 $l\ge0$ 及固定 $0<\epsilon<1$，有
$$
 \begin{aligned}
    \|E_s X^{\otimes l}\|_{\rm HS}^2
                    &\le \Lambda_s m^{l/2},\\
    \|E_s[Z_{ij} S^{\otimes l}]\|_{\rm HS}^2
         &= E_s[Z_{ij}\widetilde Z_{ij}(S\cdot\widetilde S)^l]
                  \le \Lambda_s m^{l/2} C_{ij,s}^{2-\epsilon}.        \tag{5}
 \end{aligned}
$$
首式也按独立副本写成内积的幂。次式用 Hölder，令 $Z_{ij}$ 的范数阶略大于一，再由一次矩与固定高矩插值。确实 $\max_{i,j}\|Z_{ij}\|_{p\mid s}\le C_p\|\max_i|X_i|\|_{2p\mid s}^2$，故这些高矩都只耗 $\Lambda_s$。内积的高阶用 (4)，所有 $\Lambda_s$ 可取为不依赖 $i,j$ 的共同上界。

## 在最远一对保留交换

用联合生成函数的二阶偏导，
$$
   \partial_i\partial_j\log E_s e^{t\cdot X}
      =\frac{ E_s[Z_{ij}e^{t\cdot S}]}
                      {(E_s e^{t\cdot X})^2}.
$$
只需在原点比较定阶系数。两边再求 $d-2$ 次偏导，右边每项为 (5) 的第二类张量和若干第一类张量的张量积，槽位可重排，总次数为 $d-2$。故
$$
   \sum_{i_3,\ldots,i_d}
         |\kappa_{d,s}(i,j,i_3,\ldots,i_d)|^2
            \le \Lambda_s m^{(d-2)/2} C_{ij,s}^{2-\epsilon}.
                                                                    \tag{6}
$$
凡是含远对的表，先指定一对远的槽位作 $i,j$。对它们求和时用非负性，
$$
       \sum_{i,j\ \mathrm{远}} C_{ij,s}^{2-\epsilon}
           \le \left(\max_{i,j\ \mathrm{远}}C_{ij,s}\right)^{1-\epsilon}
                                 \sum_{ij} C_{ij,s}
           \le \Lambda_s m^{1-(1-\epsilon)/6}.
$$
其余表的中心都离第一枚至多 $C m^\alpha hR$，总数至多 $C_d m^{1+2\alpha(d-1)}$。每个系数只需单窗的定阶矩，按 (2) 和条件 Hölder 一并用 $\Lambda_s$ 控制。因为 $1+2\alpha(d-1)\le d/2-1/6$ 对 $d\ge3$ 都成立，取 $\epsilon$ 充分小即证 (1)。两式甚至都允许把 $1/20$ 换成任一小于 $1/6$ 的固定正数，并对时间上确界取任一固定阶范数。

带号情形将每份窗拆成正负两份，新表在每个中心至多两份。上述计数及各式仍成立。最后用取差的坐标线性映射，其算子范数至多 $\sqrt 2$，得到原表的界。
