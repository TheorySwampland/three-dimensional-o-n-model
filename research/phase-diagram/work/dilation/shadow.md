# 秩二行分布与共同一阶端点表的距离

研究推导，待复核。取[同址概率](collision.md)的 $N\ge3$、$\Lambda,X,m,a_i,\xi_i,B_{ij},p_i$，其中 $m=n_{ii}$。写 $\mathbb Q_i$ 为样本律乘 $a_i^2$ 再归一。概率表的平方 Hellinger 距离在此不乘 $1/2$，
$$
         H^2(p,l)=\sum_k(\sqrt{p(k)}-\sqrt{l(k)})^2 .
$$

## 结论

$N=3,4,6$ 时可选一份不依赖 $i$ 的随机概率表 $\ell$ 的律。对任一指定 $i$，存在它与 $\mathbb Q_i$ 中 $p_i$ 的耦合，使
$$
    \boxed{\quad
      \mathbb E H^2(p_i,\ell)\ \le\ C_N\,\frac{m}{VX},
      \qquad
      \mathbb E\ell_u\ell_v=\frac{G_{uv}}{VX}.
         \quad}                                                     \tag{1}
$$
之所以要小心选取秩二律，是因为 (1) 用了[同时压缩 (5)](../inequality/compress.md#从二阶到一阶)对全部连续测试的等式。各个根可以用不同耦合。进一步，对在概率单纯形上光滑并满足
$$
       \sup_l\ \max_{k,n}
                  (|\partial_k F(l)|+|\partial_k\partial_n F(l)|)\le1
$$
的任意测试，有
$$
     \boxed{\qquad
       |\mathbb E_{\mathbb Q_i} F(p_i)-\mathbb E F(\ell)|
                      \le C_N\,\frac{m}{VX} .
        \qquad}                                                     \tag{2}
$$
只对 $F$ 次数至多二的多项式，(2) 对**全部有限 $N\ge3$** 也成立，此时 $\ell$ 可用[行列式表示](../inequality/frame.md#结论)的任意一阶表。$m\lesssim_N X^2$，故右边至多为 $C_N X/V$。在三维零磁化周期极限，$X/V\to0$，不要求 $X$ 有界。

## 压缩所选的方向

先取 $N=3,4,6$，按对应数域取 $\xi_i$ 的维数 $k=5,3,2$。设 $d_i=B_{ii}$，$b_i=a_i\xi_i$，在球面 $S^{k-1}$ 上记
$$
         l_j(\theta)=a_j+\theta\cdot b_j,\qquad
         w_i(\theta)=d_i^{(k+3)/2} l_i(\theta)^{-k-1}.
$$
$\theta$ 的未加权均值记为 $\mathbb E_\theta$。$d_i=0$ 时，$w_i\,d\theta$ 取弱连续极限，$a_i=0$ 时为零测度。按同时压缩公式，以 $w_i$ 给样本和方向的联合律加权再归一，则 $l(\theta)$ 服从一阶端点表 $\ell$ 的律。它的二次矩由一阶行列式给出。这里 $\lambda=(N-2)/(2N)=1/(k+1)$，有
$$
 \begin{aligned}
     \mathbb E_\theta w_i &=a_i^2+|b_i|^2/k,\\
     \mathbb E_\theta w_i\theta &=-\frac{k+1}{k} a_i b_i .
 \end{aligned}                                                       \tag{3}
$$
第一式见[压掉一个方向的四次权](../inequality/compress.md#同一压缩关系)。第二式也可由同一高斯投影看出。记 $M_i$ 为原秩二矩阵，$v=M_i^{1/2}g$ 为该文的高斯向量。则
$$
 \mathbb E|v|^2 v v^*=(\operatorname{tr} M_i)M_i+
                                   \tfrac2{k-1} M_i^2 .
$$
它在 $M_i$ 的对角基上由独立高斯行的四次矩得到。用 $I-vv^*/|v|^2$ 取正交补投影，在 $|v|^4$ 下读取无迹部分，再乘回该文 (5) 的系数 $(k-1)/(4k)$ 即得第二式。

将给定样本后按 $w_i$ 选的方向记为 $\Theta$，只考虑 $a_i>0$。由 (3)，
$$
 \begin{aligned}
    \left|\mathbb E[\Theta+\xi_i\mid M]\right|
         &\le C_k(1-|\xi_i|^2),\\
    \mathbb E[|\Theta+\xi_i|^2\mid M]
         &=1+|\xi_i|^2-\frac{2(k+1)|\xi_i|^2}{k+|\xi_i|^2}
            \le 1-|\xi_i|^2 .
 \end{aligned}                                                       \tag{4}
$$
令 $\mathbb Q_i'$ 为按 $\mathbb E_\theta w_i$ 加权归一后的样本律。由
$\mathbb E_\theta w_i=(1+1/k)a_i^2-d_i/k$ 和[对角收缩 (2)](collision.md#对角收缩)，
$$
   \|\mathbb Q_i'-\mathbb Q_i\|_{\rm TV}
      +\mathbb E_{\mathbb Q_i'}(1-|\xi_i|^2)
         \le C_k\frac{\mathbb E d_i}{\mathbb E a_i^2}
                               \lesssim_N \frac{m}{VX}.              \tag{5}
$$

## 先比较两份概率表

对任意 $|x|\le1$，将 $x$ 提升为单位向量 $\tilde x=(x,\sqrt{1-|x|^2},0)$，将 $\xi_j$ 提升为 $(\xi_j,0,\sqrt{1-|\xi_j|^2})$。于是 $\sqrt{1-x\cdot\xi_j}$ 为两提升向量距离除以 $\sqrt2$。分别代入 $x=-\Theta,\xi_i$，用三角不等式，再乘 $a_j$ 求和，有
$$
 H^2(p_i,l(\Theta))\le\tfrac12
                     (|\Theta+\xi_i|^2+1-|\xi_i|^2).
$$
按 (4)–(5) 在 $\mathbb Q_i'$ 上取均值，最后用总变差作最大耦合接到 $\mathbb Q_i$，即证 (1)。光滑测试则在 $p_i$ 处展开。因
$$
         \sum_j |l_j(\Theta)-p_i(j)|\le|\Theta+\xi_i|,
$$
二阶余项的条件均值由 (4) 控制，一阶项先对 $\Theta$ 取均值后仍付同一阶。最后 $F$ 的振幅至多二，故 (5) 给 (2)。

## 一二次测试的全分量版本

对一般 $N\ge3$ 只用 (1) 中的二次矩刻画右端。可减去任意常数，并将 $F$ 在单纯形上写成 $\sum_{u,v}f_{uv} l_u l_v$，$\max |f_{uv}|\le C$。由[对角收缩 (2)](collision.md#对角收缩)，
$$
         \mathbb E_{\mathbb Q_i}p_i(u)p_i(v)
           =\frac{4G_{uv}/N^2+\lambda\Lambda\,\mathbb E B_{uv} B_{ii}}
                  {4 V X/N^2+\lambda m}.
$$
$\Lambda\,\mathbb E B_{uv} B_{ii}$ 非负，总和为 $m$。因此两份有序样本的联合律距离在 $\ell^1$ 中至多
$2\lambda m/(4VX/N^2+\lambda m)$。这一论证不涉及一般 $N$ 的压缩相容性。

(1)–(2) 保留了按根加权的行分布。不能在 $F$ 中不付代价地乘[近邻比值](collision.md#近邻差的平方) $a_j/a_i$，也不能把误差直接用于乘了 $X$ 的同址概率。
