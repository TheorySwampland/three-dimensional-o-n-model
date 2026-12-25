# 各阶荷矩阵在任意一点的降阶

研究推导，待复核。这是[各阶同号荷的两份行列式](frame.md)的附加结构。矩阵律可同时选取，使每一阶在**任意指定一点**按高斯长度四次方加权、压掉一个方向后，都得到相同的低一阶矩阵律。这里矩阵律相同指全部连续读数，不限于两份行列式。下文还给出真实两键响应在这些矩阵中的公式。

只取 $(N,\mathbb F)=(3,\mathbb H),(4,\mathbb C),(6,\mathbb R)$，令 $\alpha=N/2=1+2/\delta$。不在本页使用投影到更少分量的推广。任意有限零场铁磁图，$V$ 个点，记
$$
   z_i=(s_i^1+\mathrm i s_i^2)/\sqrt2,\quad S=\sum_i s_i,\quad
   \Lambda_r=\frac{\langle |z(\mathbf1)|^{2r}\rangle}{(r!)^2},
        \qquad C_{ij}=s_i\cdot s_j .
$$
以下矩阵的迹一律取实部。

## 同一压缩关系

取[各阶荷的表示 (1)](frame.md#结论)。$M=(M_i)$ 表示一组 $r$ 阶半正定 $\mathbb F$ 矩阵，和为 $I_r$。对 $w\ne0$，令 $M\!\downarrow_w$ 为全体 $M_i$ 压到 $w^\perp$ 后的矩阵表，在 $w^\perp$ 上独立选取同一份均匀标准正交基。$r=1$ 降到零阶唯一的空表。

可以选取各阶的共同酉共轭不变律，使对每个点 $i$、$r\ge1$ 及任意连续 $\Psi$，
$$
  \boxed{\qquad
      \mathbb E_r\mathbb E_{w\mid M_i}
            |w|^4\Psi(M\!\downarrow_w)
            = c_r\,\mathbb E_{r-1}\Psi(M),\qquad
                        c_r=\frac{\Lambda_{r-1}}{2\Lambda_r}.
           \qquad}                                                  \tag{1}
$$
$w=M_i^{1/2}g$，$g\in\mathbb F^r$ 的所有实坐标独立服从方差 $1/\delta$ 的中心高斯。$w=0$ 时整项读作零。取 $\Psi=1$ 得
$$
      \mathbb E_r R_{ii}=c_r,\qquad
      R_{ij}=\operatorname{tr} M_i\operatorname{tr}M_j
                       +(\alpha-1)\operatorname{tr}(M_i M_j).
$$
因此 (1) 是先把 $M$ 按 $R_{ii}$ 加权，再以长度四次方加权的高斯选点。没有声称给定 $M$ 后任意一点都给相同条件律。

### 矩阵如何压去一维

沿用[高斯还原](frame.md#还原单位球面)，$n=mV$，
$$
 B=(I+\mathcal L/(2m))^{-1},\qquad
        A=B/(2m),\qquad d_{\lambda i}=(B^{1/2})_{\lambda i}/\sqrt{2m}.
$$
标签 $\lambda$ 取物理点，$d_{\lambda i}$ 按行复制。$X$ 有 $k=n-r$ 列，取[高斯列测度 (2)](frame.md#完全正协方差的多项式)并保留标签。记总质量
$$
     Z_r^{(m)}=\frac1{k!}\int\det(X^*X)^2\prod_{l=1}^k d\mu(x_l).
$$
归一后记作 $\mathbb E_r^{(m)}$。取 $U$ 为 $\ker X^*$ 的均匀标准正交基，$M_i$ 是相应的行投影按物理点合并。不必先乘 $B$，因为 $B\to I$。由所引的高斯还原，
$$
               \frac{Z_r^{(m)}}{(2m)^{2r} Z_0^{(m)}}\to\Lambda_r.    \tag{2}
$$

现在加一列 $x$，标签指定为 $i$。加入后 Gram 行列式是旧值乘 $|U^*x|^2$，正交补压去 $U^*x$ 方向。给定原矩阵表，
$$
        U^* x=(2m)^{-1/4}w,\qquad
        w\ \text{的协方差为 }\ \sum_j (B^{1/2})_{ij} M_j .
$$
这里等号按分布，协方差用 $\mathbb E ww^*$。由各列可交换，在新表中若 $n_i$ 是标签 $i$ 的出现次数，则
$$
    \frac{Z_r^{(m)}}{2m}
       \mathbb E_r^{(m)}\mathbb E_{w\mid M}
             |w|^4\Psi(M\!\downarrow_w)
      = Z_{r-1}^{(m)}
           \mathbb E_{r-1}^{(m)}n_i\Psi(M).                          \tag{3}
$$
新表取均匀基使 $\Psi$ 无须满足酉不变性。

### 标签次数的集中

对每个固定阶数，$n_i/m\to1$ 在相应各个概率律下依概率成立。事实上[配对证明 (2)](frame.md#配对证明-2)逐列保留高斯标签后，所有权仍非负。部分置换有 $n-r$ 条弧，每弧 $a\to b$ 权为 $d_{\lambda a}d_{\lambda b}$，各弧取一个标签。把共同的 $(2m)^{-(n-r)}$ 提出，若一弧不是两个端点和标签全在同一物理点，它的权便为 $O(1/m)$。其它弧权至多一，圈因子总共至多 $\alpha^n$。对任意固定 $\epsilon>0$，至少有 $\epsilon m$ 条前一种弧的总质量至多
$$
            \binom nr^2 (n-r)!\, V^{n-r}\alpha^n (C/m)^{\epsilon m}.
$$
另一方面可在一点略去 $r$ 行列，其余各点内部任意置换，弧标签都取所在点，总质量至少 $c^n (m-r)!(m!)^{V-1}$，其中 $c>0$。由多项式系数 $(mV)!/(m!)^V\le V^{mV}$，前一上界相对后一项趋零。除了至多 $r$ 个没有出弧的指标，每个行指标都给一条弧。这就证明了集中。

$0\le n_i/m\le V$。取一条子列使所有固定阶矩阵律都有弱极限。在 (3) 右侧可用 $m$ 替换 $n_i$，归一后误差趋零。左侧内条件均值随协方差和原矩阵表连续，在 $w=0$ 由四次幂消去基的不连续，其余处只须在单位球的小邻域内连续选基再作均匀酉平均，且整体受常数乘 $|g|^4$ 控制。用 (2) 得到 (1)。

## 全部点对的径向重权

对这三个分量数，记自旋按 $|S|^{2r-2}$ 重权后的均值为 $\langle\cdot\rangle_{r-1}$。则
$$
   \boxed{\qquad
         \langle C_{ij}\rangle_{r-1}
             =\frac{\mathbb E_r R_{ij}}{c_r},
      \qquad
          \sum_{i,j}\langle C_{ij}\rangle_{r-1}
                       =\frac{r(r+\alpha-1)}{c_r}.
         \qquad}                                                    \tag{4}
$$
第二式由 $\sum_i M_i=I_r$。为证第一式，在两组源共同取 $\sqrt{x}\,\mathbf1$ 时，实际场为 $\sqrt{2x}\sum_i s_i^1$。由其余 $N-1$ 轴的对称性，在未归一配分 $F$ 上有
$$
 \tfrac12\left\langle C_{ij}
                   \exp(\sqrt{2x}\,S^1)\right\rangle
       =\alpha\,\partial_{p_i}\partial_{q_j}F
                   -(\alpha-1)\partial_{p_i}\partial_{p_j}F .
$$
取 $x^{r-1}$ 的系数，由[两份行列式 (1)](frame.md#结论)，右侧为 $\Lambda_r\mathbb E_r R_{ij}$。这里行列式同侧二阶导数为 $\operatorname{tr}M_i\operatorname{tr}M_j-\operatorname{tr}(M_i M_j)$。左侧利用球面对称先平均 $S$ 的方向，得到 $\Lambda_{r-1}\langle C_{ij}\rangle_{r-1}/2$，证明 (4)。

## 从二阶到一阶

一阶时 $M_i=\ell_i\ge0$ 是总和一的数表。二阶时写
$$
 M_i=\begin{pmatrix} a_i+t_i & u_i\\
                     \overline{u_i} & a_i-t_i\end{pmatrix},\qquad
 b_i=(t_i,u_i)\in\mathbb R^{k},\qquad k=1+\delta .
$$
于是 $\sum a_i=1$、$\sum b_i=0$、$a_i\ge |b_i|$。令 $\theta$ 独立地在 $S^{k-1}$ 均匀，定义
$$
       l_i=a_i+\theta\cdot b_i,\quad
       d_i=a_i^2-|b_i|^2,\qquad
       w_i=\frac{d_i^{(k+3)/2}}{l_i^{k+1}}\quad(d_i>0).
$$
未加权时
$$
             \mathbb E_\theta l_i l_j
                =a_i a_j+b_i\cdot b_j/k=\delta R_{ij}/(4k).
$$
而对任意连续 $\Psi$，
$$
 \boxed{\qquad
     \mathbb E_1\Psi(\ell)=\frac{4k}{\delta c_2}\,
       \mathbb E_2 \mathbb E_\theta\, w_i\Psi(l)
                    \quad\text{对每个指定点 }i .
      \qquad}                                                       \tag{5}
$$
当 $d_i=0$，内层关于 $\theta$ 的加权积分按连续极限读；可能有原子。

事实上，若 $\eta$ 在 $\mathbb F^2$ 的单位球面上均匀，其正交补的秩一投影是
$$
 I-\eta\eta^*=\tfrac12\begin{pmatrix}1+\theta_1&\theta'\\
                         \overline{\theta'}&1-\theta_1\end{pmatrix}.
$$
$\theta'$ 是其余坐标按 $\mathbb F$ 读取。$\theta$ 在所述球面均匀，因为 $\theta_1$ 由对称 $\mathrm{Beta}(\delta/2,\delta/2)$ 作线性变换得出，其余分量给定首坐标后均匀。对 $\eta^\perp$ 的压缩把 $M_j$ 变为 $l_j$。按 (1) 用协方差 $M_i$ 的高斯改换方向，先沿半径积分 $|w|^4$，相对均匀方向的权为
$$
     \frac{4k}{\delta}\,
       (\det M_i)^{-\delta/2}(\eta^* M_i^{-1}\eta)^{-\delta-2}
      =\frac{4k}{\delta}w_i ,
$$
因为 $\eta^*M_i^{-1}\eta=l_i/d_i$，而标准高斯的四阶径向矩是 $4k/\delta$。得到 (5)。

因此若 $L$ 为任意实对称矩阵，则
$$
 \frac{\sum_{ij}L_{ij}\langle C_{ij}\rangle}
                {\sum_{ij}\langle C_{ij}\rangle}
        =\mathbb E_1\ell^{\mathsf T}L\ell,\qquad
 \frac{\sum_{ij}L_{ij}\langle C_{ij}\rangle_1}
                {\sum_{ij}\langle C_{ij}\rangle_1}
        =\mathbb E_2\mathbb E_\theta\, l^{\mathsf T}L l .              \tag{6}
$$
取 $L$ 为格 Laplace 矩阵，再分别除以同侧取 $L=I$ 的式子，右侧就是加权与未加权的平均梯度平方分别除以各自的平均平方和。若第一份比值不小于第二份，则因各点 $C_{ii}=1$，有 $\operatorname{Cov}(|S|^2,\sum_{ij}L_{ij} C_{ij})\le0$，给出真实变温时磁化率不减。此方向仍未证。
