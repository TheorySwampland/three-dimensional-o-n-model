# 固定所有绝对坐标后的跨壳互信息

**研究推导，待复核。** 取三维最近邻零场球面铁磁，固定有限 $N\ge5$ 和 $\beta>0$，$m_*(\beta)=0$。取偶周期长方图，体积 $n$，普通律 $\mu$。记
$$
        x_i^a=|S_i^a|,\qquad \sigma_i^a=\operatorname{sgn}(S_i^a)
                 \quad (1\le a\le N).
$$
给定整张 $x$ 后，各色独立，为零场 Ising，边强 $\beta x_i^a x_j^a$。这份条件符号律记为 $\mu_x$，绝对值边缘记为 $\mu_{\rm abs}$。允许按另一份绝对值边缘 $\lambda$ 取平均，假设
$$
        \limsup_n n^{-1}D(\lambda\Vert\mu_{\rm abs})\le d
                  \qquad(0\le d\le 1).
$$
内部符号律仍用 $\mu_x$。记 $\theta=3/64$，用[实场幂界](../sampling/sparse.md)的 $\alpha=3/61$，故 $\theta=\alpha/(1+\alpha)$；如用更好的实场幂也可替换。

对格点 $z$，令 $D_r(z)=z+[-r,r]^3$，半径 $R\ge1$ 固定，各周期趋于无穷。$\mathcal I_x(F;H)$ 表给定 $x$ 后 $\mu_x$ 下两个点集全部符号的互信息。则
$$
  \boxed{\quad
      \limsup_n\frac1n\sum_z\mathbb E_\lambda
             \mathcal I_x(D_R(z);D_{3R}(z)^c)
                    \le C R^2(d+1/R)^\theta .
         \quad}                                                     \tag{1}
$$
当 $d\le1/R$ 时，面积幂从二降至 $2-\theta$。只保留指定几色或读出某些符号的乘积时，用数据处理即可。固定 $x$ 的两份独立符号副本也可用 (1)，右侧乘二。该结论不要求未给定的符号信息可以由内外边界的一个低维线性空间表达。

## 固定半径表

先只考虑一色，省略 $a$。在 $D_{3R}(z)$ 内把所有外侧符号取正，记所得单点磁化为 $m_i^+(x,z)$。任取 $R\le r\le2R$，设 $P$ 为给定任一外侧符号构形后在 $D_r(z)$ 上的边缘，$Q$ 为不给外侧时的边缘。函数 $f=\log(dP/dQ)$ 只读 $D_r(z)$ 的内边界 $\partial D_r(z)$，该边界由有邻点在外的点组成。改变其中一处符号，$f$ 的变化至多 $C x_i$。事实上两图在 $D_r(z)$ 内的作用约去；在任一外部积分中，只剩下跨界键涉及该符号，其指数变化至多 $2\beta x_i$ 乘度数。

将两份边缘分别与全正边界的内边缘作有序耦合，用共同的全正边缘粘合。因任一边界律都支配全负边界，单点异号概率之和可按各点的 $2m_i^+$ 控制。因此
$$
        D(P\Vert Q)\le P f-Q f
                \le C\sum_{i\in\partial D_r(z)} x_i m_i^+(x,z).
$$
先对随机外侧取平均，再把 $D_r$ 缩为 $D_R$，左端给出所需互信息的上界。对 $r$ 平均，每个格点至多落在一层内边界，故
$$
      \mathcal I_x(D_R(z);D_{3R}(z)^c)
          \le \frac C R\sum_{i\in D_{3R}(z)} x_i m_i^+(x,z)          \tag{2}
$$
在只读这一色时成立。

## 所有盒的总磁化

将所有可能的中心分成至多 $C R^3$ 类，同一类的 $D_{3R}$ 两两不相邻。对中心间最大范数距离不超过 $6R+1$ 的图贪婪着色即可。在一类中保留原来取自 $\lambda$ 的整张绝对值表，先以 $\mu_x$ 生成全部符号，再将该色在每个选中盒里独立按给定 $x$ 的全正外边界条件律重采，得 $\rho$。在 $\mu$ 的对应条件分解中，这些盒也相互独立，改变外符号只影响 $O(R^2)$ 条跨界键。若该类有 $k$ 个盒，就有
$$
             D(\rho\Vert\mu)\le D(\lambda\Vert\mu_{\rm abs})
                                         +C k R^2 .
$$
全图该色总和在 $\rho$ 下的期望正好是
$\sum_z\sum_{i\in D_{3R}(z)}\mathbb E_\lambda[x_i m_i^+(x,z)]$
在该类中心上的和，因为未重采的各点均值仍为零。以该总和乘 $v>0$ 作熵变分，对各类求和后除以 $n R^3 v$。齐次实场的普通体增压至多为 $C v^{1+\alpha}$，所有类合计 $n$ 个盒，故
$$
   \limsup_n\frac1{nR^3}\sum_z\sum_{i\in D_{3R}(z)}
                 \mathbb E_\lambda[x_i m_i^+(x,z)]
          \le C\big[(d+1/R)/v+v^\alpha\big].
$$
取 $v=(d+1/R)^{1/(1+\alpha)}$，大于一时直接用有界性。代入 (2)，再用固定 $x$ 后各色互信息相加即得 (1)。
