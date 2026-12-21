# 两份小集估计把同点项的幂次提到任意接近一

**研究推导，待复核。** 采用[同点项控制](insert.md)的有限图、$D$、$A,H,B,d$ 及记号。只在本页把 $3/2<\rho<3$ 用作顶层与其下各级的比较
$$
                 b_l\lesssim (r/l)^\rho b_r,\qquad 1\le l\le r .
$$
仍有 W 且无纯接触提供的[全区间比较](../spectrum/transfer.md#普通二点与荷二的区间比较)，其指数可以较大。下文在顶层用小指数时，常数允许依赖其比较常数。

## 有限图结论

取 $0<\eta<(3-\rho)/3$、$\theta=\eta/(1-\eta)$，$p$ 为充分大的奇数，$p'=p/(p-1)$。对任何 $K\ge1$ 有
$$
 \boxed{\quad
        H\lesssim_{p,\eta}
          K^{(1-\theta)p'}A+
                   \left(K^{-\theta p'}+d^{\eta p'/4}\right)B .
    \quad}                                                         \tag{1}
$$
特别地，$H\lesssim_\eta A+A^\theta B^{1-\theta}+d^{\eta/4} B$，在 $A<B$ 时取 $K=(B/A)^{1/p'}$。现在允许任意
$$
                           0<\theta<(3-\rho)/\rho .
$$
在普通上纪录的任一固定正比例子盒上，$\rho$ 可任意接近 $3/2$，故 $\theta$ 可任意接近一。

## 两份照同一集合计时的读数

取 $h>0$，用[交错 (3)](insert.md#一个点上的系数)和该页 $p_x,L_x,l_x$。对任意 $E\subseteq D$ 置 $\delta=|E|/n$。有
$$
  \begin{aligned}
    \frac1{m_r h}\sum_{x\in E}p_x&\lesssim_\eta\delta^\eta,\\
    \frac1{\sigma^2 m_r}\int\Theta_E\,d\Pi
          &\lesssim_{p,\eta}\delta^\eta
                            A^{1-1/p}(A+H)^{1/p}.                    \tag{2}
  \end{aligned}
$$
第一行用[单弱端小集时间 (1)](../interiorbox/sparse.md)的第一式。具体令 $l=\lceil |E|^{1/3}\rceil$，在高阶 $j$ 用原来全区间比较建立该式，再以整份终点窗的实际质量归一，开 $j$ 次根。右侧至多
$$
       C_j (X_r/X_l)^{1/j} m_l/m_r
              \ \lesssim_j\ (l/r)^{3-\rho-2/j}.
$$
这里才使用顶层 $\rho$，取 $j$ 充分大。$p_x$ 的一次切口恰为该单弱端时间的两倍。第二行用[双弱端小集时间 (1)](sparse.md#小集在双弱端时间矩中的费用)与零次矩。该处亦仅在分格最后把 $m_l$ 换成 $m_r$ 时需要顶层指数，分离字上界及各子胞内的偶极仍用全区间比较。

## 按一枚弱端的读数分层

令 $R_x=p_x/(b_r h)$，则由 (2) 第一行，
$$
                \frac1n\#\{R_x\ge u\}
                         \lesssim_\eta u^{-1/(1-\eta)} .
$$
先删去 $L_x>h l_x/2$ 的点，再删去 $R_x>K$ 的点。两者之并的相对体积至多
$C(d^{1/4}+K^{-1/(1-\eta)})$。由[小集的一次矩 (2)](sparse.md#小集在双弱端时间矩中的费用)，这些点对 $H$ 的贡献至多
$$
      C\left(d^{\eta/4}+K^{-\theta}\right)
                                 B^{1-1/p}(A+H)^{1/p}.
$$
在剩下的点上，[同点交错 (3)–(6)](insert.md#一个点上的系数)给
$$
              a_x\lesssim R_x\,\sigma^{-2}\!\int\Theta_x\,d\Pi .
$$
对 $R_x\le1$ 用 (2) 第二行于整盒。对 $u<R_x\le2u$，$u$ 为一至 $K$ 之间的二进数，在同一行使用该层的体积上界。得到这层对 $H$ 的贡献至多
$$
         C u^{1-\theta} A^{1-1/p}(A+H)^{1/p}.
$$
因 $\theta<1$，求和只付 $C_\eta K^{1-\theta}$。$H>A$ 时约去 $H^{1/p}$ 后升幂，得 (1)。$H\le A$ 及 $h=0$ 直接成立。

## 回到原根

将 (1) 用在[两种终端 (3)](stop.md#首段的公共测度)，和该页一样先去掉磁窗亏损超过固定门槛的历史。于是对 $0\le F\le1$ 一致有
$$
    \boxed{\quad
      \mathcal H(F)\lesssim_\theta
        \mathcal A(F)+\mathcal A(F)^\theta
                           \mathcal B(F)^{1-\theta}+o(1).
    \quad}                                                         \tag{3}
$$
用 (1) 的 $K$ 形式先积分再平衡。特别在普通上纪录，联合[一枚固定远端 (2)](tail.md#一枚固定远端和远端窗口)及[典型时刻 (1)](mark.md#同号磁窗给出的典型时刻)，[任一初段的低尾 (1)](tail.md#固定两根的任一初段在零点无原子)中的指数提高为
$$
                 \boxed{\qquad 0<\kappa<3/p_0-1,\quad
                            3/2\le p_0\le2 .\qquad}
$$
$p_0$ 只用作连续核的径向时间尺度下界 $\Phi(r)\gtrsim r^{p_0}$ 中的幂。因此一般可取任意 $\kappa<1/2$，若 $\Phi(r)\gtrsim r^{3/2}$ 则可取任意 $\kappa<1$。结论仍然先送格距到零后送 $t$ 到零。这里把磁窗的低尾指数几乎全部传回了纯二荷的一枚固定根，但没有把四个初段当成独立变量。
