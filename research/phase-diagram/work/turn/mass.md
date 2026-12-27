# 用记录的平移补齐噪声项

研究推导，待复核。在[一根强轴的开路矩阵](slot.md)中，设各 $|u_i|\le1$。对有记录的点取
$$
        0\le k_i\le h_i\sigma_i^2,\qquad
        b_i=m_i+k_i,\qquad
        B_{ij}=M_{ij}+k_i m_j+k_j m_i+k_i k_j .
$$
无记录处取 $k_i=0$。则[原式 (1)](slot.md)右边的 $m$ 可换成 $b$，左边同时把 $M$ 换成 $B$。更强地有
$$
 \boxed{\qquad
    \rho\sum_{ij} D_i D_j(\rho B_{ij})
       +\rho^2\sum_i w_i^2 k_i^2/\sigma_i^2
                 \le \left(\sum_i D_i(\rho b_i)\right)^2 .
       \qquad}                                                        \tag{1}
$$
最后的平方项在无记录处取零。这里对 $D_i$ 内的系数仍只作逐点代入，不微分它们。

## 改动零点试验

在[零点试验](slot.md#零点的试验)中，将第二项改为
$$
                 r_i+\epsilon w_i(T_i+s k_i).
$$
求 $s$ 导数时，每处额外贡献常数、线性场及二阶常数。一次导数中的线性方向现在是
$$
       h_i e_T+\epsilon w_i k_i \sigma_i^{-2}
                            (u_i-\epsilon w_i e_T),
$$
长度平方至多
$$
 h_i^2+\epsilon^2 w_i^2 k_i\sigma_i^{-2}
          [-2h_i+k_i\sigma_i^{-2}(1+\epsilon^2w_i^2)]\le h_i^2
$$
于充分小 $\epsilon$。故实高斯比较中仍可使用原来的 $h$ 作上盖。一次常数不影响对数二阶导数，二阶常数恰为 $-\epsilon^2\sum_i w_i^2 k_i^2/\sigma_i^2$。于是原 (4) 在左侧增加 $\epsilon^2 Z_\epsilon^2\sum_i w_i^2 k_i^2/\sigma_i^2$ 仍成立。

记 $c=\sum_i w_i^2 k_i^2/\sigma_i^2$。在 Taylor 表示下新增的平移为 $e^{\epsilon s\sum w_i k_i\partial_{r_i}}$，故 (5) 的 $D$ 改为 $D'=\sum_i w_i\partial_{r_i}(H_i+k_i)$，其余不变。原 (3) 左边多出 $c f_I^2$。只需对形式变量 $b$ 改用
$$
           f_I+bD'f_I+\tfrac12 b^2\big((D')^2+c\big)f_I .
$$
三个系数满足原删槽递推，齐次化照用。最后一次算子恢复时，加上常数 $d^{\mathsf T}C h/2+\sum_i d_i k_i$，便得到 (1)。

## 记录上的平方

只取有记录的变量，记
$$
     \mathcal L\psi=-\rho^{-1}\sum_i\partial_i(\rho b_i\partial_i\psi),
           \qquad \partial_i=\partial_{r_i}.
$$
对紧支光滑 $\psi$，有
$$
   E(\mathcal L\psi)^2\ge E\sum_{ij}B_{ij}(\partial_i\partial_j\psi)^2
                 +E\sum_i (k_i^2/\sigma_i^2)(\partial_i\psi)^2 .       \tag{2}
$$
在 (1) 代 $w_i=\partial_i\psi,\ d_i=\partial_i w_i$。左边第一项除以 $\rho$ 后积分，关于 $q=\rho B_{ij}$ 的四项为
$$
   \int [w_i w_j\partial_{ij} q+
       (\partial_i w_i)w_j\partial_j q+
       w_i(\partial_j w_j)\partial_i q+
       (\partial_i w_i)(\partial_j w_j)q ] .
$$
将导数全部移到 $w$ 后只余 $\int q (\partial_j w_i)(\partial_i w_j)$，包括 $i=j$。得 (2)。实配对给 $M_{ij},m_i\ge0$，故每项可单留。

$\mathcal L$ 在 $L^2(\rho)$ 的零均值空间像稠密。各 $m_i$ 光滑有界，在每个紧集上有正下界，因给定绝对值后的符号场为正。若与像正交，局部椭圆正则性使其为光滑弱解。以自身乘半径 $R$ 的截断平方试验，有界的 $b_i$ 使内球梯度能量至多为 $C R^{-2}$ 乘全空间平方范数。送 $R\to\infty$ 即为常数。整个证明只在固定有限图上使用稠密性。
