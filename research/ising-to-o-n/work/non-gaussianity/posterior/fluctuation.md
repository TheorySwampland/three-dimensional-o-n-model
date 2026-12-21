# 平方泡图发散时的抽样对数似然涨落

沿用[随机子图](subgraph.md)的 $S,W,C,B,P_S,Q_S$，以 $m_S$ 表示抽中点上的独立均匀角度。固定抽中概率上界 $T/X_R$，令
$$
                   V_R=\operatorname{tr} C^2
                       =\sum_{i,j}p_i p_j G_{ij}^2 .
$$
假设该文所有前提，并且 $V_R\to\infty$。例如，在 $Q_R$ 上用常数概率 $\lambda/X_R$，$\lambda>0$ 固定，则
$V_R\asymp\lambda^2 R^3\mathcal B_R/X_R^2$。这是对位移计数，内立方体位移至少有常数倍的 $R^3$ 种实现，外侧放大一倍的壳由滑动红外和 $\mathcal B_R\gtrsim X_R^2/R^3$ 支付。

## 结论

给定抽中集合，在真实临界边缘 $P_S$ 下，
$$
 \boxed{\quad
       \frac{\log(dP_S/dm_S)-V_R/2}{\sqrt{V_R}}
                        \ \Longrightarrow\ \mathcal N(0,1).
       \quad}                                                       \tag{1}
$$
收敛对 $S$ 依概率成立，即每个固定有界连续测试的条件期望依概率收敛。因而 $\|P_S-m_S\|_{\rm TV}\to1$ 依概率成立，总变差取事件差的上确界。可直接用二次式 $z^* W z>V_R/2$ 检验，无须知道真实密度。

## 从单位模到复高斯的双边比较

对任一有限 Hermitian 零对角矩阵 $W$，$\|W\|\le\rho<1$，记 $w_i$ 为第 $i$ 列，$Z(W)$ 为 $e^{z^*Wz}$ 在独立均匀角度下的积分。有
$$
        0\le1-Z(W)\det(I-W)\le C_\rho \sum_i\|w_i\|_2^4 .             \tag{2}
$$
逐点把角度换成标准圆复高斯。固定其余坐标时该点的积分由 $I_0(2|\eta|)$ 变成 $e^{|\eta|^2}$，$\eta=w_i^* z$ 与本站取值无关。两者之差至多 $C|\eta|^4 e^{|\eta|^2}$，由幂级数或在 $|\eta|\ge1$ 用粗界。故一步损失至多为换完本站后的混合律上 $C|\eta|^4 e^{z^*Wz}$ 的积分。

若 $w_i\ne0$，取 $s=(1-\rho)/(2\|w_i\|^2)$，用 $|\eta|^4\le C s^{-2}e^{s|\eta|^2}$，所得矩阵 $W+s w_iw_i^*$ 仍有范数小于一，且对角非负。可继续把其余圆周自旋换成高斯来上界积分。事实上若单点对角为 $0\le a<1$，则
$$
       e^a I_0(2|\eta|)
          \le(1-a)^{-1}\exp(|\eta|^2/(1-a)),
$$
右侧为该点的高斯积分。最后用行列式引理，
$$
    \det(I-W-s w_iw_i^*)\ge \tfrac12\det(I-W).
$$
对零列损失为零。求和即得 (2)。

## 对数似然

随机 $W$ 可按[迹估计 (3)](subgraph.md)取 $\rho<1$ 使 $\|W\|\le\rho$ 的概率趋一。并且
$$
   \mathbb E_S\sum_i\|w_i\|_2^4
     \le\sum_{i,j}p_i p_j |(K_1)_{ij}|^4
                  +\sum_i p_i\Big(\sum_j p_j |(K_1)_{ij}|^2\Big)^2
     =o(1)
$$
由[行和 (4)](likelihood.md)得到。故对 $q$ 在 $1$ 的充分小固定邻域，$\log Z(qW)=-\log\det(I-qW)+o_{\mathbb P}(1)$ 一致成立。又有
$$
       \operatorname{tr} W^2=V_R+O_{\mathbb P}(1),\quad
       \operatorname{tr} W^3=O_{\mathbb P}(1),\quad
       \operatorname{tr} W^4=O_{\mathbb P}(1).
$$
确实，$B=C(I+C)^{-1}$，$\operatorname{tr} C^3$ 一致有界，由此 $\operatorname{tr}(C^2-B^2)=O(1)$。

在 $Q_S$ 下，$z^* W z$ 的矩母函数为 $Z((1+s)W)/Z(W)$。给定 $u\in\mathbb R$，置 $s=u/\sqrt{V_R}$。将两份行列式对数展开，对二次项取差，三次项差为 $o_{\mathbb P}(1)$，四次及以上的差由四次迹与几何级数控制为 $O_{\mathbb P}(|s|)$。因此
$$
       \log\mathbb E_{Q_S}\exp\!\left(
            u\frac{z^*Wz-V_R}{\sqrt{V_R}}\right)
                               \to u^2/2
$$
依概率成立。任意子列再取子列使范数、行四次和及归一迹误差的所需界几乎处处成立，就可用矩母函数收敛得到条件弱收敛。由[随机子图 (2)](subgraph.md)传给 $P_S$。最后 [顺序似然 (1)](likelihood.md)的 $c_R=V_R/2+O(1)$，因 $x^2/2-(\log(1+x)-x/(1+x))=O_\rho(x^3)$ 在 $C$ 的谱区间成立。余项在联合律的 $L^1$ 中趋零，故在给定集合后依概率也可忽略。这就证明 (1)。检验式在 $P_S$ 下以趋一概率通过，而在 $m_S$ 下其二次读数均值为零、方差为 $\operatorname{tr}W^2$，由 Chebyshev 即得结论。
