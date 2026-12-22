# 下一点的横向二阶响应只能沿一根向量大幅改变

**研究推导，待复核。** 用[整点三角方程](vector.md)的图，度数与边强有固定上界。$k=N-2$，$Y_i$ 为 $k$ 维。对已读前缀 $A$ 和任意 $i\notin A$，所有帽号用给定 $Y_A$ 的后验。定义
$$
 \begin{aligned}
      R_i&=\widehat r_i,&
      J_i&=\widehat I_i,& U_i&=\widehat{r_iY_i},\\
      R_i b_i&=\widehat{(m_A-V_0)Y_i},&
      H_i&=\widehat{(m_A-V_0)Y_iY_i^\top}.
 \end{aligned}
$$
在 $i$ 读出前，这些 $R_i,J_i,U_i,R_i b_i,H_i$ 都是鞅。具体地，
$$
       R_i b_i=\widehat{r_i c_i},\qquad
       H_i=\widehat{r_i(c_iY_i^\top+Y_i c_i^\top)} .                 \tag{1}
$$
确实在[散度式 (2)](vector.md#光滑三角场)对尚未读的变量分部积分，只有该点有贡献。先在光滑逼近上计算，再用所引文的二阶收敛。特别地，
$$
      \mathbb E H_i=-\frac2N\,\mathbb E I_i\,\mathbf1_k
$$
由[同点旋转](../../saturation/newton/window.md#让初始矩阵多一项)及横色之间的对称性。

## 结论

下式对每个 $i$ 取**即将读取该点**的前缀，$\Delta_i=H_i-b_i U_i^\top-U_i b_i^\top$。有
$$
    \boxed{\qquad
      \mathbb E\left[
          \mathcal E(b)+
           \sum_i\left(\frac{I_i}{q_i}|c_i-b_i|^2
                        +\frac{J_i}{R_i^2}\|\Delta_i\|_{\rm HS}^2\right)
                 \right]\le C\delta .
           \qquad}                                                 \tag{2}
$$
当 $k\ge2$，不用知道 $b_i$ 也可检验。任取报告前缀可测的对称矩阵 $P_i$，满足 $P_i U_i=0$，则
$$
     \mathbb E\sum_i
          \frac{J_i}{R_i^2}\frac{|\operatorname{tr}(P_i H_i)|^2}
                                        {\|P_i\|_{\rm HS}^2}
                    \le C\delta .
$$
$P_i=0$ 时读零。特别是垂直于 $U_i$ 的整个子空间上的二次型受控，哪怕 $U_i$ 很大。相同估计还适用于 $H_i$ 到至多各一个正、负本征值的对称矩阵集合的平方距离。所用范数仍是 Hilbert–Schmidt 范数，因 $b U^\top+U b^\top$ 自身属于这个集合。

## 证明

给定过去，点 $i$ 在按 $r_i$、$I_i$ 偏置的两种未归一律中，横向向量 $y$ 的密度分别与
$$
                R_i q(y),\qquad J_i q(y)^2
$$
双向可比，常数一致。用[单点两个幂次](before.md#单点权的两个幂次)的同一符号展开。给定其它点的全部横向变量，横色作用只给有界密度比。剩余角图有两根轴，故独立球面投影的横向边缘相对球内体积恒定。$X$ 和 $Z$ 两根符号均可按该处的一根外腿证明，恰好分别给一份、两份 $q$。

令 $h_{q}$ 为 $h$ 对 $q(y)\,dy$ 的均值。使用单球不等式
$$
       \int q\,|h-h_q|^2\lesssim_k
                           \int q^2|\nabla h|^2 .                    \tag{3}
$$
确实先以半径一的内球均值为常数。在内球上用通常的 Poincaré 不等式。对外壳每个半径方向，将 $h$ 沿半径与 $u\in[1/2,1]$ 处的值比较。积分径向导数后作 Cauchy，另一因子 $\int_u^{|y|}q(t)^{-2}dt\lesssim1/q(|y|)$，正好被左侧权吸收。对 $u$ 和方向平均即可。由上述可比性，常数也可取 $r_i$ 偏置后的均值 $b_i$。先在光滑逼近上使用 (3)，以所引文的极限再用 Fatou，即得
$$
       \widehat{I_i |c_i-b_i|^2/q_i}
              + (J_i/R_i)\widehat{r_i|c_i-b_i|^2}
             \lesssim \widehat{I_i\|D_i c_i\|_{\rm HS}^2}.
$$
由 (1) 和 $|Y_i|\le\sqrt2$，
$\|\Delta_i\|_{\rm HS}^2\le8R_i\widehat{r_i|c_i-b_i|^2}$。空间能量差仍用[移动标签 (5)](../binary.md#只读一个线性位)估计，因为这里剩余图是圆周。代回[整点平方 (1)](vector.md#结论)即得 (2)。

## 必须产生无迹响应

取 $k\ge2$，记 $H_i^0=H_i-\mathbf1_k\operatorname{tr}(H_i)/k$。在任意确定点集 $D$ 上，
$$
    \boxed{\qquad
      \sum_D \mathbb E I_i\lesssim
           \sum_D\mathbb E\|H_i^0\|_{\rm HS}
              +\left(\delta\sum_D\mathbb E[R_i^2/J_i]\right)^{1/2}.
           \qquad}                                                 \tag{4}
$$
事实上取一个垂直于 $U_i$ 的单位向量，在该方向上 $\operatorname{tr}H_i/k$ 的绝对值至多 $\|H_i^0\|_{\rm HS}+\|\Delta_i\|_{\rm HS}$。求和取均值后使用 (2)。例如在[大窗](start.md#结论)及 W 下，若 $\sum_D\mathbb E[R_i^2/J_i]=O((n b_R)^2)$，则在实际读取以前，各点的横色二阶响应必须从最初的纯标量产生总量至少 $c n b_R$ 的无迹部分。这里不假设这一逆矩有界，也未由无迹增量推得矛盾。
