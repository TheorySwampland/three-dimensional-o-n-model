# 四臂阈值内的原格预测只需要单盒恢复

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，固定 $\beta_\chi$。只加[标准柱曲率](../../os/vector/twist.md)一致有界时，先给出完整壳预测的尾估计。再加非零全格距磁场极限及[单盒镜像检验 (P)](../entropy/grid.md)，则磁不可见的低次点插入消失。这里不另假设匹配报告或共形。对照[真空到自由盒的比较](../charge/fourth.md)，以下在较小盒切内洞，直接控制相同原格预测的高水平尾。

## 一枚壳上的高水平

令 $Z$ 为支于 $Q_t$ 的复有界读数，$1\le t\le s/256$，$P_u=E[Z\mid\partial Q_u]$ 为内核预测，$m_u=E_{Q_{4u}}^{\rm free}|P_u|$。外图 $\pi$ 可以取全格自由态，也可取包含 $Q_{4s}$ 的任一自由盒。记
$$
                      \nu=4\gamma>2
$$
其中 $\gamma$ 见[小接线严格幂](../smoothing/pin.md)，可将其减小使 $\nu<3$。任一壳事件 $D\in\sigma(\partial Q_s)$ 有
$$
 \boxed{\quad
       E_\pi[|P_s|\mathbf1_D]\le C\,m_t\big[\pi(D)+(t/s)^\nu\big].
       \quad}                                                      \tag{1}
$$
对有限盒，先在 $\partial Q_t$ 与 $\partial Q_s$ 的联合记录上删去 $Q_{4t}$ 的出边，按[单侧分片](../stress/volume.md#一张切口的代价)只付常数。删后两侧独立，记外边缘为 $q$，得
$$
           E_\pi[|P_s|\mathbf1_D]\le E_\pi[|P_t|\mathbf1_D]
                                    \le C m_t q(D).
$$
删掉的键都在 $Q_{4t+1}$ 里，直接用[全真角的四臂比较 (2)](../risk/affinity.md#自由外图对整张真角表的平方-hellinger-损失)得 (1)。当 $s/(4t+1)<64$ 时可放大常数用平凡界。满格结论由自由穷竭得到，给定壳后的内核不变。

令 $n\to\infty$，$Z=Z_n$ 的支撑半径为 $o(n)$，上确界可随 $n$ 变化。假设对每个固定的充分小 $u>0$ 有
$$
                \limsup_n m_{\lfloor un\rfloor}(Z_n)\le C_0 u^{-p},
                                  \qquad 0<p<\nu .                 \tag{2}
$$
任意固定 $b>0$，取 $s=\lfloor bn\rfloor$。对所有足够大的 $M$，
$$
 \begin{aligned}
      \limsup_n \pi\{|P_s|>M\}&\le C_b M^{-\nu/p},\\
      \limsup_n E_\pi[|P_s|\mathbf1_{\{|P_s|>M\}}]&
                                      \le C_b M^{1-\nu/p}.         \tag{3}
 \end{aligned}
$$
在 (1) 取 $u=(4 C C_0/M)^{1/p}$ 和 $t=\lfloor un\rfloor$，其中 $C_0$ 可先增大到至少一。对固定 $M$ 和充分大的 $n$，右端的 $C m_t\pi(D)$ 至多是左端的一半。剩下的项就是所需界。这里只在先送 $n$ 的次序下得到尾，未断言随 $n$ 变化阈值处的弱型范数一致有界。特别地，(2) 使这些壳预测在一阶一致可积。

## 对完整原格测试恢复

现在加非零全格距磁极限及 (P)。用磁场单位 $z_n=z(1/n)$。假定 $Z_n$ 和每个互离磁点词的配对在互离紧集上一致趋零，即
$$
      E[Z_n\prod_{j=1}^l z_n s_{x_j}^{i_j}]\to0
$$
对 $0,x_1/n,\ldots,x_l/n$ 两两有正距的紧集成立，包括没有磁点时的期望。则在 (2) 下
$$
              \boxed{\quad m_{\lfloor bn\rfloor}(Z_n)\to0
                                    \qquad (b>0).\quad}             \tag{4}
$$

取 $0<v<w<b$。令 $U=P_{\lfloor vn\rfloor}$，以下用全格律。对原格上 $Q_{\lfloor wn\rfloor}$ 外的任意固定有限组光滑紧支磁窗 $W_n$，有
$$
              E[U e^{\mathrm i \xi W_n}]=
              E[Z_n e^{\mathrm i \xi W_n}]\to0                    \tag{5}
$$
对每个固定实向量 $\xi$ 成立。按[只用分离点的版本](../stress/vacuum.md#只用分离点的版本)，取足够小的固定比例内层，先换其预测再切四倍自由盒，用外侧 Wick 估计指数级数尾及碰撞带即可。此步不使用该文的匹配假设。

对任意固定的有界连续函数 $g$ 也有 $E[U g(W_n)]\to0$。实际上 $W_n$ 真律紧，用 (3) 知 $U$ 对其加权的有号分布全变差一致有界且紧，由 (5) 及 Fourier 唯一性即得。也可允许 $g$ 为连续性分箱的指标，因由 (3) 和原磁窗的弱收敛，在分箱边界附近的有号质量一致小。

由[单盒与闭合壳的等价 (3)](inside.md#一个镜像盒足以判定闭合壳屏蔽)有 (S)，故[完整分离核](../pressure/kernel.md#结论)在内端 $Q_v$ 及外端 $\overline Q_w^c$ 有一阶强收敛。于是给定 $\epsilon>0$，可取外端固定有限磁分箱 $\mathcal B_n$，使对内端任意模一测试 $F$ 及外端任意模一测试 $G$ 有
$$
        \limsup_n\sup_{F,G}
                    |E[F(G-E[G\mid\mathcal B_n])]|\le \epsilon .
$$
这里可用稍大于 $v$ 的内端留取整余量。具体只需将极限密度用两端各自连续性分箱上的矩形函数在边缘积下作一阶逼近，再用强收敛回到原格，替换 $G$ 后该矩形函数的配对差严格为零。

取 $F=U\mathbf1_{\{|U|\le M\}}/M$。按 (3)，
$$
 \limsup_n\sup_{|G|\le1}|E[Z_nG]|
       \le M\epsilon+C_v M^{1-\nu/p}
              +\limsup_n\sup_{|G|\le1}|E[U E[G\mid\mathcal B_n]]|.
$$
最后一项为零，因为只需加总固定有限个箱指标的绝对配对。对固定 $M$ 送 $\epsilon\downarrow0$，再令 $M\to\infty$。故 $E|P_{\lfloor bn\rfloor}|\to0$。

这给出 $P_{\lfloor bn\rfloor}$ 在全格下依概率趋零，由[自由盒反向比较](../smoothing/box.md)在四倍自由盒下也依概率趋零，再用该自由盒的 (3) 即得 (4)。亦可在已经得到全部全格一阶预测消失后直接用[四臂返回 (1)](../charge/fourth.md)。

据此用[周期和转移估计](period.md)，有正比例间隔的反射范数及整层夹心也趋零。特别在全格距共形磁场、$B>0$ 及相同 (P) 下，[通量点插入空间](../stress/tower.md)满足 $\mathcal N\cap\mathcal V_p=0$ 对全部 $p<4\gamma$ 成立。这包括次数二及略高的情形，去掉了[二次消失](../stress/closure.md#两次切口消去守恒向量)这一步的匹配报告。次数三可能含有通量能量零的点插入，(3) 尚不覆盖它们。
