# 可见函数与有符号轴向扰动的同一个二次型

取[只隐去一个符号](sign.md)的有限图及[非负轴场](ghost.md#有实际场的单符号投影) $h$。记 $\rho$ 为 $z$ 边缘，条件均值为 $m(z)$，$K^\circ(z)$ 为条件 Ising 符号上的标记路，$M(z)=\mu(TT^{\mathsf T}\mid z)-K^\circ(z)$，$D(z)=mm^{\mathsf T}-M$。置 $\bar K=\mathbb E_\rho K^\circ$。以下均为研究推导，待复核。

## 结论

若 $h_i>0$ 于测试的可见支撑，$F$ 为光滑实函数，$v$ 是**任意有符号**实点表，则
$$
        \boxed{\quad
        \operatorname{Var}_\mu\big(F(z)+v^{\mathsf T}T\big)
            \le\mathbb E_\rho\sum_i\frac{m_i}{h_i}|\partial_i F|^2
                                     +v^{\mathsf T}\bar K v .
        \quad}                                                        \tag{1}
$$
只在有可见导数的点计算比值。特别对任意 $h\ge0$，取 $F=0$ 有
$$
       \boxed{\qquad
          0\preceq \bar K-\operatorname{Cov}_\mu(T)
                =\mathbb E_\rho D-\operatorname{Cov}_\rho(m)
                \preceq\mathbb E_\rho D .
             \qquad}                                                 \tag{2}
$$
只用条件 [Ising 矩阵界](ghost.md#定理)还少扣除 $\operatorname{Cov}_\rho(m)$。若 $L_{ij}=J_{ij}I$，各 $U_i$ 为任意实线性场，$\bar K$ 就是[全图标记核](../../continuity/real-wick.md#被标记的一条路)。并不要求全图有空轴。因而对一组张满自旋空间但在一个闭半球内的实场，可以对该半球的法向分量作矩阵序比较。

更一般地，$v=v(z)$ 也为光滑函数时有
$$
   \operatorname{Var}_\mu\big(F(z)+v(z)^{\mathsf T}T\big)
    \le\mathbb E_\rho\left[
         v^{\mathsf T}K^\circ v
              +\sum_i\frac{|m_i\partial_i F+\sum_j M_{ij}\partial_i v_j|^2}
                                  {h_i m_i}\right] .                 \tag{3}
$$
只在有导数的点要求严格正场。该处 $m_i>0$ 几乎处处。由于 $M_{ij}\le m_i m_j$，右边有限。

## 分部后的两个平方

先取所有 $h_i>0$。记 $A=F+v^{\mathsf T}m$，用[两次分部 (4)](sign.md#二分部积分)的有场形式，沿用 $g(w)$ 和 $\mathcal L\psi=H(w)-m^{\mathsf T}g(w)$，$w=\partial\psi$，$H=\sum_i h_i z_i\cdot w_i$。则
$$
 \mathbb E_\rho[A\,\mathcal L\psi]
   =\mathbb E_\rho\left[
        \sum_i w_i\cdot\left(m_i\partial_i F+\sum_j M_{ij}\partial_i v_j\right)
                                     -v^{\mathsf T}D g(w)\right].
$$
这里对 $v_j$ 使用第二次分部，留下 $M-mm^{\mathsf T}$，无需对条件磁化逐点微分。由[平方恒等式 (5)](sign.md#三平方恒等式及方差)，
$$
         \mathbb E_\rho(\mathcal L\psi)^2\ge
          \mathbb E_\rho\left[\sum_i h_i m_i|w_i|^2+g(w)^{\mathsf T}Dg(w)\right].
$$
用带两项的 Cauchy 不等式和像稠密性，得到
$$
        \operatorname{Var}_\rho A
          \le\mathbb E_\rho\left[
               v^{\mathsf T}D v+
              \sum_i\frac{|m_i\partial_i F+\sum_j M_{ij}\partial_i v_j|^2}
                                  {h_i m_i}\right].
$$
给定 $z$ 的条件方差为 $v^{\mathsf T}(K^\circ-D)v$。相加即得 (3)。允许零场的部分按有界收敛送零。全图标记核的识别可先展开隐轴。给定 $z$ 后各点的符号为 Ising，走过一点的配对按该点全部隐轴腿均匀选择。再展开可见坐标并积投影半径，补回整球面的点分母，因而一条指定的纯隐轴路径及余图正是全图配对路的展开。半径为一以下只用于绝对收敛。若 $U_i$ 是可见的线性项减非负二次型，且边矩阵在 $T$ 方向恰为 $J_{ij}$，同一识别也成立。

## 余量的变分式

取 $F(z)=\sum_i h_i\lambda_i\cdot z_i$，$v$ 为常数表，设所有 $h_i>0$。将 (1) 的右边减去左边记为 $\mathcal R$。有
$$
\begin{aligned}
 \mathcal R=\inf_{w=\partial\psi}\mathbb E_\rho\bigg[&
      \sum_i h_i m_i|w_i-\lambda_i|^2+
                 (g(w)+v)^{\mathsf T} D(g(w)+v)\\
    &+\sum_{i<j}M_{ij}
      \big[J_{ij}(|w_i|^2+|w_j|^2)-2w_i^{\mathsf T}L_{ij}w_j\big]\\
    &+\sum_{ij}M_{ij}\|\partial_i w_j\|_{\rm HS}^2
                          -\sum_i M_{ii}w_i^{\mathsf T}(\partial_i^2 U_i)w_i
                                      \bigg] .                        \tag{4}
\end{aligned}
$$
右边对光滑 $\psi$ 取下确界。事实上所列积分减去 $\mathcal R$ 恰为 $\operatorname{Var}_\rho(A-\mathcal L\psi)$。这从上面的第一次配对及完整平方恒等式直接展开得到。

当 $v=0$，可与[向量高度 (1)](../../longitudinal-zero/vector-height.md#结论)比较，这里只余下符号。允许非零 $v$ 后，同一个 $D$ 同时控制有符号的纵向读数和可见方向上的响应。例如对原点积模型，若 $Y$ 是垂直于 $T$ 的无场轴，取 $\lambda_i=f_i e_Y$，则只含 $\lambda$ 的余量等于 $\tfrac12\sum h_i h_j\mu(Y_iY_j)(f_i-f_j)^2$。式 (4) 给出了这项在余维一投影内的精确代价，但仍需处理 $D$ 项才能将其控制为中段磁化总量除以层距平方。
