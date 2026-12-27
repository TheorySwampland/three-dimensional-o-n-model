# 未归一的调和入口在整个保球群上的低次矩

**研究推导，待复核。** 取[驻定选取](station.md#结论)中真壁端值为零的极小系，固定一枚三次物理底荷。写 $h^\omega=Y_\infty^\omega$ 为[无限占据的物理调和投影](profile.md#可能的损失仅由调和部分造成)。本页用到[正原格壁的径向向量 (2)](../pairball/shell.md#结论)和[有限带相消 (4)](../pulse/subunit.md#一次有限秩消项可反复使用)。$h^\omega$ 允许为零，**不要求** $\int v h^\omega dq$ 有限。

## 结论

在 $L^2(q)$ 中记正底态为 $v$，$d\mu=v^2dq$，$L_a$ 表长度乘 $a$ 的伸缩，$C$ 为反演后的时间能量。沿用保球群 $\mathsf G$ 的正酉 $U_g$。对 $a>0$ 置
$$
                \xi_a^\omega=e^{-C}L_{1/a}h^\omega,\qquad
                F_{g,a}^\omega=U_g\xi_a^\omega/v .
$$
这里没有在 $a$ 上乘任何幂，所有正算子对非负函数按单调延拓。对任一 $0<p<1$，
$$
             \boxed{\quad
             \sup_{\omega\in\mathcal X,\ a>0,\ g\in\mathsf G}
                 \int (F_{g,a}^\omega)^p\,d\mu<\infty .
                    \quad}                                          \tag{1}
$$
特别每个 $\xi_a^\omega$ 几乎处处有限。设 $P_l=e^{3l}v^{-1}e^{-lD}v$ 为径向正底变换。则
$$
              P_l F_{1,a}^\omega=e^{3l}F_{1,a e^{-l}}^\omega,
                \qquad F_{1,2a}^\omega=F_{1,a}^{\vartheta\omega}.
                                                                    \tag{2}
$$
群参数的 $1$ 为恒等元。下文用加倍式保持任意移动球心时常数一致。

## 在任意物理半径读取一份正近似

取[真壁径向坐标 (6)](station.md#固定壁径向坐标的连续性)的 $\varphi,B,W_s^\varphi$ 及 $s=2^j$。下文省略 $\omega$，记
$$
           c_j=\lim_\omega\mu_s[\varphi(t/G_s)]\ge1/2,\qquad
           x_j=c_j^{-1}(Bs)^3 x_{Bs}(W_s^\varphi).
$$
由[子事件的正性](../pairball/shell.md#结论)及最低系数，有 $0\le x_j\le2v$，$E_3 x_j=v$。在距离 $\rho\ge Bs$ 的面上，$W_s^\varphi$ 的真预测向量满足
$$
   \eta_\rho(W_s^\varphi)
             = c_j\rho^{-3}L_{2\rho}e^{-C}
                                  (Bs/\rho)^{D-3}x_j\ge0 .
$$
用[固定镜面上的上界 (3)](../pulse/subunit.md#所需的换单位数据)，其与 $h$ 的配对至多 $K_0 s^{-3}$。这一上界直接由原格 $tE W_s^\varphi=s^{-3}\mu_s((t/G_s)\varphi(t/G_s))$ 及 $h\le Y_0$ 得到，常数 $K_0$ 为阈值支撑的上界。$\rho$ 不必固定为一。由正算子的对偶性得
$$
             \int \xi_{2\rho}(Bs/\rho)^{D-3}x_j\,dq
                                      \le2 K_0(\rho/s)^3 .          \tag{3}
$$
使用该式时，两因子都非负。特别不能在撤掉 $e^{-C}$ 后只凭原格预测为正，所需正性来自球图中的 $x_j$ 本身。

给定任意正整数 $m$。用[有限秩相消](../pulse/subunit.md#一次有限秩消项可反复使用)的共同有限指标集，取 $s_j=2^{j-n}$ 和相应系数 $d_j$，$n\to\infty$。令
$$
             b_{\rho,n}=\sum_j d_j(Bs_j/\rho)^{D-3}x_{j-n} .
$$
将原有限带等式再乘 $\rho^{3-D}$，仍得 $D<3+m$ 部分恰为 $v$。高层按谱界，系数绝对和至多 $C_m$，故在任何预给的 $\rho$ 紧段上，$n$ 充分大时
$$
        \|b_{\rho,n}-v\|_2\le C_m 2^{-mn},\qquad
             \int\xi_{2\rho}|b_{\rho,n}|\,dq\le C_m 2^{3n}.         \tag{4}
$$
第二式先将绝对值移入有限和，再逐项用 (3)。本页常数可依赖所取紧段及整个极小系。

## 移动正底态的球心

设 $|z|+r<1$，$r>0$，用 $J_{z,r}$ 表严格子球的仿射算子，则
$$
                    J_{z,r}^*\xi_a=\xi_{ar} .                       \tag{5}
$$
这是[子球等式 (3)](../pairball/affine.md#结论)的伴随作用。先用非负二阶截幅，再按正算子换序，利用 $h$ 的正热调和性及水平平移不变性，即可把 $J_{z,r}^*e^{-C}L_{1/a}h$ 换成 $e^{-C}L_{1/(ar)}h$。不需用正底矩归一。取 $z=0$ 给出 (2) 首式，次式按[最终单位的加倍 (5)](station.md#真实截幅的加倍式)。

设 $g\in\mathsf G$，$z=g^{-1}0$，取 $r=(1-|z|)/2$。此时 $(1-|z|^2)/r\le4$。由[底点协变性 (2)](weight.md#积分与保测变换)，
$$
                   U_g^* v=(1-|z|^2)^3 r^{-3} J_{z,r}v .
$$
取整数 $l$ 及 $\rho\in[1,2)$ 使 $ar=2^l(2\rho)$，则 $\xi_{ar}^\omega=\xi_{2\rho}^{\vartheta^l\omega}$。在 (4) 里选用样本 $\vartheta^l\omega$ 的近似，令
$$
            w_{a,g,n}=(1-|z|^2)^3 r^{-3} U_g J_{z,r} b_{\rho,n}^{\vartheta^l\omega}.
$$
由保正性、二阶有界性、(4)–(5) 得
$$
      \|w_{a,g,n}-v\|_2\le C_m 2^{-mn},\qquad
             \int (U_g\xi_a)|w_{a,g,n}|\,dq\le C_m 2^{3n}.          \tag{6}
$$
这里 $J_{z,r}$ 为二阶收缩，而 (4) 只用到 $\rho\in[1,2)$，故两项对 $g,a,\omega$ 均一致。

最后取 $A\ge1$。$\{|w_{a,g,n}|<v/2\}$ 的 $\mu$ 概率由首项至多 $C_m2^{-2mn}$，余下处的 $F_{g,a}>A$ 用第二项给出 $C_m 2^{3n}/A$。取 $2^n$ 与 $A^{1/(2m+3)}$ 可比，得到
$$
         \sup_{\omega,a,g}\mu\{F_{g,a}^\omega>A\}
                          \le C_m A^{-2m/(2m+3)} .
$$
$m$ 任意，故有 (1)。此处未从一族低次矩推断一次矩或各阶的共同常数。
