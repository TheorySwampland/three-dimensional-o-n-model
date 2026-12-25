# 少有跨越的每块都要承担一份完整的二荷方差

**研究推导，待复核。** 用[余图一访行](response.md)的全部设定。仍以 $U=F_R$ 记主磁窗，定义对称概率及边缘
$$
      \gamma(i,j)=U_i V_a(i,j)U_j/V_a(U,U),\qquad r_i=\sum_j\gamma(i,j).
$$
$V_a(i,j)$ 指实际格点单色二点。固定整数 $m\ge1$，$\epsilon>0$，考虑覆盖整个格盒的分割 $S_1,\ldots,S_m$，允许读完以后再选。记事件
$$
 A_m(\epsilon,\delta)=
 \left\{\exists(S_j):\ \min_j r(S_j)\ge\epsilon,\quad
                   \sum_{j\ne k}\gamma(S_j,S_k)\le\delta\right\}.
$$
置 $\mathcal C(w)=2\alpha^2\int w(x)G(x-y)^2w(y)\,dx\,dy$。则对任意非负 $w\in C_c^\infty(D)$、$b>0$，
$$
 \boxed{\quad\lim_{\delta\downarrow0}\limsup_R
 \Pr\left(A_m(\epsilon,\delta),\ K_a(w)<m\,\mathcal C(w)-b\right)=0 .\quad}        \tag{1}
$$
常数不随最小块质量而下降。$m=1$ 给不依赖分割的基线。

## 每块的二点型

若 (1) 失败，可沿某列 $\delta_R\to0$ 在反例事件中取确定余表及见证分割，使[一访行 (1)](response.md#结论)、$V_a(U,U)\to1$、$d_a\to0$、$l_a(U)$ 有界以及确定磁窗二点收敛均成立。这里对连续磁窗及非负光滑速率各取可数稠密集，包含常数磁窗、待证速率和证明所需的测试，逐个对角选择。所用估计都是对每个固定窗依概率成立，故可这样选。

把 $V_a(i,k)/(R^6 g_R)$ 作为 $\bar D^2$ 上的原子测度，原子放在 $(i/R,k/R)$。由确定窗收敛及常数窗的总质量界，弱收敛到 $G(x-y)\,dx\,dy$。跨块质量趋零，用 $U$ 的逐点下界。分别限制在 $S_j^2$ 再取子列，得到非负对称密度 $G_j$，
$$
       \sum_j G_j(x,y)=G(x-y),\qquad
       V_a(f\mathbf1_{S_j},h)\longrightarrow G_j(f,h).
$$
后一式对任意连续磁窗成立。按 $U$ 的上界，每个 $G_j$ 积分都至少为常数乘 $\epsilon$。

记 $f_j=f\mathbf1_{S_j}$。对 $j\ne k$，一访项有
$$
       |B_a(f_j,h_k)|\lesssim
            \sqrt{V_a(U,U)\gamma(S_j,S_k)\,l_a(U)}\to0
$$
由非负桥测度和 Cauchy。故交换端点，再用[一访行 (1)](response.md#结论)两次，有
$$
 \lim B_a(f_j,h_j)
        =\alpha G_j(wGf,h)=\alpha G_j(wGh,f) .                      \tag{2}
$$
先对稠密集中的非负窗用 (2)，再线性及一致逼近。此处必须允许另一端随分割而变。令 $f=1$，变化 $w$ 和可数稠密的 $h$，几乎处处有
$$
      (G_j h)(x)=\lambda_j(x)(Gh)(x),\qquad
              \lambda_j(x)=(G_j1)(x)/(G1)(x).
$$
故 $G_j(x,y)=\lambda_j(x)G(x-y)$ 几乎处处。对称性和 $G>0$ 迫使 $\lambda_j$ 为常数，均正且和为一。即使分割能隐藏在任意细的格点选择中，每块在连续测试上也必须复制同一磁核。

## 分别投影

沿该列，各块上复窗读数 $Z_{f_j}$ 的四阶矩由[固定配对](../../arrival/linear.md#结论)收敛到独立圆复高斯场 $\sqrt{\lambda_j}\,\mathcal Z_j(f)$ 的 Wick 矩，每个 $\mathcal Z_j$ 协方差都是 $G$。这里实色用 $\sqrt2$ 倍实际自旋，复色已除 $\sqrt2$。对固定的有限个窗，取余图平方读数
$$
                    H_j(f,h)=Z_{f_j}Z_{h_j}/\lambda_j .
$$
它们的 Gram 矩阵收敛到各个独立场的乘积读数的 Gram 矩阵。同时由 (2)，
$$
      \langle Q\,\overline{H_j(f,h)}\rangle_a
                    \to 2\alpha\int w\,Gf\,Gh .
$$
右侧正是 $\alpha:\mathcal Z_j^2:(w)$ 和 $\mathcal Z_j(f)\mathcal Z_j(h)$ 的内积。因 $G^2$ 局部可积且 $w$ 内支，前者可由后者的有限线性组合在二次均值逼近。具体用同一实光滑近似恒等核在 $x$ 周围平滑两根腿，先固定平滑半径作有限求积，后送半径趋零。两种平滑半径间协方差的平方在局部一次范数收敛到 $G^2$，这是 $G$ 的局部二次范数平移连续性。

对任意这些有限组合之和 $H$ 展开 $\langle|Q-H|^2\rangle_a\ge0$，先送格距，再令对应组合逼近 $\sum_j\alpha:\mathcal Z_j^2:(w)$。得到
$$
          \liminf K_a(w)\ \ge\
                   \sum_{j=1}^m \|\alpha:\mathcal Z_j^2:(w)\|_2^2
                  = m\,\mathcal C(w).
$$
这与选表条件矛盾。证明中只将磁读数的四阶矩传到独立场，从未假定余图的二荷场也是高斯场的函数。

## 一次平均可得的限制

设 $\mathcal K(w)=\int w(x)K(x-y)w(y)\,dx\,dy$。由两块反序 $\limsup \mathbb E K_a(w)\le\mathcal K(w)$。对 $m>1$ 和非零 $w$，把 (1) 的单块下界和多块下界合起来，
$$
      \lim_{\delta\downarrow0}\limsup_R\Pr(A_m(\epsilon,\delta))
        \le\frac{\mathcal K(w)/\mathcal C(w)-1}{m-1}.
$$
在[牛顿平台](../../plateau/selector.md)上右边为零。一般仅知 $\mathcal K\le2\mathcal C$，单次平均不能排除小概率的三块分割。下篇用[多个小窗的乘积](boxes.md)处理。
