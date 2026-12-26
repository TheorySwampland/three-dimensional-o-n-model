# 在双流开迹上按份额切段的相位能量

**研究推导，待复核。** 将[两层差方向的角曲率](../charge/difference.md)写成一张非负网络。顶点是原场标签和加层间边的位置。网络边恰是[差方向配对](../amplitude/share.md#两方向的共同底图)在层间场标记之间的各段，包含被标记的闭圈。必须先按全部开迹和闭圈的份额改权，不能只给原贯穿乘一个杀死概率。

## 双层与相位

有限铁磁单位圆图，给各标签 $a$ 非负场 $h^a$，$h=\sum_a h^a$。两份相同的模型，普通边仍在各自层内。以 $\theta,\theta'$ 表角，在位置 $i$ 加边强 $\lambda_i\ge0$。指定实速度 $b_a,v_i$。第一层场端角为 $t b_a$，第二层为 $-t b_a$，层间项取
$$
               \lambda_i\cos(\theta_i-\theta_i'-2t v_i).
$$
总配分记为 $\mathcal Z_\lambda(t)$，相位能量是 $-\partial_t^2\log\mathcal Z_\lambda(0)$，这里微分在零点取值。$K_h$ 表未加层间边时单份的横向核。加边且 $t=0$ 时记
$$
 K^-_\lambda(i,j)=\tfrac12
       \langle(Y_i-Y'_i)(Y_j-Y'_j)\rangle_\lambda,\qquad
 O_i=\cos(\theta_i-\theta'_i),\quad B_i=\sin(\theta_i-\theta'_i).
$$

## 切段的概率律

从 $t=0,\lambda=0$ 的两份物理流起步，用[单纯形份额](../amplitude/share.md#两方向的共同底图)的记号，每点 $i$ 的每个普通接合 $k$ 分得 $s_{ik}$，余量为 $d_i$。局部各参数均为一，点间独立。记
$$
         \Lambda_\gamma=\sum_{(i,k)\in\gamma}\lambda_i s_{ik}
$$
供一条场端间开迹或一条闭圈使用。按下式改权后归一为 $\mathbb P_\lambda$，
$$
    \boxed{\qquad
       \prod_{\gamma\ {\rm 开}}e^{\Lambda_\gamma}
       \prod_{\gamma\ {\rm 闭}}\cosh\Lambda_\gamma
       \prod_i I_0(\lambda_i d_i).
    \qquad}                                                        \tag{1}
$$
再对每条迹独立操作。

* 开迹每个接合独立标记，概率 $1-e^{-2\lambda_i s_{ik}}$。
* 闭圈先以概率 $e^{\Lambda_\gamma}/(2\cosh\Lambda_\gamma)$ 采用上述独立标记，以其余概率全部不标。

在各标记处切断，给两边各放同一位置标签 $i$。未标开迹保留为一段，未标闭圈舍去。闭圈有标时按循环顺序切，若仅一枚标记，得到一条两端同标的段。对所有标签写 $d(a)=b_a$ 和 $d(i)=v_i$，两类标签作不交并。以 $\mathbb E_\lambda$ 表示含标记的平均，段 $\sigma$ 的两端记为 $\sigma^-,\sigma^+$。则
$$
   \boxed{\quad
     \frac{\mathcal Z_\lambda(t)}{\mathcal Z_\lambda(0)}
       =\mathbb E_\lambda
          \prod_{\sigma}\cos\big(t[d(\sigma^-)-d(\sigma^+)]\big).
    \quad}                                                         \tag{2}
$$
这里 $t$ 可以是任意实数。

## 局部积分

写 $\theta=\alpha+\delta,\theta'=\alpha-\delta$，取两套积 Haar 后推。普通边按 $2J_{ij}\cos(\alpha_i-\alpha_j)\cos(\delta_i-\delta_j)$ 展开，场边给 $2 h_i^a\cos\alpha_i\cos(\delta_i-t b_a)$。和方向 $\alpha$ 的积分如无层间边时一样。差方向 $\delta$ 在每点多出 $\exp(\lambda_i\cos(2\delta_i-2t v_i))$。对这一点先说明精确公式。令 $N=(\cos\delta,\sin\delta)$，$e$ 为角 $t v_i$ 的单位向量，$P=e e^{\mathsf T}$。对 $2n$ 枚向量标签 $\ell_j$，
$$
 \begin{split}
 &\int\prod_{j=1}^{2n}(\ell_j\cdot N)
                e^{\lambda(2(e\cdot N)^2-1)}\,\frac{d\delta}{2\pi}\\
 &=\frac1{2^n n!}\sum_{\pi}
     \mathbb E_s\left[I_0(\lambda d)
        \prod_{\{a,b\}\in\pi}\ell_a^{\mathsf T}
         \left(e^{\lambda s_{ab}}P
                +e^{-\lambda s_{ab}}(I-P)\right)\ell_b\right].
 \end{split}                                                        \tag{3}
$$
$\pi$ 取所有配对。奇数枚时积分为零。为证 (3)，由多重线性只用 $e$ 和垂直于 $e$ 的单位向量作标签。两色各自的个数必须为偶数，设为 $2j,2k$。不加指数时就是圆周配对，必须同色互配。加指数相当于在 $(e\cdot N)^2$ 的 $\mathrm{Beta}(j+1/2,k+1/2)$ 分布中计算指数均值。把余量 $d$ 按独立 $\mathrm{Beta}(1/2,1/2)$ 比例分成两份，将一份与 $j$ 个第一色接合份额合并，另一份与 $k$ 个第二色接合份额合并，正得这个分布。余量差的指数均值给 $I_0(\lambda d)$，其余是式中各接合的两个特征值。这与[有符号环的余量表示](../../loop/conditional.md)一致。

把 (3) 中每个接合的矩阵写成
$$
     e^{\lambda s}\big[e^{-2\lambda s}I+
                             (1-e^{-2\lambda s})P\big].
$$
沿开迹作矩阵收缩，遇到 $P$ 时投影两侧各得到一枚方向 $e$ 的标签，故每段给两端方向的内积。在 $t=0$ 所有内积均为一，开迹相对于原表的因子是 $e^{\Lambda_\gamma}$。闭圈取矩阵积的迹。无标时为二，有标时为循环各段内积之积，原闭圈因子为二。因而 $t=0$ 的相对因子是
$$
        \tfrac12 e^{\Lambda_\gamma}
                [2e^{-2\Lambda_\gamma}+1-e^{-2\Lambda_\gamma}]
                     =\cosh\Lambda_\gamma.
$$
归一后即上面的闭圈标记规则。由此证明 (1)、(2)。有限图指数展开绝对收敛，改权也至多为 $e^{\sum_i\lambda_i}$，因为每点份额之和为一。

## 能量及直接贯穿

令 $c_{\alpha\beta}$ 是两枚不同标签间的段数期望，按无向计，每段只计一次。由 (2) 及[任意相位 Rayleigh 单调性](../../lee/phase/rayleigh.md#任意偏移的比较)，
$$
 \boxed{\quad
  2\sum_{a<b} (b_a-b_b)^2 (h^a)^{\mathsf T} K_h h^b
       \le -\left.\partial_t^2\log\mathcal Z_\lambda(t)\right|_{0}
       = \sum_{\alpha<\beta}c_{\alpha\beta}
                                 (d(\alpha)-d(\beta))^2 .
  \quad}                                                            \tag{4}
$$
可在期望外任意选取 $v_i$。对右边用不同标签的混合导数得
$$
 \begin{aligned}
 c_{ab}&=2(h^a)^{\mathsf T}K^-_\lambda h^b,\\
 c_{ai}&=2\lambda_i\langle (Y_{h^a}-Y'_{h^a})B_i\rangle_\lambda,\\
 c_{ij}&=4\lambda_i\lambda_j\langle B_i B_j\rangle_\lambda,\qquad
 \sum_{\beta\ne i}c_{i\beta}
     =4\lambda_i\langle O_i\rangle_\lambda
                    -4\lambda_i^2\langle B_i^2\rangle_\lambda .
 \end{aligned}                                                       \tag{5}
$$
最后一式直接微分第 $i$ 个相位两次。各项非负性也由 (2) 给出。特别取两组端标 $u,v$，保留两硬端之间的直接段，得
$$
   2u^{\mathsf T}K^-_\lambda v
      =\mathbb E_{\mathbb P_\lambda}
            \sum_{\gamma:u\leftrightarrow v} e^{-2\Lambda_\gamma}.
                                                                    \tag{6}
$$
这里期望只需 (1)，不再抽标记。

若在一个已标记的长柱上取从零到一的线性角速度，(4) 中全部非直接段的代价由它们的纵向位移平方和除以柱长平方控制。这一表达式仍须估计切段后的位置分布。尤其 (6) 包含 (1) 的改权，未证明原有的双硬端贯穿在自然局部时间内被切到的概率。
