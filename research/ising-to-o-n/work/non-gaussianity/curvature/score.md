# 真实报告下典型的得分和协方差误差

取[整盒分离定理](separation.md)的全部前提与记号，特别是 $\log\Gamma_R=o(\log H)$，$H\le R$。沿真实布朗历史 $Y_s=sS+W_s$ 用
$$
   C_s=\operatorname{Cov}(S\mid Y_s),\qquad
   H_s=A(I+sA)^{-1},\qquad
   N_s=\mathbb E[S\mid Y_s]-H_sY_s ,
$$
其中 $S$ 为原始两分量表除以 $\sqrt{X_R}$。在标准化坐标 $y=Y_H/\sqrt H$ 上，
$\nabla\log(P_H/Q_H)(y)=\sqrt H\,N_H$。则
$$
 \boxed{\quad
   \Pr\left\{
      H\|N_H\|^2\ge H^{2-o(1)},\quad
      \int_{H^{2/3-o(1)}}^H
          \|s C_s-s H_s\|_{\rm HS}^2\,\frac{ds}{s}
                              \ge H^{5/3-o(1)}
             \right\}\longrightarrow1 .
      \quad}                                                        \tag{1}
$$
所有幂中的小量可取确定数列。第一项仍可将 $N_H$ 换成其在任意事先指定的维数至多 $H^{2-\epsilon}$ 的子空间上的**正交余项**，$\epsilon>0$ 任意固定。相应的概率界一致于子空间，但不允许依赖实际历史。两项都比较真实与线性后验，第二项包含协方差变小和变大的两种可能，不是最大正曲率的典型性断言。

## 从均值到典型报告

沿用[局部旋转场及投影](separation.md#投掉最大的协方差方向)的 $V,B_0,T,m,n,Z$，令 $F=B_0 V$，$d_P F=\operatorname{div} F+F\cdot\nabla\log P_H$。则
$$
                 d_P F=F\cdot\sqrt H N_H-Z .
$$
对 $\log P_H$ 的 Hessian 有 $D^2\log P_H=H C_H-I\succeq-I$。两次分部积分给出
$$
 \begin{aligned}
    \mathbb E_{P_H}(d_P F)^2
       &=\mathbb E_{P_H}\left[\operatorname{tr}((DF)^2)
                                    - F^\top D^2\log P_H F\right]\\
       &\le\mathbb E_{P_H}(\|DF\|_{\rm HS}^2+\|F\|^2)
              \le C T^2 m/n^2=o(m^2).
 \end{aligned}                                                       \tag{2}
$$
具体地，写 $\partial_i d_P F=d_P(\partial_i F)+\sum_j F_j\partial_{ij}\log P_H$，将一份 $d_P$ 移到另一份上，再对 $d_P(\partial_i F)$ 分部积分即可。末界由[读数的导数矩 (5)](separation.md)及逐块求和得到，用一阶导数的确定上界控制平方外积。对固定 $R$ 全部导数有界或至多多项式增长，故可先空间截断。

由该文 (8)，$P_H$ 下以趋一概率 $Z\ge c m$，故 $F\cdot\sqrt H N_H\ge c m/2$ 的概率也趋一。另一方面 $\|F\|^2\le C T^2m/n$ 确定成立。于是 $H\|N_H\|^2\gtrsim m n/T^2=H^{2-o(1)}$。

对于正交余项，任取确定的 $d$ 维投影 $P$。全协方差分解及线性最优性给
$$
       H\,\mathbb E[N_H N_H^\top]
                  = H(H_H-\mathbb E C_H)\preceq I .
$$
所以 $H\mathbb E\|P N_H\|^2\le d$。在 $d\le H^{2-\epsilon}$ 时，Markov 即足以扣掉它。

## 协方差的历史积分

由[创新过程的线性方程](../speed/probability.md#高于高斯阈值的平方积分)，
$$
       N_H=\int_0^H
           (I+HA)^{-1}(I+sA)(C_s-H_s)\,d\widetilde W_s .
$$
左乘矩阵的算子范数至多一。取第一项中已证的确定下界 $\|N_H\|^2\ge D_R$，其中 $D_R=H^{1-o(1)}$。若在 $\int_0^s\|C_t-H_t\|_{\rm HS}^2dt$ 达 $D_R/\log H$ 时停止该积分，则停后向量二阶矩至多 $D_R/\log H$。因此以趋一概率，
$$
                 \int_0^H\|C_s-H_s\|_{\rm HS}^2ds
                                       \ge D_R/\log H .              \tag{3}
$$

对 $1\le K\le H$，用[纯噪声熵上界](renyi.md)（这里取 $2K\le c R$），有
$$
     \mathbb E\int_0^K\|C_s-H_s\|_{\rm HS}^2 ds
                          \lesssim K^{3/2}+K\log(2R).
$$
事实上 $\int_0^K\mathbb E\|C_s\|_{\rm HS}^2ds=
\mathbb E\|\mathbb E[S\mid Y_K]\|^2$ 是纯噪声相对熵在 $K$ 的导数的两倍，且该导数不减。因此用 $2K$ 的熵除以 $K$ 即可。线性项用 $\|A\|_{\rm HS}^2\lesssim\log(2R)$。若 $D_R$ 必要时缩小至不超过 $H$，取 $K=(D_R/\log^3 H)^{2/3}=H^{2/3-o(1)}$，则早段期望为 $o(D_R/\log H)$。扣去早段后对 (3) 乘 $K$，得到 (1)。
