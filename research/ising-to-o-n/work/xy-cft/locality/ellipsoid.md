# 任意方向磁读数的协方差椭球内平移

**条件定理，研究推导待复核。** 取[有号小簇](signed.md)的三维临界自由 XY 全格态，假设[标准柱曲率](../../os/vector/twist.md)一致有界，记 $0<\alpha=1-2\epsilon<1$。在格距单位中取直径 $O(L)$ 的平面片，读出
$$
  Z_x=u s_{(x,0)}+v s_{(x,1)},\qquad
  u,v\ge0,\quad c\le u+v\le C,\qquad
  T=A Z,\quad A A^\top=I_k .
$$
$A$ 为任意确定的实矩阵，可以随 $L$ 变动，包含两色。$W$ 为离片至少 $cL$ 的任意真实资料，可以包含这片邻域外的全部自旋及独立噪声。记
$$
       \Sigma=\operatorname{Cov} T,\qquad V=I_k+\Sigma,\qquad
       |z|_V=|V^{-1/2}z| .
$$
由[平面二点 (1)–(2)](frequency.md#面内权重)或直接用行和，$I_k\le V\le C L^\alpha I_k$。以下可同时含方差为常数及按幂次发散的方向。

## 平移界

存在 $K<\infty$ 和 $\nu,\zeta>0$，对
$$
    \log^K(2L)\le H\le L,\qquad k\le H^\zeta,\qquad
     \sigma=H^{-\nu/2},\qquad T'=T+\sigma N_k
$$
成立下式，$N_k$ 为独立标准高斯。对任何 $0\le f\le1$ 可测、$D>0$ 及 $|z|_V\le H^{-2}$，
$$
       \boxed{\qquad
         E f(T'+z,W)\le 2J E f(T',W)+ C_D L^{-D},\qquad
         J=\left\lceil\frac{(2D+4)\log L}{\log H}\right\rceil .
                   \qquad}                                         \tag{1}
$$
只需充分大的 $L$。位移也可依赖于 $W$。特别 $H=L^\delta$，$\delta>0$ 任意固定时，费用 $2J$ 有界。保留趋零的高斯是为了允许可测测试。使用一份固定强度噪声的估计问题可直接吸收此项，见[下节](#固定噪声的估计)。

### 多对数门槛

[有号小簇 (1)–(2)](signed.md#结论)中的 $M\ge L^\delta$ 可换为
$M\ge\log^{K_0}(2L)$，$K_0$ 仅依赖原文 $\eta$ 和模型常数，仍有失败概率 $C e^{-c M^\kappa}$。事实上在[截断和分组](signed.md#截断)中先固定 (8) 中保留严格余量的 $\eta,\theta$ 及 $p$，使 $\eta p>\alpha/2+1$。舍去大块的误差除以 $S$ 至多 $C\log^C(2L) M^{-\eta/2}$，其余舍去大值的误差至多 $C_p\log^{C_p}(2L)M^{\alpha/2-\eta p}$。略去均值很小的块至多损失 $C\sqrt{\log(2L)} M^{-\eta}$。分组 (10) 仍给 $M^{\kappa_1}$，取 $0<\kappa_1<b-2\theta-3\eta/2$。有限多个对数幂都可由取足够大的 $K_0$ 吸收。最后一行的 $\log(2L)$ 由 $M^\eta$ 吸收。原文选择尺度等其他步骤只需原来的上门槛。下文再要求 $2\eta<1-\alpha$。

### 根据频率选择方差

同时留出两色所有触片、直径不超过 $C_0 L/H$ 的簇的独立符号，给定其余资料 $\mathcal A$，包含 $W$。按[分批平滑](../screen/pulse.md#分组与频率)将符号独立等概率放入 $J$ 批，给定批次后各批读数的条件律记作 $\rho_i$。取
$$
            |t|\le H^\nu,\qquad t^\top Vt\ge H^2,
                    \qquad 0<\nu<(1-\alpha)/2 .
$$
取 $t\cdot T$ 方差较大的一色，写该色系数为 $a$，方差为 $M$。由两色正交，
$$
      M\ge (H^2-H^{2\nu})/2,\qquad \|a\|_2^2\le H^{2\nu}.
$$
故 $M^{1-\alpha}\ge C\|a\|_2^2\log(2L)$，常数可任意大，只须 $K$ 足够大。于是在[有号小簇 (1)](signed.md#结论)中可以取门槛参数等于该方向方差 $M$ 本身。在该频率上，除去概率 $C e^{-c M^\kappa}$ 的资料，留出的符号中有一组使
$$
          |a_C|^2\le M^{\alpha-1+2\eta}\le 1,\qquad
                      \sum a_C^2\ge M^{1-\alpha-2\eta}.
$$
这组的选法随 $t$ 变，整个留出的符号表与分批办法不随 $t$ 变。给定 $\mathcal A$，对分批取平均，$\lvert\widehat\rho_i(t)\rvert$ 的均值至多为这些项的
$\prod_C(1-J^{-1}+J^{-1}|\cos(a_C)|)$。
于是有某个 $\lambda>0$，
$$
                   E|\widehat\rho_i(t)|
                            \le C\exp(-c H^\lambda/J).
$$

### 低频椭球

各批附加独立协方差 $\sigma^2 I_k/J$ 的高斯，所得条件密度记为 $p_i$。在 $|t|>H^\nu$ 以一半高斯因子给 $\exp(-H^\nu/(4J))$，余下可积分。故取 $\lambda$ 更小使 $\lambda<\nu$，再取 $\zeta<\lambda/8$ 和 $K$ 足够大，得到
$$
       E\int_{\{t^\top Vt>H^2\}}|\widehat p_i(t)|\,dt
          \le \exp(C k\log L-c H^\lambda/J)
          \le \exp(-H^{\lambda/2}).
$$
这里 $J\le C_D\log L$。由 Markov，除去不超过 $J\exp(-H^{\lambda/2}/2)$ 的资料和分批概率，各批积分都不超过 $\exp(-H^{\lambda/2}/2)$。

在其余资料上，对所有 $|z|_V\le H^{-2}$ 一致有
$$
                \|p_i(\cdot+z)-p_i\|_1\le C/H .
$$
确实，低频椭球内 $|t\cdot z|\le H^{-1}$。取一维 Schwartz 函数 $q$ 的 Fourier 变换在 $[-1,1]$ 恒为一、支在 $[-2,2]$。以
$\int H^{-1}q(u/H)p_i(x-uz)\,du$
近似 $p_i(x)$，上确界误差由上述积分乘常数控制，近似函数沿 $z$ 的平移在 $L^1$ 中至多花 $\|q'\|_1/H$。上确界误差只在半径 $L^3$ 的球上积分即可，因每批读数在加高斯前长度至多 $C L$，平移也至多 $C L$，原密度和其平移在球外由高斯尾直接控制。体积代价仍为 $\exp(C k\log L)$。

最后给定这些资料，用各批独立的 $U_i\sim p_i$。事件 $p_i(U_i)>2p_i(U_i+z)$ 的条件概率至多 $2C/H$，故全部发生的概率至多 $H^{-J/2}$。补事件按可用的批次求和，各自只把 $U_i$ 平移 $z$，每批至多花未移积分的两倍，见[单批换元](../screen/pulse.md#只移动有足够密度的一批)。积分掉资料及分批即得 (1)。

## 固定噪声的估计

设 $|g|\le1$ 可测，$N$ 为独立于所有上述变量的标准 $k$ 维高斯。置
$$
     G=g(T+N,W),\qquad h(t,w)=E_N g(t+N,w),\qquad
                 e=E\operatorname{Var}_N g(T+N,W).
$$
有
$$
         E|h(T',W)-G|^2+E|\nabla h(T',W)|^2\le C e .                \tag{2}
$$
确实，给定 $T=t,W=w$，在积分中减去 $h(t,w)$，对平移 $r$ 的高斯密度比及其任一方向导数用 Cauchy，得
$$
  |h(t+r,w)-h(t,w)|^2+|\nabla h(t+r,w)|^2
       \le (2+|r|^2)e^{|r|^2}\operatorname{Var}_N g(t+N,w).
$$
梯度用单位方向的上确界，导数比的平方积分沿单位方向 $d$ 为 $(1+|d\cdot r|^2)e^{|r|^2}$。取 $r=\sigma N_k$，由 $k\sigma^2=o(1)$ 得 (2)。且 $|\nabla h|\le1$，故 (1) 给出
$$
      \sup_{|z|_V\le H^{-2}}
                 E|\nabla h(T'+z,W)|^2\le C J e+C_D L^{-D}.         \tag{3}
$$
这里 $N_k$ 与 $N$ 各自独立。$N$ 若为其他固定正强度的各向同性高斯，重标 $u,v$ 即可。

## 从小梯度到有限个取值

给定 $W$ 后只保留 $m$ 个实数值。对任意 $B\ge1$，存在这样的 $Q=Q(T',W)$ 使
$$
 \begin{aligned}
     m&\le (C B\sqrt{k}\,H^2)^k,\\
     E|G-Q|^2&\le C(1+\|V\| H^{-4} J)e
                  +C_D L^{-D}
                  +4\Pr\{|V^{-1/2}T'|_\infty>B\} .                \tag{4}
 \end{aligned}
$$
差分费用不含维数的指数。取 $U=V^{-1/2}T'$，在 $U$ 坐标中按边长 $a=H^{-2}/\sqrt{k}$ 的立方体分割，网格原点在一个基本方块内均匀随机选取。每个与 $[-B,B]^k$ 相交的格内以 $h(V^{1/2}\cdot,W)$ 的 Lebesgue 平均作为标签，窗外直接取零。给定 $U$，平均网格后，同格的均匀点与 $U$ 之差 $y$ 为两个独立均匀基本方块点之差，律与 $U$ 无关且 $|y|\le H^{-2}$。对每个这样的 $y$ 用
$$
   |h(T'+V^{1/2}y,W)-h(T',W)|^2
       \le \|V\| H^{-4}\int_0^1|\nabla h(T'+s V^{1/2}y,W)|^2\,ds .
$$
由 Jensen、(2)、(3)，加大 (3) 所用的 $D$，再固定一份网格即得 (4)。对固定 $k$、$H=L^\delta$ 可取 $B=L^\delta$，由[有号高矩](../screen/khintchine.md)取足够高的固定阶，最后的概率至多 $C_D L^{-D}$。在 $W$ 本身需要参与预测时，标签值可以依赖 $W$，未断言它们在改变 $W$ 后保持固定。
