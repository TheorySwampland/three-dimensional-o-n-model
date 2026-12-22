# 按当前线性方差分配精度，控制全部后验函数

**研究推导，待复核。** 对[自适应报告](../symmetric/adaptive.md)改用一份只依赖单个线性量的速率。后验协方差的正性使整个报告通道都有最大相关上界，给定纵向场后亦如此。同时有接近上界的精确余项。下页把它用于[平衡场](split.md)。

## 一次分配

有限图，当前信号 $q_i$ 有界，所有逐点正权倾斜下的协方差矩阵均逐项非负。例如取三、四分量的两块振幅减去第一块维数比例，两块各至多二维，允许两块都有非负纵向场。只观察 $i\in I$，固定 $w_i>0$，令 $H=\sum_i w_i q_i$，$r_i>0$，$\sum_i w_i^2/r_i=1$。取 $\delta>0$，报告时间用 $s$ 表示，
$$
 \begin{gathered}
         dO_i=\lambda_i q_i\,ds+\sqrt{\lambda_i}\,dW_i^0,\qquad
            C_{ij}=\operatorname{Cov}_s(q_i,q_j),\\
         v_i=(Cw)_i+\delta w_i/r_i,\qquad
                \lambda_i=w_i/v_i .
 \end{gathered}                                                       \tag{1}
$$
$W^0$ 是独立标准布朗运动。下标 $s$ 表给定全部已读历史，帽表同一后验均值。$\lambda_i$ 取可预测版本，在有限图上分母有固定正下界且 $\lambda_i\le r_i/\delta$。似然是逐点正权的乘积，存在性及创新表示用[自适应报告 (1)](../symmetric/adaptive.md#振幅和旋转)。特别 $\sum_i w_i^2/\lambda_i=\operatorname{Var}_s H+\delta$。

对任意平方可积标量 $P$，它可以读原图所有资料，只要求给定 $q$ 后与报告独立。记
$$
 \begin{gathered}
       c_i^P=\operatorname{Cov}_s(P,q_i),\qquad
        u_i=c_i^P/v_i,\qquad H_u=\sum_i w_i u_i q_i,\\
       d_s(P)=\operatorname{Var}_s P-\sum_i\lambda_i(c_i^P)^2 .
 \end{gathered}
$$
在每份后验上都有
$$
 \boxed{\begin{aligned}
       d_s(P)={}&\operatorname{Var}_s(P-H_u)
                 +\tfrac12\sum_{ij}w_iw_j C_{ij}(u_i-u_j)^2
                 +\delta\sum_i (w_i^2/r_i)u_i^2
                    \ \ge0,\\
       &0\le d_s(H)\le\delta .
       \end{aligned}}                                                \tag{2}
$$
展开平方且用 $v_i u_i=c_i^P$ 即得首式。对 $H$，余项直接为 $\sum_i w_i(Cw)_i(1-(Cw)_i/v_i)\le\delta$。$d_s$ 是正半定二次型，随历史更新。第一行也说明
$\operatorname{Var}_s(H_b)\le\sum_i w_i v_i b_i^2$ 对任意给定历史后才选的系数 $b$ 成立。

## 全部函数的小时间上界

对任意确定时刻 $T$，
$$
 \boxed{\quad
   \operatorname{Var}\widehat P_T
       =(1-e^{-T})\operatorname{Var} P
                -\int_0^T e^{-(T-s)}\mathbb E d_s(P)\,ds .
          \quad}                                                      \tag{3}
$$
确实按创新表示，$\widehat P$ 鞅的平方变差率为
$\sum_i\lambda_i(c_i^P)^2=\operatorname{Var}_s P-d_s(P)$。取期望，利用全方差公式，解一阶常微分方程即得 (3)。故从原图全部资料到整个报告的最大相关平方不超过 $1-e^{-T}$，$P=H$ 时距这个方差上界至多 $\delta(1-e^{-T})$。不需要让 $\lambda$ 对创新路径单调。

还有任意实 $k\ge2$ 的加强
$$
        \|\widehat P_T-\mathbb E P\|_k
               \le\sqrt{(k-1)T}\,\|P-\mathbb E P\|_k .             \tag{4}
$$
事实上对中心化 $P$ 用 Itô 公式，
$$
 \frac d{ds}\mathbb E|\widehat P|^k
        \le \tfrac{k(k-1)}2\mathbb E|\widehat P|^{k-2}
                                           \widehat{P^2}
        \le \tfrac{k(k-1)}2\|\widehat P\|_k^{k-2}\|P\|_k^2 ,
$$
对 $k$ 次矩加小正数再取 $2/k$ 次幂积分即得，初可对有界 $P$ 证明再截断。若 $|P|\le1$，每份路径的平方变差至多 $T$，指数鞅直接给
$$
    \Pr\{\sup_{s\le T}|\widehat P_s-\mathbb E P|>a\}
                             \le 2e^{-a^2/(2T)} .                  \tag{5}
$$
这些式子对每一预先指定的 $P$ 使用。允许在 $[0,T]$ 内附带一个独立均匀时刻并只读到该时刻。下文的随机选点集说明为什么把 $P$ 换成报告之后挑选的一个函数会带来额外费用。
