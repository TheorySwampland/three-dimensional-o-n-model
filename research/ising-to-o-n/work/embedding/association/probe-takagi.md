# 从随机 Wick 泛函到前两个奇异值

本页证明[两内点判据式 (4)](probe-four.md#按两端展开)在任意点数、完全正的内点协方差下成立。还允许每个无序点对有独立的复系数。这里的前两个奇异值要共同估计，逐个路径张量作迹范数估计会失去所需的常数。

## 一个对称张量的上界

在[随机 Wick 泛函](probe-wick.md)的有限维复高斯全纯多项式空间中，取任意有限维子空间 $\mathcal H$ 及任意对称张量 $L\in\mathcal H\otimes\mathcal H$。将 $f\otimes g$ 在规范基中看成 $fg^{\mathsf T}$，设降序奇异值为 $\sigma_j$，并置
$$
        \chi(L)=\sigma_1+\sigma_2-\sum_{j\ge3}\sigma_j.
$$
不存在的奇异值补零。则可以选择该文的随机泛函，使
$$
               \boxed{\quad \chi(L)\le
                          \mathbb E|(\lambda\otimes\lambda)L| .\quad}    \tag{1}
$$

事实上有 Takagi 分解 $L=\sum_j \sigma_j f_j\otimes f_j$，$f_j$ 正交规范。简要地，在系数空间把 $u\mapsto L\bar u$ 看成实线性算子。因 $L^{\mathsf T}=L$，它关于复内积的实部自伴，又与乘 $\mathrm i$ 反对易。正负特征空间由乘 $\mathrm i$ 互相对应。在全部正特征空间取实正交规范特征基，其各元素也在复内积下正交规范，因为乘 $\mathrm i$ 后在负特征空间。补上核中的复正交规范基即得所述分解。

当正奇异值至少两个时，在[指定内积引理 (2)](probe-wick.md#一个指定的实内积)中取 $f=f_1,g=\mathrm i f_2$，于是
$\operatorname{Im}(\overline{\lambda(f_1)}\lambda(f_2))=0$ 几乎处处。这使前两项的平方具有相同相位，允许其中一项为零。故
$$
   |(\lambda\otimes\lambda)L|
      \ge \sigma_1|\lambda(f_1)|^2+\sigma_2|\lambda(f_2)|^2
                            -\sum_{j\ge3}\sigma_j|\lambda(f_j)|^2 .
$$
按[内积平均式 (1)](probe-wick.md#一个指定的实内积)取期望即得 (1)。只有一个或没有正奇异值时不必指定额外内积。

## 任意权重的路径界

使用[单点乘积的路径估计](probe-wick.md#单点乘积的路径估计)中的内点集 $S$，$\xi=A\zeta$，$A$ 非负，$p_B=\prod_{i\notin B}(\xi_i+h_i)$，$p=p_\varnothing$。对 $i\ne j$ 置
$$
        U_{ij}=p\otimes p_{\{i,j\}}+p_{\{i,j\}}\otimes p
                  -p_{\{i\}}\otimes p_{\{j\}}-p_{\{j\}}\otimes p_{\{i\}} .
$$
这与[按两端展开](probe-four.md#按两端展开)的 $U_{ij}$ 相同。对任意复数 $a_{ij}$ 和 $b_i$，有
$$
 \boxed{\quad
  \chi\left(\sum_{i<j}a_{ij}U_{ij}
                   +\sum_i b_i\, p_{\{i\}}\otimes p_{\{i\}}\right)
       \le 2\sum_{i<j}|a_{ij}|K_{ij}+\sum_i |b_i|K_{ii}.
 \quad}                                                                \tag{2}
$$
这里 $K_{ij}$ 为在 $S$ 中从 $i$ 到 $j$ 的普通简单路权，$K_{ii}=\|p_{\{i\}}\|^2$。

确实，取左边括号中的整个张量作 $L$，选 (1) 给出的同一个 $\lambda$。对每对 $i<j$，令[路径估计式 (4)](probe-wick.md#单点乘积的路径估计)中的 $d,e$ 各自仅在 $i,j$ 取一，其余取零。这给出
$\mathbb E|(\lambda\otimes\lambda)U_{ij}|\le2K_{ij}$。对其余项只需用 $\mathbb E|\lambda(p_{\{i\}})|^2=K_{ii}$。取期望内的三角不等式就得到 (2)。

## 对双探针的结论

在 $a,b$ 两个探针与内点 $S$ 上令整个协方差实对称、半正定、逐项非负，且其 $S$ 主子矩阵具有逐项非负分解。则[两探针判据](two-probe.md#三种写法)对全部复内场成立。先取正定情形。在 (2) 取
$$
             d_i=C_{ai},\quad e_i=C_{bi},\qquad
             a_{ij}=d_i e_j+d_j e_i,\qquad b_i=-2d_i e_i .
$$
左边是[对称张量式 (3)](probe-four.md#一个对称张量)中的 $\chi(\mathcal L)$，于是该处的 $N(x,y)$ 至多为
$$
                 C_{ab}\|p\|^2+\sum_{i,j\in S}d_i e_j K_{ij}.
$$
这就是原图中从 $a$ 到 $b$ 的路权，按直达路及第一个和最后一个内点分组即可。由同处[两次降阶](probe-four.md#两次降阶)前的上确界公式，得到所需结论。若协方差奇异，先加 $\epsilon I$，对内点分解只需增加坐标方向的非负列。令 $\epsilon\downarrow0$，由矩的连续性传递行列式不等式。特别地，所需的[逆矩阵非对角元非正及克隆情形](probe-wick.md#协方差的范围)包括在内。
