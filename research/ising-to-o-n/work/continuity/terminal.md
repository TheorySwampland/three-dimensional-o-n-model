# 共端点比较的路径端部公式

考虑[完全标记矩阵](trace.md)中的共端点情形，第一点为 $0$。取 $n$ 阶对称正定逆 $M$ 矩阵 $A$，$d=2\alpha>0$。先假定 $A$ 的元素严格正。按该文对角归一化使 $A_{0j}=1$，写 $I=\{1,\ldots,n-1\}$，
$$
        A_{II}=\mathbf1\mathbf1^{\mathsf T}+U,\qquad
        U=(D_{II})^{-1},\quad D=A^{-1}.
$$
$U$ 非负且 $U^{-1}\mathbf1\ge0$。下面只用 $I$ 上的部分置换。

## 部分置换的概率

在 $I$ 上取一批有向边，每点入度和出度各至多一，可含自环。因此分量为有向圈或有向路径，孤点计一条路径。记 $c$ 为圈数、$p$ 为路径数。在 $i$ 处记
$$
                 F_i=2-\deg^+(i)-\deg^-(i).
$$
这是路径端点数，孤点取二，$\sum_i F_i=2p$。取概率正比于
$$
                   \alpha^c(\alpha+1)_p
                      \prod_{(i,j)\text{ 是所取的箭头}} U_{ij},           \tag{1}
$$
$(q)_p=q(q+1)\cdots(q+p-1)$。记 $T=d+2+\sum_i F_i$，$B=\mathbf1\mathbf1^{\mathsf T}+U$。

**公式。** 用 $C$ 表示[两边混合导数](trace.md#只需完全标记矩阵)。对任意 $i,j\in I$，
$$
 \boxed{\begin{aligned}
 C_{0i,0j}={}&(2+U_{ij})\,\mathbb E T
     -\sum_{v\in I} U_{iv}U_{jv}\,\mathbb E F_v
     +\operatorname{Cov}((BF)_i,(BF)_j).
 \end{aligned}}                                                       \tag{2}
$$
一次导数为 $M_{0i}=d+2+\mathbb E(BF)_i$。(2) 减去的量只用一端的统计，并没有任何独立路径假设。

## 以根向量为条件

先取正整数 $d$。未加标记时，各行自旋可写成
$$
             X_0=Z,\qquad X_i=Z+Y_i\quad(i\in I),
$$
其中 $Z$ 为标准 $d$ 维高斯，$Y$ 的 $d$ 列相互独立且协方差为 $U$，并与 $Z$ 独立。置 $s=|Z|^2$。对向量 $b=(b_i)$，记
$$
           P(b,s)=\mathbb E_Y\prod_{i\in I}|b_i Z+Y_i|^2.
$$
有展开
$$
      P(b,s)=2^{|I|}\sum
          \alpha^c (s/2)^p\prod_i b_i^{F_i}\prod_{i\to j} U_{ij}.         \tag{3}
$$
求和正是 (1) 中的对象。可在
$$
 \mathbb E_Y\exp\!\left(\tfrac12\sum_i t_i |b_i Z+Y_i|^2\right)
  =\det(I-U D_t)^{-\alpha}
        \exp\!\left(\tfrac{s}{2} b^{\mathsf T}D_t
                    (I-U D_t)^{-1} b\right)
$$
中取 $\prod_{i\in I}t_i$ 的系数，其中 $D_t$ 为各 $t_i$ 组成的对角矩阵。行列式因子取对数给有向圈，另一指数给有向路径。因各变量只取一次，所有分量顶点互不相交，孤点来自长度为零的路径。这也说明路径的两个方向均应计入，而自环只有一种。

根点再乘 $s$，将 $s$ 按原 $\chi^2_d$ 先验积分。除去公共因子，$s(s/2)^p$ 的积分给 $(\alpha+1)_p$，即 (1)。给定部分置换，$s$ 的条件律恰为 $\chi^2_T$，均值为 $T$、方差为 $2T$。

## 两次求导

在完全标记的高斯积分中添上
$\exp(\sum_{i\in I} h_i Z\cdot X_i)$，记归一化积分为 $L(h)$。只用零点附近的 $h$。给定 $Z$，移动 $Y$ 的均值，$b$ 变为 $\mathbf1+U h$，外面多一个因子 $\exp(s\sum_i h_i+s h^{\mathsf T} U h/2)$。因此
$$
        L(h)=\mathbb E\left[
          e^{s(\sum_i h_i+h^{\mathsf T}Uh/2)}
                   \prod_v(1+(Uh)_v)^{F_v}\right].                     \tag{4}
$$
右边先按 (1) 再抽 $s$。对被积函数取对数，在零点的梯度为 $s\mathbf1+U F$，Hessian 矩阵为 $s U-U\operatorname{diag}(F)U$。对 $\log L$ 求二阶导还需加梯度的协方差。先给定部分置换留下的协方差是 $2\mathbb E T\,\mathbf1\mathbf1^{\mathsf T}$，再取条件均值的协方差是 $\operatorname{Cov}(BF)$，得到 (2)。此处 $B F=U F+2p\mathbf1$。和[公共指标归约](trace.md)一样，(2) 两边都是 $d$ 的有理函数，故可延至所有正实数。

## 与指标数无关的正性区域

取 $d\ge1$，令 $k=|I|\ge1$，并置
$$
 A_*=\max_{v,w}U_{vw},\quad R_*=\max_v\sum_w U_{vw},\quad
 b_*=R_*+|\alpha-1| A_*,\quad q=\alpha+k+1.
$$
下述估计的路径部分只用 $U$ 逐项非负、对称。记 $u_i$ 为 $U$ 的第 $i$ 行，$U^2$ 为通常矩阵乘积。

**定理。** 若 $12b_*<q$，置 $\lambda=1-12b_*/q$，则
$$
 \boxed{\quad
 C_{0i,0j}\ \ge\ 2(2+U_{ij})(q-b_*)
                 -2(U^2)_{ij}-\frac{\|u_i-u_j\|_2^2}{\lambda}.
 \quad}                                                              \tag{5}
$$
特别地，条件
$$
           b_*\le q/24,\qquad
           \max\{\|u_i\|_2^2,\|u_j\|_2^2\}\le q-b_*                   \tag{6}
$$
足以保证 $C_{0i,0j}\ge0$。这里第二条只看两行。事实上
$2(U^2)_{ij}+\lambda^{-1}\|u_i-u_j\|^2\le
\lambda^{-1}(\|u_i\|^2+\|u_j\|^2)$，
因 $\lambda\le1$ 且 $U$ 非负。比如对于任意阶、任意 $d\ge1$，若全部 $U_{ii}\le1/24$，则由 $U_{ij}\le U_{ii}$ 立即有 (6)。允许更大的个别元素。例如在 $d$ 固定时，若最大行和为 $o(\sqrt k)$，则全部共根比较自充分大阶起成立。

### 部分置换的增删

写 $H$ 为一份部分置换，$p=p(H)=k-|H|$，$|H|$ 是已占箭头数。每条已占箭头以速率一删除。对可加入的 $e=(v,w)$，即 $v$ 尚无出边且 $w$ 尚无入边，令
$$
 b_H(e)=\frac{A_H(e)}{\alpha+p},\qquad
 A_H(e)=U_{vw}\begin{cases}
 \alpha,&\text{加入后闭合一圈},\\
 1,&\text{否则}.
 \end{cases}
$$
不可加入时均取零。加入一条边让路径数减少一，即使新成一个圈也一样。故 (1) 就是这条链的可逆概率。在正权状态上它不可约，因为可以退到空图再逐步添回任一正权图。若没有任何正权箭头，则以下方差结论直接成立。

恰有 $p$ 个可能出发点，各自只有一个闭圈目标。因而
$$
        \sum_e A_H(e)\le b_*p,\qquad
        \sum_e b_H(e)\le b_* ,\qquad
        \mathbb E|H|=\mathbb E\sum_e b_H(e)\le b_* .                  \tag{7}
$$
最后用平稳时增删的平衡。特别 $\mathbb E T\ge 2(q-b_*)$。

若 $H'=H+\{a\}$ 是一次合法添加，则
$$
       \sum_e |A_H(e)-A_{H'}(e)|\le 2R_*+3|\alpha-1|A_*\le3b_* .
$$
基础权 $U_{vw}$ 上至多去掉一个起点行与一个终点列。闭圈修正只可能失去原有两条路径的闭合边、再得到合并路径的一条闭合边。若添加本身闭圈，只有该条路径退出。因此
$$
 \sum_e |b_H(e)-b_{H'}(e)|
      \le\frac{3b_*}{\alpha+p}
          +\frac{b_*(p-1)}{(\alpha+p)(\alpha+p-1)}
      \le\frac{4b_*}{\alpha+p}.                                      \tag{8}
$$

### 随路径数变化的相邻距离

记链的生成元为 $\mathcal L$，任取非恒定实特征函数 $\mathcal L f=-\zeta f$。给从 $p$ 条路径变为 $p-1$ 条的相邻步长
$$
                           \ell_p=(\alpha+p)^{-1}.
$$
将 $f$ 乘常数，使所有相邻差绝对值至多为对应步长，且某一组 $H'=H+\{a\}$ 取到 $f(H')-f(H)=\ell_p$。对这一组估计
$\mathcal L f(H')-\mathcal L f(H)$。

* 单在 $H'$ 中删 $a$ 给 $-\ell_p$。同时删除任何一条共有边，所得两状态仍相邻，故共有删除的总贡献至多 $(k-p)(\ell_{p+1}-\ell_p)$。
* 相同箭头的两个加入速率先取最小值作共同加入。$p\ge2$ 时总贡献至多 $b_*(\ell_{p-1}-\ell_p)$。余下的单边加入，用 (8) 及每次函数增量至多 $\ell_{p-1}$，总贡献至多 $4b_*\ell_{p-1}/(\alpha+p)$。若 $p=1$，则只有 $H$ 能加入，总贡献至多 $b_*\ell_p$。

当 $p\ge2$，除以 $\ell_p$ 后两类加入总共至多 $5b_*/(\alpha+p-1)$，故至多 $12b_*/(\alpha+p+1)$，这里用 $\alpha\ge1/2$。当 $p=1$ 而 $\alpha$ 很大时，改用 (7) 第一式，加入贡献除以 $\ell_p$ 至多 $b_*/(\alpha+1)$，仍满足后一界。由是
$$
 -\zeta\le -1-\frac{k-p}{\alpha+p+1}+
                            \frac{12b_*}{\alpha+p+1}
             =-\frac{q-12b_*}{\alpha+p+1}\le-\lambda .
$$
所以谱隙至少为 $\lambda$。此论证没有将典型状态以外的短路径数状态略去。

### 方差及共根比较

对 $w\in\mathbb R^I$，用刚才的谱隙及可逆性，将 Dirichlet 形式写成只含删除的一半方向，得到
$$
 \lambda\operatorname{Var}(w\cdot F)
     \le\mathbb E\sum_{(v,u)\in H}(w_v+w_u)^2
     \le 4\|w\|_2^2.                                                 \tag{9}
$$
第二步用入度、出度都至多一。取 $w=u_i-u_j$，利用
$$
 \operatorname{Cov}((BF)_i,(BF)_j)
        \ge-\tfrac14\operatorname{Var}((BF)_i-(BF)_j)
        =-\tfrac14\operatorname{Var}(w\cdot F),
$$
并对 (2) 的负项用 $F_v\le2$。结合 (7)、(9) 就是 (5)。

## 适用范围

这里归一化后的 $U$ 是公共根以外的条件协方差。若 $U$ 很大，(9) 可能不足以利用 (2) 的消去，尤其当两行几乎不交且各有很大的峰。另一方面，[固定半径极限](trace.md#只要共端点时)中每个原自旋都要配很多近乎重合的标记，不能假设 (6) 对目标序列自动成立。因此这还不排除[普通中心的共端点负响应](../switch/spoke.md)。
