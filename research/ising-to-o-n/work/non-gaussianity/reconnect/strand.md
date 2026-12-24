# 后方任取一段，预测它所在整圈的时间

**研究推导，待复核。** 在[整个后方的无向记录](bank.md#记录)上可以把磁链换成按当前记录任意选择的开放段所在的完整圈。二阶预测的上界不随候选段数增长。还可以同时对全部候选段估计，以它们在第二份测度下的同圈矩阵为权。

## 设定和结论

沿用[单侧资料](bank.md#记录)及几何。考虑以下两种零场图律 $\mu$。

* 无磁端的原真空。
* 同页的 $f\to f$ 概率桥及其余圈。此时在两枚有编号的 $f$ 腿之间补一条形式连线，颜色收缩为二维平面 $B$ 上的单位矩阵 $I_B$，不添加时间。即取 $|z_f|^2$ 的两项实色平方之和。由 $G(f,f)=1$ 和每条平面链的权二，给出的平面标记图律与该页完全相同。以后也把磁链称为圈。

在真空情形令 $\nu=\mu$。有磁端时令 $\nu$ 为加上另一条同类形式连线 $|z_W|^2$ 的未归一图律，总质量 $\langle |z_f|^2 |z_W|^2\rangle\lesssim G(W,W)$，用磁四矩上界即可。两条形式连线容许出现在同一个圈中。这份 $\nu$ 与[两臂似然](forward.md#两套实际路径)的两条指定双射有区别。

左侧 $\mathcal D_h$ 中 $B$ 块的所有开放弧编号为 $e$，有磁端时使用 $f$ 的形式连线将其所接的两段连起来。令 $\gamma(e)$ 是整图完成配对后含 $e$ 的圈。令
$$
     m_{i,e}=\mathbb E_\mu[T_i^{\gamma(e)}\mid\mathcal D_h],
      \qquad
     P_{el}=\nu\{\gamma(e)=\gamma(l)\mid\mathcal D_h\},\qquad
     \Lambda_h=\frac{d\nu|_{\mathcal D_h}}{d\mu|_{\mathcal D_h}} .
$$
$P$ 使用 $\nu$ 的条件**概率**，是随机划分的同块矩阵的平均，故半正定。上述密度存在，理由同[判别测度](bank.md#判别测度)。有磁端时先把所有左开放段分别在外部接回，即给 $\mu$ 的正权；反过来额外 $W$ 两腿也可在外部用零步段相连。$\Lambda_h$ 是非负鞅，真空时恒为一。只在一个 $h$ 上提及 $m_i$ 和 $P$ 时省去层号。

令 $v$ 是镜面另一侧开半图上的任意实权，$m(v)=\sum_i v_i m_i$。则几乎处处 $m(v)\in\operatorname{ran}P$，以 $P^\dagger$ 表 Moore–Penrose 逆，有
$$
 \boxed{\quad
     \mathbb E_\mu\frac{m(v)^{\mathsf T}P^\dagger m(v)}{\Lambda_h}
       \le \frac{C_*}2\sum_{ij} v_i v_j
                       \langle z_i^2\bar z_{\theta_h j}^{\,2}\rangle ,
         \qquad
     C_*=\begin{cases}1&\text{真空},\\ C_0^2&\text{有磁端}.\end{cases}
       \quad}                                                       \tag{1}
$$
特别地，因为 $P_{ee}=1$，左边的分子可以换成 $\max_e |m(v)_e|^2$，空表为零。取 $v$ 为单点，即对任意自适应选出的左段在右侧一点的占用预测给出二荷单位的二阶上界。

## 两枚颜色收缩

给任意 $\mathcal D_h$ 可测的实系数 $c_e$，先令 $\sum_e|c_e|$ 有界。在左半图的积分中，按[整个半图的拼接](bank.md#整个半图的拼接)保留每一枚割边副本在外端的坐标。对每条 $e$，选其内部的第一个接合，将这个接合在 $B$ 内的颜色矩阵 $I_B$ 换成
$$
          Q=\zeta\zeta^{\mathsf T},\qquad
                    \zeta=(1,\mathrm i)^{\mathsf T}.
$$
第一个接合可以从任一固定的端口次序确定。替换不改变真实时间微元。对各个 $e$ 单独替换一次，按 $c_e$ 作线性组合，所得局部插入记为 $U_c$。如 $c$ 读带噪报告，允许它依赖零步部分及各左侧接合的块标，按记录的原值计算，再积分独立噪声。

由于 $\operatorname{tr}Q=0$ 而 $\operatorname{tr}(Q\bar Q)=4$，有
$$
        \langle U_c\bar z_i^2\rangle
                        =2\mathbb E_\mu\sum_e c_e m_{i,e} .          \tag{2}
$$
确实把两处颜色替换沿整圈相乘再取迹，只有同圈时有贡献，原来的圈权为二。右侧实际时间来自 $i$ 的切口，两个编号方式恰抵消接合数增加一的因子 $1/2$。$i$ 处两条新腿直接相接的项由零迹消失。

在镜像侧也作一次替换，记镜像选权为 $c'_l$，镜射资料中的弧为 $l'$。令 $\nu_h$ 为按 $\theta_h f$ 代替 $W$ 的 $\nu$，真空时仍是 $\mu$。逐圈取迹和两数乘积的上界给出
$$
 \begin{aligned}
    \langle U_c\Theta_h U_c\rangle
       &=2\int\sum_\gamma
                    \left(\sum_{e\subset\gamma}c_e\right)
                    \left(\sum_{l'\subset\gamma}c'_l\right)d\nu_h\\
       &\le 2\int\sum_\gamma\left(\sum_{e\subset\gamma}c_e\right)^2d\nu_h\\
       &\le 2C_*\,\mathbb E_\mu[\Lambda_h c^{\mathsf T}Pc] .
 \end{aligned}                                                      \tag{3}
$$
第二行用镜射对称，最后将两个镜像端的非负权都用 $C_0W$ 上控。任意带号的 $c$ 都可这样计算，因为最后被积量先逐圈平方。

对 (2) 先按 $v$ 求和，再作反射 Cauchy 即得
$$
    |\mathbb E_\mu c^{\mathsf T}m(v)|^2
        \le\frac{C_*}2\mathbb E_\mu[\Lambda_h c^{\mathsf T}Pc]
                   \sum_{ij}v_i v_j\langle z_i^2\bar z_{\theta_h j}^{\,2}\rangle.
$$
先取 $c$ 为 $m(v)$ 在 $\ker P$ 上的正交投影，截断总绝对值，得投影为零。再取 $c=\Lambda_h^{-1}P^\dagger m(v)$，限制总绝对值在有限范围内，最后单调收敛即为 (1)。

## 允许的软权

例如取左侧位置窗 $d_j\ge0$，令 $c_e=\sum_{j\in D_h} d_j T_j^e$，这里 $T_j^e$ 只计该段在 $j$ 的时间。则 (3) 的第二行至多为
$$
           2\int\sum_{\gamma\ \text{属于 }B}
                   \left(\sum_{j\in D_h}d_j T_j^\gamma\right)^2 d\nu_h.
$$
真空时此上界正是 $\sum_{jk}d_jd_k\langle z_j^2\bar z_k^2\rangle$。这是因为按 $B$ 圈独立取第一、第二实色的符号后，第一轴与第二轴的平方差的二点就是同圈时间二点；零步部分也按[零步圈分拆](../plateau/site.md#一个抽样分拆)取色。平面转动不变给复二荷二点是该差的二点的两倍。因此在二荷纪录上，取 $d_j$ 为边长 $s$ 的小盒指示除以 $s^3 b_R(R/s)^\rho$，这一代价一致有界。若一条弧在该小盒的归一化时间大于常数，此项可以按常数代价计入。尚未从这里推出没有时间下限时所有穿越弧之和的同阶上界。
