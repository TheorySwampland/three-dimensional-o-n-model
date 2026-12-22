# 逐批报告的对偶不等式

**研究推导，待复核。** 在[多批旋转](../layer.md)中取固定有限连通图、零场、$N\ge3$、$f>0$。三个实色 $X,Y,Z$ 均带 $\sqrt2$，$M=X_f$，$V_0=\mathbb E M^2$，$\delta=V_0^2-\mathbb E M^4/3$。始终把
$$
   r_i=\mathbb E[X_i M\mid Y],\qquad
   Q_{ij}=\mathbb E[X_i M Z_j Z_f\mid Y],\qquad I_i=Q_{ii}
$$
定义在**全部真实横色** $Y$ 上。$B=\operatorname{diag} I_i$，$L$ 是[空间能量](../space.md#恒等式)的矩阵。它的接地导纳 $f_i r_i$ 几乎处处为正，边导纳为 $K_{ij}Q_{ij}$，$K_{ij}=J_{ij}/2$。$L,B,r$ 都只依赖 $|Y|$。取实权 $w$，记 $F_i=w_i r_iY_i$。所有有限图上可先略去零耦合的边。

## 在每一批减去不可预测的部分

第 $a$ 批观察 $Y_i$ 的精度是 $t_{ai}$，$\mathcal F_a$ 是包含本批在内的报告。令 $H_a$ 为任意随机列向量，可读真实 $Y$ 和所有报告，要求
$$
       \mathbb E[H_{ai}\mid\mathcal F_a]=0,\qquad
                     H_{ai}=0\quad\text{在 }t_{ai}=0\text{ 时}.
$$
则有
$$
   \boxed{\quad
      \frac{(\sum_i w_i\,\mathbb E I_i)^2}{N^2}
       \le\delta\ \mathbb E\left[
         (F-\textstyle\sum_a H_a)^\top L^{-1}(F-\textstyle\sum_a H_a)
                 +\sum_{ai}\frac{H_{ai}^2}{t_{ai}I_i}\right] .
                \quad}                                             \tag{1}
$$
零精度时该项取零，右边允许无穷。这允许每一批在同一份条件电网上分担不同位置和函数的预测误差。每份候选只需要满足一个均值条件。

确实用[多批估计 (1)–(2)](../layer.md#同时控制)，令相应的梯度场为 $c,b_a$。对 $\tfrac12\sum w_iY_i^2$ 作测试，由[同点旋转](../../saturation/newton/window.md#让初始矩阵多一项)，令 $\epsilon\downarrow0$ 时
$$
  -\frac1N\sum_i w_i\,\mathbb E I_i
    =\lim \mathbb E F^\top c
    =\lim\mathbb E\left[(F-\textstyle\sum H_a)^\top c+
                     \sum_a H_a^\top(c-b_a)\right].
$$
对固定截断的梯度场，$b_a$ 有界且 $\mathcal F_a$ 可测，$\mathbb E H_a^\top b_a=0$。有限剂量和二次可积时直接用 Cauchy 即得 (1)。随机无界剂量下若右边有限，可先在各项分别乘 $\mathbf1_{\{t_{ai}\le K\}}$ 再处理 $H_a^\top b_a$。所用逼近中，一份固定逼近的 $b_a$ 在本批最大剂量超过它的截断时已经取零，故该项没有可积性问题。以下只使用有界确定剂量。

## 先给出振幅以后的矩阵估计

在固定点集 $D$ 上持续以单位速率观察
$dO_i=Y_i\,dt+dW_i$，各点噪声相互独立，$w$ 支于 $D$。只在本节的**估计**里先给出全图振幅 $a=|Y|$，记
$$
   S_{ij}=\mathbb E[Y_iY_j\mid a],\qquad
         C(t)_{ij}=\operatorname{Cov}(Y_i,Y_j\mid a,O(t))
                      \qquad (i,j\in D).
$$
记 $A=\operatorname{diag}_{D}(w_i r_i)$。$B_D$ 在全图只保留 $D$ 内的对角元，其余置零。在 $D$ 上设
$$
   K(t)=A[(L+tB_D)^{-1}]_{DD} A,\qquad
          Z(t)=\mathbb E[C(t)^2\mid a] .
$$
平方是矩阵乘法。则
$$
       \boxed{\quad
           \frac{(\sum_D w_i\,\mathbb E I_i)^2}{N^2}
           \le\delta\ \mathbb E
                   \int_0^\infty\operatorname{tr}(K(t) Z(t))\,dt .
                 \quad}                                             \tag{2}
$$
在相同输入下它至多付[原条件电网](../edge.md#只检验振幅和一张有限电网)的费用。因为 $K(t)\preceq K(0)$，而 $\int_0^\infty Z(t)\,dt=S$。

取确定分割 $0=t_0<\cdots<t_k$，每批的增量精度 $s_b=t_b-t_{b-1}$，令 $\mathcal H_b$ 由全部 $a$ 和前 $b$ 批报告生成。最后另置 $\mathcal H_{k+1}$，加上整个 $Y$。在[多批估计](../layer.md#同时控制)给的 $c$ 上写各鞅差
$$
          c_b=\mathbb E[c\mid\mathcal H_b]-
                           \mathbb E[c\mid\mathcal H_{b-1}]
                                   \qquad (1\le b\le k+1).
$$
$L,B_D$ 在 $\mathcal H_0$ 上可测。空间能量可分别支付各 $c_b$，第 $l$ 批的 $s_l\|c-b_l\|_{B_D}^2$ 还可支付 $b>l$ 的相应分量，因为 $b_l$ 在 $\mathcal H_l$ 上可测。于是
$$
      \sum_b\mathbb E\,c_b^\top (L+t_{b-1}B_D)c_b\le \delta+\epsilon .
$$
令 $m_b$ 为 $\mathbb E[Y_D\mid\mathcal H_b]$，$m_0=0$。与 $F$ 配对时，第 $b$ 份正好测 $A(m_b-m_{b-1})$，在 $D$ 外补零。Cauchy 后再令 $\epsilon\downarrow0$，(2) 的积分暂换为
$\sum_b \mathbb E[(m_b-m_{b-1})^\top K(t_{b-1})(m_b-m_{b-1})\mid a]$。
这里的 $c$ 可随分割改变，求和的右侧只用原图及报告。

给定 $a$，$m(t)$ 是条件 Ising 图的报告均值，创新系数恰为 $C(t)$，而给定全部连续历史与只给定端值的均值相同。于是上式的和逐项是 $Z(t)$ 在相应时段与 $K(t_{b-1})$ 的迹积分，最后一段延到无穷，因 $O(t)/t\to Y_D$。取网格趋零、终时趋无穷。给定 $a$ 后的总上界为 $\operatorname{tr}(K(0)S)$，均值有限，由接地导纳可用 $\sum_i w_i^2 r_i a_i^2/f_i$ 控制。这就证明 (2)。
