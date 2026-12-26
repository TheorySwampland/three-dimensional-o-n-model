# 用局部能量截去高计数和高实值

**研究推导，待复核。** 沿用[局部混合割](hop.md)与[整数割出盒判据](../nullcone/electrode.md)。三维最近邻零场球面，固定有限 $N\ge3$，$m_*=0$，有限周期正方截面边长 $L$、面积 $A=L^2$。按边长 $l\ge4$ 平铺割面，只在各方形内部水平边和全部自环上移动标记。以下正用同一份[两种梯度的能量](../nullcone/hop.md#两种梯度的积分)。仅有荷态与真空的小熵耦合时，截断一个测试会额外付出没有乘上总能量的小量。这里直接用梯度吸收，该额外项可按盒边长做得指数小。

## 出口条件

用 $\mathcal X_m$ 表[两份出口](hop.md#两份出口)合成的局部读数。取 $M=l^4$、$B=2+\max_{i\in D}(|y_i|+k_i)$，$D$ 为单个方形。真实外资料、水平边移动和高斯记录在真空下的全格极限记为 $\pi$。设
$$
        \Delta_l=\sup_{\substack{1/8\le s\le 1/4\\-1\le t\le0}}
               l^{-2}\mathbb E_\pi\big[
                   \mathcal X_k\mathbf1_{\{B\le 4M\}}\big] .
$$
固定 $c>0$ 充分小，在 $\mu\downarrow0$ 时令 $l=\lfloor c\log(2/\mu)\rfloor$。有固定 $\epsilon>0$ 使
$$
             \boxed{\qquad g(\mu)/\mu^2
                          \lesssim\Delta_l+\mu^\epsilon .\qquad}    \tag{1}
$$
$g$ 是原模型的体化学势增压。这一尺度使用按边长的指数，仍需控制带记录的真实出口平方，且 $\mathcal X_k$ 同时含实值和离散方向。这里没有由另一种出口的估计直接推断本式的 $\Delta_l$。

## 同一时刻的截断

取使 $\mu q-E_q$ 最大的荷，故 $E_q\le\mu q\lesssim\mu^2 A$。取同一时刻 $s,t$ 使[两种能量](../nullcone/hop.md#已移动副本上的形式)满足 $d+b_*\le17 E_q$，用 $u$ 表该时刻归一化的复荷态。令 $\mathbb P$ 为真空记录及其它资料的联合律，$\nu_q=|u|^2\mathbb P$。由[计数和实记录尾 (1)](../nullcone/tailcount.md)有
$$
 \sum_i\mathbb E_{\nu_q}
      \left[k_i\mathbf1_{\{k_i>M/2\}}
                   +|y_i|^2\mathbf1_{\{|y_i|>M/2\}}\right]
                         \lesssim E_q+A e^{-c_1 M}.                \tag{2}
$$
以下均取 $l$ 充分大。取光滑实函数 $0\le f\le1$，在单位球内为一、半径二外为零。在每个方形 $D$ 上另作截断
$$
          \chi_D=\prod_{i\in D}
                 f(y_i/M)\,\mathbf1_{\{k_i\le M\}},
                   \qquad u^D=\chi_D u .
$$
一次只截这一座方形，其余记录保持不动。令 $\mathcal D_D$ 为[实际记录费用](hop.md#可行计数的格路)，计入相应的外区平均。则
$$
 \begin{aligned}
       \sum_D\mathcal D_D(u^D)&\lesssim E_q+A e^{-c_2 M},\\
    \sum_D\mathbb E_{\nu_q}\big[(1-\chi_D^2)|y_D|^2\big]
                     &\lesssim l^2 M^2(E_q+A e^{-c_2 M}).
 \end{aligned}                                                       \tag{3}
$$
第一行对实梯度用乘法公式及 (2)。对正向计数差写
$\Delta u^D=(\chi_D)_{\rm end}\Delta u+u_{\rm start}\Delta\chi_D$。
移位使截断改变时，起点已有一个受涉及的计数至少 $M-1$，由[前向权上界](hop.md#改动固定枚数的标签)和 (2) 支付。每个点只涉及固定条边。第二行中 $|y_D|^2$ 的大单项由 (2) 处理，其余项和至多 $l^2 M^2$，截断改变的概率在方形内用并集界。于是 (3) 给出所需结论。

## 只在截断内使用耦合

记 $Z_D=\mathcal X_k\mathbf1_{\{B\le4M\}}$，有 $Z_D\le e^{C l}$，由[两份出口 (4)](hop.md#两份出口)。取 $\omega=\operatorname{Im}(\bar u\nabla_y u)$。全局的荷恒等式是
$q=\mathbb E_{\mathbb P}[\mathcal J y\cdot\omega]$。
逐盒换成 $\chi_D^2\omega_D$，总误差由 (3) 和 Cauchy 至多是
$C l M\sqrt{E_q(E_q+A e^{-c_2 M})}$。
每盒的 $\chi_D^2\omega_D$ 恰为 $u^D$ 的相应读数。把其它记录和[外资料](../nullcone/electrode.md#盒上的条件律)保留，在每盒用[接入梯度 (4)](hop.md#两份出口)。因为 $\chi_D\ne0$ 时 $B\le4M$，再用 (3)，得
$$
  q\le e^{C l}(E_q+A e^{-c_2 M})
            +C\sqrt{(E_q+A e^{-c_2 M})
                             \sum_D\mathbb E_{\nu_q} Z_D}.
                                                                    \tag{4}
$$
这里 $u$ 在每个可行计数下对局部 $y$ 光滑，$u^D$ 取紧支，故不需对真实荷态的所有计数先作统一梯度逼近。

按[移动副本后的耦合](../nullcone/hop.md#与小熵及旋转分部共用)，在支撑所用的 $2l+4$ 层给出可见自旋、计数、移动数和记录，荷态与真空的每盒资料不等概率按盒平均后至多为
$C l^3(\mu^2+1/L )^\eta$，其中 $\eta>0$ 固定，因每个点至多在固定多个盒的给定资料中出现。故
$$
      \limsup_{L\to\infty}\frac1A\sum_D\mathbb E_{\nu_q} Z_D
                         \le \Delta_l+e^{C' l}\mu^{2\eta} .         \tag{5}
$$
只在这一步付大于一的耦合费用。先固定 $\mu,l$，取 $L$ 为 $2l$ 的倍数送极限。局部真空的全变差收敛用[整数割局部估计](../nullcone/electrode.md#定量判据)，然后附加移动副本的条件抽样，在 $s,t$ 上仍一致。式 (5) 不依赖本次能量所选的时刻。

取 $l$ 如结论。令 $c$ 充分小使 $\mu e^{C l}\le1/4$ 且 $e^{C'l}\mu^{2\eta}\le\mu^\eta$。在 (4) 中用 $E_q\le\mu q$ 和两倍乘积不等式，于 $q$ 一侧吸收线性项。因 $e^{C l-c_2M}$ 小于任意 $\mu$ 的固定正幂，得到
$$
      \limsup_L\frac{q}{A}\lesssim
                             \mu(\Delta_l+\mu^\eta).
$$
取有限截面的 $\mu q-E_q$ 除以面积再送截面即得 (1)。此处 $M$ 的四次幂只用于截断，不能把它当作未截断实记录的上界。
