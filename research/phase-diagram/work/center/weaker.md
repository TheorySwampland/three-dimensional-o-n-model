# 弱轴上的一次共同旋转与低频的场腿和

**研究推导，待复核。** 取[易平面图](leave.md)，至少四个分量，$Y,Z$ 是平面外两个不同坐标。为区别真实坐标 $Z$ 与[配对中的额外标签](../anisotropy/virtual.md)，这里用 $D$ 表示额外标签。有限偶环面体积 $V$，真实律为 $\mu$，$A=\mu(X_i^2-W_i^2)$，$M=\mu X_i$。本页改进 $M$ 不太小时的方差估计。主要区别是即使开启易平面项，也能在不改真实场和各向异性的条件下恢复那次共同旋转，只需要将一对真实弱轴坐标换成一对额外标签作上界。

## 真实路径与额外标签

沿用[记录](probe.md#记录)，只记录稀疏点集 $S$ 和 $U_i=Y_i+\sigma\xi_i$，条件均值用尖括号。取 $a\ge0$，在 $S$ 严格正。按 $W_a=\sum_k a_k W_k$ 等记号，置
$$
 \begin{aligned}
   K_{ij}&=\langle W_iW_j\rangle,\qquad
     b_i^a=(Ka)_i,\qquad M_{ij}^a=\langle D_i W_j D_a W_a\rangle,\\
   H_{ij}^a&=\langle D_i W_i W_j D_a\rangle,\qquad
   H_{ij}^{*,a}=\langle Z_i W_i Z_j W_a\rangle .
 \end{aligned}
$$
有逐记录的上界
$$
                     0\le H_{ij}^{*,a}\le H_{ij}^a .                 \tag{1}
$$
事实上右边可对换 $W,D$ 的两条路，写成 $\langle D_i W_i D_j W_a\rangle$。先完整给定 $X,W,Z$ 外的所有坐标。余下是逐点半径预定的三分量积分，场为 $h X$，保留 $s(X^2+W^2)$。真实 $Z$ 的两枚测试腿必须彼此相连，额外标签也是如此。在同一编号边及配对图上，把沿这条路的 $Z$ 色换成额外标签。保留 $X,W$ 普通半边及场的配对，保留其它 $Z$ 副本及配对。以下说明即使有二次项，这一换色也只会增大权。

在每点写余下三分量半径为 $R$，$u=(X^2+W^2)/R^2$，先验为 $\operatorname{Beta}(1,1/2)$，$Z$ 的符号公平。设标记路在此点用 $v$ 对半边，未标记的 $X,W$ 共有 $d$ 对，未标记的 $Z$ 有 $l$ 对。单点二次项取第 $n$ 次幂，保留因子 $(sR^2)^n/n!$。原积分中用平面先验和 $Z$ 符号先验分别支付配对，再积分 $u$，除去共同的半径幂，得到
$$
  \frac{1}{2^d(1)_d\,2^{l+v}(1/2)_{l+v}}\,
  \frac{(1)_{d+n}(1/2)_{l+v}}{(3/2)_{d+n+l+v}} .
$$
改成额外标签的权则为
$$
  \frac{1}{2^{d+v}(1)_{d+v}\,2^l(1/2)_l}\,
  \frac{(1)_{d+v+n}(1/2)_l}{(3/2)_{d+n+l+v}} .
$$
后者除以前者为 $(d+v+1)_n/(d+1)_n\ge1$。这里 $(x)_n$ 是升阶乘。边先取全部副本总数后逐个编号，每个副本的强度相同，换色可逆，不出现新的阶乘。给定其余弱轴后，二次项、场腿与普通边的展开都非负，比较可以求和。$s=0$ 时 (1) 取等。

## 旋转

取前文[带质量的记录算子](leave.md#带质量的记录算子) $\mathcal L$，只需在 $S$ 上微分。$w_i=\partial_{U_i}\psi$，外置零。由该页 (3) 的证明保留全部 Hessian 分量，有
$$
       \mathbb E(\mathcal L\psi)^2
               \ge\sum_{i,j\in S}\mathbb E M_{ij}^a
                                             |\partial_{U_j}w_i|^2 ,
$$
右侧每项为期望乘积，即权也在期望内。噪声尺度 $\sigma$ 对此式无影响。对 $F=\sum_{i\in S}U_i^2$ 有
$$
  \frac12\mathbb E[F\mathcal L\psi]
       =\sum_{i,j\in S}\mathbb E\left[
           (H_{ij}^{*,a}+\sigma^2\mathbf1_{i=j} b_i^a)\partial_{U_j}w_i
                                \right] .
$$
确实，先对 $F$ 分部得 $\sum_i\mathbb E[U_i W_i W_a w_i]$。对 $Z_i W_i W_a w_i$ 作 $Y,Z$ 平面的整体旋转，导数取 $Z'=-Y,Y'=Z$，得到含 $Y_i$ 的项。其余用高斯分部。由 (1)、Cauchy 及像稠密性，
$$
          \operatorname{Var}\sum_{i\in S}Y_i^2
             \le 4\sum_{i,j\in S}\mathbb E
                    \frac{(H_{ij}^a+\sigma^2\mathbf1_{i=j} b_i^a)^2}
                         {M_{ij}^a} .                                 \tag{2}
$$
这使[两点强制的估计](../anisotropy/modulus.md#强制加入两点)适用于全部 $s\ge0$。下文常数只要求 $s\le1$。

## 二值探针下的谱估计

令 $\ell=\log(2/h)$，$0<h\le p\le1/2$，$t=h/p$。取
$$
           \sqrt p\le r\le c_0 M^2/\ell,\qquad t\ell\le M^3
$$
及 $c_0>0$ 固定充分小。用边长在 $1/r,3/r$ 间的长方体分块，以 $Q$ 为块平均，$P=I-Q$。$m_i=h\sum_j K_{ij}$ 是条件磁化。记
$$
  E_i=\{|m_i-M|>M/2\},\qquad
                        P_0=p M^{-4}\ell .
$$
由[二值观测的均值估计](precision.md#有限图方差)上尾和下尾的同一证明，
$$
       \Pr(E_i)+M^{-1}\mathbb E[m_i\mathbf1_{E_i}]
                        \le C P_0+o_V(1).                            \tag{3}
$$
第二项直接对上尾积分，在 $M/2\le v\le1$ 用边长 $\lceil C v^{-2}\ell\rceil$，故尾至多 $Cp v^{-4}\ell+o_V(1)$，余项在 $h$ 的正紧区间一致。

令 $\mathcal D$ 为 $Qm\le2M$ 的整块之并，则有
$$
 \boxed{\begin{aligned}
    \frac hV\mathbb E\sum_{ij}\frac{(PK)_{ij}^2}{m_j+t}
        &\le C\left[p/r+\frac{h/M+pP_0}{r^2}\right]+o_V(1),\\
    \frac h{MV}\mathbb E\sum_{i\in\mathcal D,j}(QKP)_{ij}^2
        &\le C\left[p/r+\frac{h}{M r}\right]+o_V(1).
 \end{aligned}}                                                      \tag{4}
$$
这里在[后验协方差](../anisotropy/posterior.md#带噪记录及带权平方和)的谱截断中也能改用新探针。证明如下。用归一化后的 $W$ 加入强度 $r^2/4$ 的二值组 $B$，不观察这组输出。记 $D_B$ 为给定稀疏记录后该组条件律关于无条件律的熵，依赖记录。由[探针式 (4)](probe.md#新记录和旧记录的互信息)有 $\mathbb E D_B\le C Vp(r+C/(hV))$。在 $P$ 的像上，无条件 $B$ 统一次高斯。条件于旧记录的二点算子在这空间上至少为 $c r^2 P K P$，因为给定相互独立的二值记录时只是在条件均值的二点算子上加了一个非负对角阵。严格地说，这里先给定全自旋并平均二值记录，再给定旧记录，所加对角项是条件方差的平均。

对 $P K P$ 大于 $C'/r^2$ 的谱空间，$C'$ 固定充分大，在该空间用独立标准实高斯试验和熵变分，得到
$$
   \operatorname{tr}(\mathbf1_{\{P K P>C'/r^2\}}P K P)
                   \le C D_B/r^2 .
$$
具体地，设该投影为 $J$，无条件 $\log\mathbb E e^{c'\|J B\|^2}\le C''\operatorname{tr}J$，其中 $c'$ 足够小；这是高斯线性化后用次高斯上界。条件左侧的指数内部均值至少为 $c'c r^2\operatorname{tr}(JPKP)$，取 $C'$ 使之至少为 $2C''\operatorname{tr}J$。按每份记录比较时 $J$ 都视为固定。由 $K^{1/2}PK^{1/2}$ 与 $PKP$ 非零谱相同，对任意非负矩阵 $L$，按半正定意义，有
$$
  \operatorname{tr}(K^{1/2}P K^{1/2}L)
         \le C r^{-2}\big(\operatorname{tr}L+D_B\|L\|\big).
$$
取 $L=h K^{1/2}\operatorname{diag}(m+t)^{-1}K^{1/2}$ 时范数至多一，因为 $hK\preceq\operatorname{diag}(m)$。其迹的均值除以 $V$ 至多 $2h/M+C pP_0+o_V(1)$，由 $K_{ii}\le1$ 及 (3)。取 $L=(h/M)K^{1/2}Q\mathbf1_{\mathcal D} Q K^{1/2}$ 时范数至多二，迹的均值除以 $V$ 至多 $C hr/M+o_V(1)$，见[同一块平均](../anisotropy/posterior.md#带噪记录及带权平方和)的式 (7) 至 (9)。两次代入给出 (4)。

## 低频保留实际二次谐波

上述参数下有
$$
 \boxed{\quad
  \frac{hM}V\operatorname{Var}\sum_i Y_i^2
     \le C\left[
       \frac tM +A r\ell +\frac p r + \frac{h/M+pP_0}{r^2}
           +(\sqrt{r\ell}+M^2\ell)P_0 + h^5\right]+o_V(1).
   \quad}                                                           \tag{5}
$$
主要的新项是 $A r\ell$ 而非 $M^2 r\ell$。给出归约及这一步的证明。任意有非负系数的辅助源 $a$ 定义
$$
            R_{ij}^a=(H_{ij}^a)^2/M_{ij}^a,\qquad
            D_i^a=(H_{ii}^a+\sigma^2 b_i^a)^2/M_{ii}^a .
$$
置 $a_S=h\mathbf1+t\mathbf1_S$，$a_{ij}=a_S+t(e_i+e_j)$，重合时只加一次。与[强制加入 (4)](../anisotropy/modulus.md#强制加入两点)完全相同，(2) 先用 $a_S$，再平均和撤去至多两枚记录，给 (5) 左侧的上界
$$
     \frac{C M}V\mathbb E\left[
         t\sum_{i\notin S}D_i^{a_{ii}}
         +h\sum_{\substack{i\ne j\\ i,j\notin S}}R_{ij}^{a_{ij}}
                          \right].
$$
该文 (3)、(5) 至 (13) 中关于条件圆周的一切估计在此照用，以 (3) 取代该文 (9)。理由是完整给定平面外坐标后圆周分布不变，当前 $H,M^a$ 的标签也仍用强平面；稀疏记录只在给定该平面外坐标后才抽取。条件于这份记录时，$X,W$ 保持为两根强轴，故真实场支配、同号荷比较及额外标签的 Gram 界照用，二次势为平面外的负平方。未入选点的单点作用有界，(5) 的加腿和倍乘估计不变。撤去有限个高斯记录仍只付常数，因为 $\sigma$ 固定。

具体而言，含第一端点异常的项、删去抽样大尾的费用和全部对角项至多为
$C[t/M+M^2\ell P_0+h^5]+o_V(1)$。在其余部分 $i$ 正常，$b_i^{a_{ij}}\le C M$。用该文 (11)，
$$
              M R_{ij}^{a_{ij}}\le C K_{ij}^2/(m_j+t).
$$
按该文[块内差](../anisotropy/modulus.md#块平均和块内差)先去掉 $i,j$ 任一块不属于 $\mathcal D$ 或 $(Q K Q)_{kk}>C r\ell$ 的部分，$k=i,j$。尾估计只用原图各轴的梯度高斯支配、零频方差和 $r\ell\le c_0 M^2$，故只付 $O(h^5)+o_V(1)$。若 $j$ 异常，在 $K_{ij}\le2|(Q K)_{ij}|$ 时用 $|(QK)_{ij}|\le C\sqrt{r\ell}$ 和 $h\sum_i K_{ij}=m_j$，只付 $C\sqrt{r\ell}P_0+o_V(1)$；余下由 (4) 首行支付。若 $j$ 正常，且 $K_{ij}>2|(Q K Q)_{ij}|$，用 $K-Q K Q=P K+Q K P$ 和 (4) 两行。

最后，当两端都正常且 $K_{ij}\le2|(QKQ)_{ij}|\le C r\ell$ 时，真实场下有
$$
     M_{ij}^{a_{ij}}\ge M_{ij}^{h\mathbf1}
         =\langle X_i X_j\rangle-K_{ij}
                      \ge m_i m_j-2K_{ij}\ge c M^2 .
$$
最后两步是[实场比较](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)及 $c_0$ 足够小。于是按 $H_{ij}^{a_{ij}}\le 2 b_i^{a_{ij}} K_{ij}$，
$$
                M R_{ij}^{a_{ij}}\le C r\ell\, H_{ij}^{a_{ij}} .
$$
如[行估计 (13)](../anisotropy/modulus.md#划分端点)，
$h\sum_{j\notin S,j\ne i} H_{ij}^{a_{ij}}
                   \le M_{ii}^{a_{ii}}+C t m_i$。
取均值时可以撤掉其它条件，得到
$$
               \mathbb E M_{ii}^{a_{ii}}\le C(A+t M+t^2).
$$
事实上先给定所有平面外坐标，再独立抽 $S$。在这一条件圆周图中 $M_{ii}^a$ 是关于 $a$ 的非负系数二次式。代入均值源至多是 $2h\mathbf1+t e_i$，均值之外的对角额外项至多为
$t^2 p\sum_k M_{ii}^{e_k}\le C t m_i^{\rm circ}$，因为单源项是两路各接 $i,k$ 的权，至多 $2(K^{\rm circ}_{ik})^2$。这里 $K^{\rm circ}$、$m^{\rm circ}$ 指完整给定平面外坐标后的量。均值源的交叉项至多为 $C t m_i^{\rm circ}$，用 $H_{ii}^{h\mathbf1}\le2m_i^{\rm circ} K_{ii}^{\rm circ}$。其余两项平均后至多 $4A+t^2$。这就得到 (5)。

## 零磁化时的一个改进

单独对各向同性场，上述高磁化估计和[弱场段](precision.md#有限图方差)合起来给出
$$
       \boxed{\qquad
                 M(h)\le C_d h^{1/d}\quad(d>67/3).
         \qquad}                                                    \tag{6}
$$
这比[同一参数下](precision.md#稀疏记录的平方根界与自由盒)的 $d>23$ 允许更大的指数。以下只需取 $67/3<d<23$，令 $u=h^{1/d}$。在 $M\ge u^{5/3}$ 时，在 (5) 用
$$
       t=M u^8,\qquad p=u^{d-8}/M,\qquad r=c_0 u^4/\ell .
$$
此时 $\sqrt p\le r$、$t\ell\le M^3$、$r\ell\le c_0 M^2$。除 $A r\ell$ 外各项均至多 $Cu^8$。为核对幂次，$p/r$ 和 $\sqrt{r\ell}P_0$ 分别至多常数乘
$u^{d-12-5/3}\ell$ 和 $u^{d-6-25/3}\ell$，后一个要求 $d>67/3$。$M^2\ell P_0$ 至多为 $C u^{d-13}\ell^2$，$(h/M+pP_0)/r^2$ 至多为 $C(u^{d-8-5/3}+u^{2d-34})\ell^3$。故
$$
             \frac{hM}V\operatorname{Var}\sum_iY_i^2
                   \le C(u^8+u^4 A)+o_V(1).
$$
在 $u^2\le M\le u^{5/3}$ 时，可在[撤去记录](precision.md#有限图方差)的估计中直接代入 $p=(h/M^2)^{2/3}$。这次不把末项合并，只用
$$
           (hM)^{1/3}+pM^{-2}\ell
                \le u^{(d+5/3)/3}+u^{(2d-20)/3}\ell\le C u^8.
$$
这里 $\sqrt p\le M^3$ 是因为 $h\le M^{11}$，其它条件同该页；$p M^{-2}\ell$ 所需的 $d>22$ 也已满足。因此这条方差界在 $M\ge u^2$ 全部成立。

在 $M(h)>u(h)^2$ 的开分支上，$s=0$ 故 $A=1-N\mu Y_i^2$。令 $A_L$ 为有限图读数，由纵横比较有
$$
               h|A_L'(h)|\le C(u^4+u^2\sqrt{A_L(h)})+o_V(1).
$$
在任一紧子区间对 $\sqrt{A_L+u^4}$ 求导，乘 $h$ 后至多为 $C u^2+o_V(1)$。积分后先送体积再送左端。若左端非零，有 $A\le M^2=u^4$；若为零，零磁化保证 $A(0+)=0$。于是 $A(h)\le C u(h)^4$，在开集外也显然成立。由 $A(h)\ge M(h)^4$ 得 (6)。这里还没有把 (6) 中的改进传给易平面压强的指数。
