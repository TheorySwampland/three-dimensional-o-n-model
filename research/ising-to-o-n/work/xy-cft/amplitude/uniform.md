# 在温度和磁场同时变化时保留磁化平方

**研究推导，待复核。** 取 $b\le\beta_\chi$ 接近三维自由 XY 的临界逆温度，$d=\beta_\chi-b$。给齐次非负纵场 $h$，记 $m=M_b(h)$。有固定 $(\eta,c,C)>0$，使当 $d+m$ 充分小时
$$
 \boxed{\qquad
    \langle \cos(\theta_x+\theta_y)\rangle_{b,h}
          \le C m^2(d+m)^\eta
          \qquad (|x-y|_\infty\le (d+m)^{-c}).
 \qquad}                                                             \tag{1}
$$
这里 $\eta,c$ 可取很小的常数。强于[固定临界点的二荷上界](source.md#结论)之处，是在 $m$ 比 $d$ 小任意多时仍保留 $m^2$，并允许两个同号端点间的距离发散。$m=0$ 直接用同号矩比较。整个证明不需全格距极限。

## 换色以后仍有一枚真场腿

取[近临界小盒比较 (3)、(4)](near.md#在一枚小盒保留真实远腿)中的
$$
           L=\lfloor c_1 (d+m)^{-1/5}\rfloor,\qquad
                              L^{c_0}\le s\le L .
$$
令 $f$ 为 $Q_s\setminus\{0\}$ 的均匀概率，$F=\sum_i f_i z_i^2$。记 $\sigma=\|F\|_{p,b,0}$，$p\ge2$ 为固定偶数。由[无外场的二荷矩 (5)](cycle.md#三维临界尺度)，
$$
       m+\sigma\le C_p A_s s^{-\gamma},\qquad
        A_s=X_s/s^3\gtrsim s^{-2},                                  \tag{2}
$$
其中 $X_s$ 取临界点积核，$\gamma>0$ 与 $p$ 无关。这里用 $m\le C s^{-5}$ 并可缩小 $\gamma$。

在全格上给定 $h$，如[小盒上一条臂](source.md#在小盒上放大一条臂)中接共同幽灵点 $g$，使用第一色普通桥 $\mu$、端点 $g,0$、接合权 $P=\sum f_iP_i$。由所引文 (6)、(7)，以及未加场的 (4) 行下界，
$$
    c A_s\langle z_0^2\rangle_{b,h}\le 16m\,\mu(P),
                \qquad \mu(1)=m/2.
$$
这里的开路式先在有限盒上用，同一位置的磁矩最后取自由穷竭。现在改进 (7) 中的高次项为
$$
               \mu(P^p)\le C_p m\,[s^{-3p}+(m+\sigma)^{p-1}].
                                                                      \tag{3}
$$
小 $P$ 部分直接保留 $\mu(1)$。其余由单链换色、补入重合点后，须控制
$$
         \left\langle X_g X_0
                      \Big(\sum_i f_i X_iY_i\Big)^p\right\rangle_{\rm aug}.
$$
将 $X_g,X_0$ 展成各自的正负一荷，再把 $X_iY_i$ 展成正负二荷。总荷为零的项才非零。把 $g$ 固定为零角后，余下普通点上的总荷为 $1$ 或 $-1$。因此在[带场的标签分解 (2)](source.md#把二荷窗的矩带入正场)中，至少有一枚标签接到实际纵场，付一个 $m$。若该腿是 $0$ 处的普通腿，其余 $p$ 组双荷按同文 (3) 的证明至多付 $(\sigma+3m)^p$。若它在某组双荷内，该组剩余部分和 $0$ 的腿都可用模一控制，余下 $p-1$ 组至多付 $(\sigma+3m)^{p-1}$。对所有可能的首腿和符号表求和，便得 (3)。在有限盒计算时各处磁化上界直接用其全格值 $m$。

用 Hölder 得
$$
 \langle z_0^2\rangle_{b,h}
    \le C_p m^2\,[s^{-3}/A_s+
                       s^{-\gamma(1-1/p)} A_s^{-1/p}].
$$
先固定 $p$ 充分大，再用 $s\gtrsim (d+m)^{-c_0/5}$。得到某个 $\eta_0>0$，使同点二荷至多为 $C m^2(d+m)^{\eta_0}$。

## 从同点到增长的距离

在[开迹份额的双份展开](share.md#不同开迹和两种重叠)中，写
$$
           C_{ij}=\langle z_i\bar z_j\rangle_{b,h},
                     \qquad M_{ij}=\langle z_i z_j\rangle_{b,h}.
$$
由于 $C\odot M$ 是 Gram 矩阵且 $C_{ii}=1$，有
$$
             C_{ij} M_{ij}\le\sqrt{M_{ii}M_{jj}}.                     \tag{4}
$$
在 $r=1+|i-j|_\infty\le (d+m)^{-c}+1$ 时，取临界完整自由盒 $Q_{\lceil r^3\rceil}$，适当增大固定倍率。由[触面比较](../drift/image.md#不损失的方向)及临界 $G(i,j)\gtrsim r^{-2}$，截断损失至多 $C r^{-3}$。盒内改变温度的损失至多 $C d r^9$，故取 $c<1/11$ 时已得 $C_{ij}\ge G_b(i,j)\ge c' r^{-2}$。有限小半径仅用一条有限路即可。再取 $2c<\eta_0$，由 (4) 得 (1)，其中 $\eta=\eta_0-2c$。

## 两个应用

第一，若有 $k$ 枚同号标签 $x_i$，其中可组成 $l$ 对互不共用标签的近对，每对满足 (1) 的距离要求，则
$$
      0\le\left\langle\prod_{i=1}^k z_{x_i}\right\rangle_{b,h}
                    \le m^k[C(d+m)^\eta]^l.                          \tag{5}
$$
把所有场接到同一幽灵点。在有源与真空的两份展开中，所有普通正腿都只能与负荷的幽灵端连接。因此每次反转指定两枚普通腿的两条配对段，把这两腿转入真空，其质量至多为对应的同号二荷乘其余同号矩。这用的是[正场同号矩的幽灵点切换](../../large-charge/ghost.md#边界定向和跨副本标记)，幽灵处不配对，故没有选择幽灵腿的组合代价。最后对孤腿逐个使用即可。

第二，在同一场 $h$ 下若 $b_1\le b_2\le\beta_\chi$ 均在此区间内，写 $m_i=M_{b_i}(h)$。由[逐边相位平方](../../large-charge/harmonic.md#保留有限频率的正场温度窗口)及 (1)，
$$
       0\le h(m_2-m_1)\le C(b_2-b_1)
                              m_2^2(\beta_\chi-b_2+m_2)^\eta .
$$
这提供了[亚临界磁化率局部变化率](stability.md#近临界可和侧)在非零均匀场中的版本。特别 $b_2<\beta_\chi$ 时先除以 $h^2$ 再令 $h\downarrow0$ 也能保留 $\beta_\chi-b_2$ 的幂次。
