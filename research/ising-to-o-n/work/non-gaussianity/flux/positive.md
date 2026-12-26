# 隐轴加常数后的正整数割

**研究推导，待复核。** 三维最近邻零场球面铁磁，固定有限 $N\ge3$。用[定荷能量](../../continuity/density-energy.md)的实转移 $K$，有限周期正方截面面积 $A$，单位首向量 $\psi_0>0,\psi_q$，$E_q=\log(\lambda_0/\lambda_q)$，$W$ 表层内作用。$X,Y$ 为旋转平面，另取一根 $Z$ 轴，写自旋为 $(V,Z)$。以下记录可以直接给定**全部真自旋**后独立生成，且每个点的整数只加一即可取得差分估计。

## 给定真自旋的记录

取 $-1\le t\le0,\ 0\le s\le1$，令
$$
        a=\sqrt\beta e^{-t},\quad b=\sqrt\beta e^t,\qquad
                     C=2,\quad D=2+s .
$$
在平稳真空柱上，对零层和第一层的每对同址自旋，用撇号表后者，独立抽取
$$
     y_i=aV_i+bV_i'+\xi_i,\qquad
     k_i\sim\operatorname{Poisson}(\lambda_i),\qquad
     \lambda_i=\beta(C+Z_i)(D+Z_i') .
$$
$\xi_i$ 为标准正态。记 $d\rho$ 为标准高斯概率乘计数测度，$(y,k)$ 的密度记为 $p$。令
$$
 \begin{aligned}
  m&=\mathbb E\left[(\psi_q/\psi_0)(V,Z)\mid y,k\right],
      & H&=\int |m|^2 p\,d\rho,\qquad u=m/\sqrt H ,\\
  d&=\int |\nabla_y u|^2 p\,d\rho,
      & b_*&=\int \sum_i|\Delta_i u|^2 p\,d\rho,\qquad
                \Delta_i u(k)=u(k+\delta_i)-u(k).
 \end{aligned}
$$
$d,b_*$ 对原截面全部点求和。则 $u$ 在 $y$ 的共同旋转下仍有荷 $q$，并且
$$
  \boxed{\qquad e^{-2E_q}\le H\le1,\qquad
       \int_{-1}^0 d\,dt\le E_q,\qquad
             \int_0^1 b_*\,ds\le 2E_q/\beta .\qquad}                \tag{1}
$$
特别可在同一对 $s,t$ 取到 $d+b_*\le (1+2/\beta) E_q$。不需要另外移动水平边，也没有总奇偶的支撑限制。

## 两参数的半积分

用 $d\sigma$ 表层球面先验，$j=0,q$。置
$$
 \begin{aligned}
    L_j&=\int \psi_j e^{W/2}
       \prod_i \frac{[\sqrt\beta(C+Z_i)]^{k_i}}{\sqrt{k_i!}}\,
       e^{a y_i\cdot V_i-a^2|V_i|^2/2-\beta D(C+Z_i)}\,d\sigma,\\
    R_j&=\int \psi_j e^{W/2}
       \prod_i \frac{[\sqrt\beta(D+Z_i')]^{k_i}}{\sqrt{k_i!}}\,
       e^{b y_i\cdot V_i'-b^2|V_i'|^2/2-\beta C Z_i'}\,d\sigma' .
 \end{aligned}
$$
因为 $\beta Z_i Z_i'-\lambda_i=-\beta D(C+Z_i)-\beta C Z_i'$，这两列因子的积就是原转移附上观测的密度。因而
$$
    p=L_0 R_0/\lambda_0,\qquad m=L_q/L_0,\qquad
           \int \overline{L_q}R_q\,d\rho=\lambda_q .
$$
$m,R_q/R_0$ 是两端各自的预测，在 $p$ 下二阶矩均至多一。其内积为 $e^{-E_q}$，故得 (1) 中 $H$ 的界。固定 $s$，两半仍分别按正反两种 Mehler 方程演化，按[整色割](../nullcone/kinetic.md#整步的梯度恒等式)有 $-\partial_t\log H=2d$。

对 $s$ 用单点移位。令
$$
            (M f)(k)=\sum_i\sqrt{k_i+1} f(k+\delta_i).
$$
$M^*$ 对计数测度取伴随。直接微分得
$$
       \partial_s L_j=-\sqrt\beta M L_j,\qquad
                         \partial_s R_j=\sqrt\beta M^*R_j .
$$
把 $H=\lambda_0^{-1}\int R_0 |L_q|^2/L_0\,d\rho$ 微分，第一因子的贡献把 $|m(k+\delta_i)|^2$ 送回 $k$，后两因子合为
$|m(k)|^2-2\operatorname{Re}\overline{m(k)}m(k+\delta_i)$。故
$$
   \partial_s\log H
     =\int\sum_i \sqrt{\beta(k_i+1)}
            \frac{L_0(y,k+\delta_i)}{L_0(y,k)}
                   |\Delta_i u|^2 p\,d\rho
     =\int\sum_i\beta\mathbb E[C+Z_i\mid y,k]
                   |\Delta_i u|^2 p\,d\rho .
$$
权在 $[\beta,3\beta]$ 中。固定截面下，$m$ 一致有界，其关于 $y$ 的任意固定阶导数也有界，可用条件矩展开。$s$ 微分只多至多线性增长的计数，$t$ 微分只多至多线性增长的 $|y|$，各参数下密度由共同的移位高斯尾和有界参数 Poisson 尾支配。故各微分和求和分部合法。积分给出 (1)。

## 局部资料的荷态改权

设 $m_*=0$，截面边长 $L$ 为偶数，$\mathbb P$ 为整柱连同记录的联合律，$\nu=|u|^2\mathbb P$。$0<\tau=E_q/A+1/L\le1$。存在固定 $\epsilon>0$，对包含这对层的任意连续 $m_0$ 层，按 $\nu,\mathbb P$ 各取一份整表，可耦合使
$$
     \frac1A\mathbb E\big[
      \#\{\text{真自旋不同的位置}\}
            +\#\{\text{记录不同的位置}\}\big]
                   \le C_1 m_0 \tau^\epsilon .                     \tag{2}
$$
确实，$|u|^2\le e^{2E_q}\mathbb E[|\psi_q/\psi_0|^2\mid y,k]$，用[割上改权的回拉](../nullcone/bias.md#割上改权的回拉)原证，得到 $D(\nu\Vert\mathbb P)\lesssim A\tau^\eta$，其中 $\eta>0$ 如该处。再用[固定层的不等点数耦合](../nullcone/local.md#在荷态下读一组固定的真自旋层)。给定真自旋后，恢复独立记录一步用的仅为条件熵链式公式、逐点最大耦合和 Pinsker。这里高斯与 Poisson 合作一点的条件核即可。所有常数在 $s,t$ 上一致。
