# 由记录的熵代价控制小场磁化

**研究推导，待复核。** 取三维最近邻铁磁球面 $N\ge3$，$\beta$ 在正紧区间内。$M(h)$ 为沿 $X$ 的各向同性正场体磁化，$Y,W$ 为另外两根轴，$A(h)=1-N\langle Y_0^2\rangle_h$。若 $m_*(\beta)=0$，则对 $0<h\le1$，
$$
 \boxed{\qquad
        M(h)\le C \big(h\log^2(2/h)\big)^{1/29}.
        \qquad}                                                      \tag{1}
$$
此处使用[三轴的部分记录二阶分部](virtual.md#加入独立高斯噪声)及[记录后均值和协方差的熵估计](posterior.md)。前者使同一个证明从 $N=3$ 起适用。后者把条件协方差分成小块平均和块内差，低频二点的一份因子由场腿求和，块内差用谱投影的后验熵。下文的辅助源及两点强制加入来自[稀疏揭示](../center/thinning.md)。

## 有限体积的目标

在偶环面 $\Lambda$ 上工作，$V=|\Lambda|$，仍记 $M=\mu X_0$，$\mu$ 为有限体积律。暂取充分小的 $h$，写
$$
       \ell=\log(2/h),\qquad u=(h\ell^2)^{1/29},\qquad
       t=M u^8,\qquad p=h/t=\frac{u^{21}}{M\ell^2}.
$$
在 $M\ge u^2$ 时证明
$$
 \boxed{\qquad
     M\frac hV\operatorname{Var}_\mu\sum_i Y_i^2
        \le C\,[u^8+u^5 M^3]+o_V(1).
       \qquad}                                                       \tag{2}
$$
误差在 $h$ 的正紧区间一致趋零。此处 $h\le p\le1/2$，$t\ell\le M$，$t\le M^3$。

取独立密度 $p$ 的点集 $S$，记录 $S$ 及 $U_i=Y_i+\xi_i$，$i\in S$，噪声独立标准高斯。用 $K,m$ 和 $M_{ij}^a,H_{ij}^a,b_i^a,R_{ij}^a$ 表示[条件矩](virtual.md#条件图和一对标签)，$m_i=b_i^{h\mathbf1}=h\sum_j K_{ij}$，$A_i=M_{ii}^{h\mathbf1}$。特别
$$
      0\le K_{ij}\le1,\quad 0<m_i\le1,\quad
      A_i\ge m_i^4,\quad H_{ij}^a\le 2 b_i^a K_{ij}.
$$
第三式由[实际场读数 (2)](virtual.md#条件图和一对标签)，给定除 $X,W$ 外的全部坐标后用[圆周谐波](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)再用 Jensen。对非负 $a$ 且 $b_i^a,b_j^a>0$，由 (4) 的二阶主子式，
$$
        M_{ij}^a\ge\frac{M_{ii}^a b_j^a}{2 b_i^a}.
                                                                    \tag{3}
$$
这里用 $M_{kk}^a\ge0$ 和 $1-\sqrt{1-x}\ge x/2$。

## 强制加入两点

写 $a_S=h\mathbf1+t\mathbf1_S$，$a_{ij}=a_S+t e_i+t e_j$，$a_{ii}$ 则只加一次 $t e_i$。对角成本记
$$
       D_i^a=(H_{ii}^a+b_i^a)^2/M_{ii}^a .
$$
由随机抽样的方差凸性和[带噪方差式 (8)](virtual.md#加入独立高斯噪声)，
$$
 \begin{aligned}
  \frac hV\operatorname{Var}_\mu\sum_i Y_i^2
   \le \frac CV\mathbb E\bigg[
     t\sum_{i\notin S} D_i^{a_{ii}}+
      h\!\!\sum_{\substack{i\ne j\\i,j\notin S}} R_{ij}^{a_{ij}}\bigg].
 \end{aligned}                                                       \tag{4}
$$
具体地，先在记录集上用辅助源 $a_S$，把原和改为 $p^{-1}\sum_{i\in S} Y_i^2$ 后对抽样平均。将各个端点强制加入，非对角与对角的出现概率分别是 $p^2,p$。在平均这些新增记录时，用[有限个记录的比较](virtual.md#加入独立高斯噪声)撤回它们，源保持为 $a_{ij}$。将其它点的独立抽样写回 $S$ 且要求端点不在其中，仅多出至多 $(1-p)^{-2}$。

### 对角的单点费用

$i\notin S$ 时，$K_{ii}\ge c$，并对任意 $a\ge0$ 有
$$
                   H_{ii}^a\ge c b_i^a .                            \tag{5}
$$
给出细节以处理标记路。第一式来自给定其它自旋后 $i$ 点密度与球面先验可比。第二式只需 $a=e_k$。给定除 $X,W$ 外的完整坐标，在 $W_i W_k$ 的条件圆周配对中把这对标签规定为 $Z$，不改变读数。再添 $W_i^2$，只让这两条新腿在 $i$ 彼此相接。若 $r_i$ 是角半径，$n_i$ 是原配对在 $i$ 的对数，代价为 $r_i^2/(2+2n_i)$。

在上述带标签的质量中，$n_i$ 的一阶矩不超过总质量的固定倍。把 $i$ 处所有入边及场的角系数同时加倍即可控制该矩，角配分之比有界。为见 $W_iW_k$ 的读数本身至多变大固定倍，给定角的绝对坐标，$W$ 符号为零场 Ising。其偶源展开中每条入边的 $\tanh$ 权之比至多二，公共的 $\cosh$ 及未改动部分只费固定倍。$X$ 符号配分的局部改变也有一致上界，$k=i$ 时甚至不用偶源。另在 $i$ 未记录时，$r_i^2\ge1/2$ 部分占带标签质量的固定正比例。事实上给定其它点的可见量后，该点的平面外坐标先验赋此区间统一正质量，平面外作用在此点仅有界改变。角配分乘 $W_iW_k$ 读数的展开在 $r_i$ 上非负且非降，故同样的比例下界仍成立。合并两件事，保留 $r_i^2\ge1/2$ 及 $n_i$ 有界的部分，即得 (5)。

由 (5) 和 $M_{ii}^{a_{ii}}\ge t H_{ii}^{a_{ii}}$，有
$$
                  t D_i^{a_{ii}}\le C b_i^{a_{ii}}.                  \tag{6}
$$

## 两个抽样上尾

对每个 $i$ 有非负随机量 $\epsilon_i$，满足
$$
   b_i^{a_{ij}}\le C(m_i+t\ell)+\epsilon_i\quad\text{对所有 }j,\qquad
                    \mathbb E\epsilon_i^2\le C h^{20}.              \tag{7}
$$
对每对端点，另有 $\delta_{ij}\ge0$，使
$$
  R_{ij}^{a_{ij}}\le C R_{ij}^{h\mathbf1}
               + C K_{ij}(\ell+\delta_{ij}),\qquad
           \frac hV\mathbb E\sum_{ij}K_{ij}\delta_{ij}\le C h^{10}.
                                                                    \tag{8}
$$
证明沿用[两项抽样尾](../center/thinning.md#两项抽样尾)。给定平面外全部坐标，用帽号表示条件角图的量，$S$ 仍独立。对非负确定权 $d_k\le1$，由 $\mathbb E e^{\sum_{k\in S} d_k}\le e^{2p\sum d_k}$，
$$
    \Pr\left(t\sum_{k\in S}d_k>2h\sum_kd_k+t s\right)\le e^{-s}.
$$
先取 $d_k=\widehat K_{ik}$，阈值 $s=C_0\ell$ 足够大，新增端点至多多两次 $t$。正部的条件二次矩至多 $C h^{20}$。给定 $S,U_S$ 取均值即得 (7)。再取 $d_k=\widehat H_{ij}^{e_k}/(2\widehat K_{ij})\le1$，若分母为零则取零，得
$$
             H_{ij}^{a_{ij}}\le C H_{ij}^{h\mathbf1}
                                + C t K_{ij}(\ell+\delta_{ij}).
$$
这里 $K_{ij}\delta_{ij}$ 是给定 $S,U_S$ 后对 $\widehat K_{ij}$ 乘上述超额正部（以 $t$ 为单位）的条件平均。因 $h\sum_j\widehat K_{ij}\le1$，所写积分界成立。当第一项较大时，分母只留 $M_{ij}^{h\mathbf1}$。第二项较大时，用 $M_{ij}^{a_{ij}}\ge t H_{ij}^{a_{ij}}$。即得 (8)。

## 划分端点

令 $E_i=\{|m_i-M|>M/2\}$，称其余为正常端点。由[条件均值的界 (6)](posterior.md#带噪记录及带权平方和)，
$$
     \Pr(E_i)+M^{-1}\mathbb E[m_i\mathbf1_{E_i}]
       \le C P_0+o_V(1),\qquad P_0=p M^{-6}\ell^2 .                 \tag{9}
$$
以下所有费用均指 (4) 乘 $M$ 后的费用。

若第一端点 $i$ 异常，(6)、(7) 给对角费用至多 $C M^2P_0+C h^5+o_V(1)$。非对角用 (8)。其第一项用商的凸性细化到条件圆周，
$$
    R_{ij}^{h\mathbf1}\le
           \mathbb E[\widehat R_{ij}^{h\mathbf1}\mid S,U_S].
$$
在每一份圆周图上有
$$
       h\sum_j\widehat R_{ij}^{h\mathbf1}\le\tfrac12\widehat m_i .
$$
这由[条件圆周的三项估计 (4)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/rotation.md#一条件圆周的三个读数)直接得到，因 $\widehat R_{ij}\le\widehat m_i\widehat H_{ij}/(2\widehat A_i)$，且 $h\sum_j\widehat H_{ij}=\widehat A_i$。对 (8) 其余项用 $h\sum_j K_{ij}=m_i$，故所有 $E_i$ 项合计至多
$$
                C M^2\ell P_0+C h^5+o_V(1).                        \tag{10}
$$
$\epsilon_i>M$ 的正常端点也可用同一估计，概率至多 $C h^{20}/M^2$，只多付 $C h^5$。

以下 $i$ 正常且 $\epsilon_i\le M$。用 (7) 得 $b_i^{a_{ij}}\le C M$。对角分母至少为 $A_i\ge c M^4$，故对角费用至多 $C t/M$。对非对角，因 $j\notin S$，由 (5) 有 $b_j^{a_{ij}}\ge c(m_j+t)$。由 (3)，
$$
       M R_{ij}^{a_{ij}}\le C\frac{K_{ij}^2}{m_j+t}.                \tag{11}
$$
若第二点 $j$ 也正常，则还有
$$
       M R_{ij}^{a_{ij}}
        \le C M^2 K_{ij}\frac{H_{ij}^{a_{ij}}}{A_i^\circ},
          \qquad A_i^\circ=M_{ii}^{a_S+t e_i}.
                                                                    \tag{12}
$$
确实分母至少为 $c A_i^\circ$，再把一份 $H$ 用 (4) 的条件矩上界控制。这里有统一的行估计
$$
       h\sum_{\substack{j\ne i\\ j\notin S}} H_{ij}^{a_{ij}}
                  \le A_i^\circ+ C t m_i\le C A_i^\circ .           \tag{13}
$$
除 $t e_j$ 外的源对所有 $j$ 相同，和由 $A_i^\circ$ 支付。额外项用 $H_{ij}^{e_j}\le 2 K_{ij}^2$，$h\sum_j K_{ij}^2\le m_i$ 及 $t\le M^3$。

## 块平均和块内差

取
$$
               r=c_0\,\frac{u^8}{M^2\ell},
$$
$c_0$ 足够小。因 $M\ge u^2$，有 $r\ell\le c_0 M^2$。用[带权平方和 (7)–(9)](posterior.md#带噪记录及带权平方和)的块平均 $Q$，$P=I-Q$，及块均值受控的并集 $D$。剔除 $i,j$ 有一处不在 $D$ 或 $(Q K Q)_{kk}>C r\ell$ 的情形，$k=i,j$。其费用用 (11)、$m_j+t\ge t$ 并对另一点求和，至多 $C h^5+o_V(1)$，因为 $h\sum_jK_{ij}^2\le1$，而剔除概率可取 $C h^{10}+o_V(1)$。

若 $j$ 正常，分解
$$
                     K=Q K Q+P K+Q K P .
$$
首项在保留端点至多为 $C r\ell$，由半正定性及对角界。若 $K_{ij}\le 2|(QKQ)_{ij}|$，按 (12)、(13)，合计至多 $C M^2 r\ell$。否则用 (11)，将 $K_{ij}^2$ 换为后两项模平方和的八倍。$P K$ 项由 (7) 首行至多为 $C p/r^2$。$Q K P$ 项用 $m_j+t\ge M/2$ 及 (7) 次行，至多为
$$
                C p/r^2+C h/(M r)+o_V(1).
$$

若 $j$ 异常，改用 $K=Q K+P K$。首项由 Cauchy 至多为 $\sqrt{(Q K Q)_{ii} K_{jj}}\le C\sqrt{r\ell}$。若 $K_{ij}\le 2|(QK)_{ij}|$，在 (11) 留一份 $K_{ij}$，按 $i$ 求和后用
$h\sum_i K_{ij}/(m_j+t)\le1$。故此部分至多为 $C\sqrt{r\ell}P_0+o_V(1)$。余下仍用 (7) 首行，至多 $C p/r^2$。此步仅在输出端分块，避免对异常的第二端点使用 $m_j\ge M/2$。

## 积分

综上，(2) 左边至多为常数乘
$$
    \frac tM+ M^2 r\ell+\frac p{r^2}+\frac h{M r}
                 +(\sqrt{r\ell}+M^2\ell)P_0 + h^5+o_V(1).
$$
前三项分别为 $u^8,c_0u^8,c_0^{-2}u^5 M^3$。第四项为 $c_0^{-1}u^{21}M/\ell$。两项异常费用为常数倍的 $u^{25}/M^8,\ u^{21}\ell/M^5$，由 $M\ge u^2$ 均至多为 $C u^8$。这就给出 (2)。

记有限体积的二次谐波为 $A_L=1-N\mu Y_i^2$。用 $\operatorname{Var}\sum_i X_i\le VM/h$ 和 Cauchy，
$$
           h|A_L'(h)|\le C(u^4+u^{5/2} M^{3/2})+o_V(1).
$$
在体磁化 $M(h)>u(h)^2$ 的每个开分支的紧子区间上先在有限环面积分，再送体积无穷。正场磁化连续，有限体积磁化随场不减并逐点趋于体磁化，故充分大体积在这些紧区间上满足前提。若分支左端 $b>0$，则 $A(b)\le M(b)^2=u(b)^4$，上界来自 (4) 的同点式在空记录下应用。若 $b=0$，由零磁化及[撤场选态](../../../ising-to-o-n/work/continuity/face.md)得 $A(0+)=0$。对任一固定 $q>0$，$\int_0^h u(s)^q\,ds/s\le C_q u(h)^q$。故
$$
        M(h)^4\le A(h)
                  \le C[u^4+u^{5/2} M(h)^{3/2}].
$$
当 $M(h)\le u(h)^2$ 时也由 $A(h)\le M(h)^2$ 成立。两种情形都给 (1)。将 (1) 代回最后一式还得到 $A(h)\le C u(h)^4$。

本页未证明磁化率发散点以外的磁化下界。与[各向同性状态方程](pressure.md)结合，任一零磁化温度均有易轴磁化上界 $m(s)\le C_\epsilon s^{1/28-\epsilon}$，$\epsilon>0$ 任意。该方向不能代替弱易轴有序的证明。
