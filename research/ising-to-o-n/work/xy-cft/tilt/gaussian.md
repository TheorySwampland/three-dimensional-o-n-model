# 两端白噪声的中间回避只付精度的多项式

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 的 $\beta_\chi$，假设[非零全格距磁极限 W](../normalization.md)和[标准柱曲率 H](../../os/vector/twist.md)。格半径 $r\ge1$，$a_r^2=E(s_0\cdot s_{r e_1})$，$\chi_r=\sum_{x\in Q_r}E(s_0\cdot s_x)\asymp r^3a_r^2$。取固定实数
$$
                    2<p<\frac{3}{2\Delta}.
$$
以下只需此非空区间。在一张真报告上同时测两个体积，条件互信息可由[普通桥的相对回避](../fractal/series.md#保留全格端距单位的取盒界)控制，不再为端点支付原格的 $R^4$。需要两端各已有一份较高精度的屏蔽。首先处理靠近真实硬边界的报告。

## 给任意真实边界的空间平均

在 $Q_{4r}$ 的最外层给定任意真角，在内点按任意确定表读出
$$
                  Y_i=\sqrt{\lambda_i}\,s_i+W_i ,
                 \qquad 0\le\lambda_i\le\lambda .
$$
各 $W_i$ 为独立标准二维高斯。没有要求读数位置到边界留空带。令 $m_i=E[s_i\mid Y]$，边界参数省略。存在固定 $C<\infty,\epsilon>0$ 使
$$
      \boxed{\qquad
        \lambda\chi_r\le\epsilon
              \ \Longrightarrow\
               \sum_{i\in Q_r}E|m_i|^p\le C r^3 a_r^p .
            \qquad}                                                 \tag{1}
$$
对有限个实数组成的矩阵约定 $\ell^p$ 为全部元素的 $p$ 次幂求和再开 $p$ 次根。令
$$
            M_{ij}=E[s_i s_j^{\mathsf T}\mid Y],\qquad
            C_{ij}=M_{ij}-m_i m_j^{\mathsf T}.
$$
在任何同一批位置组成的方阵上逐报告有
$$
             \|m\|_{\ell^p}^2\le\|M\|_{\ell^p},\qquad
             \|C\|_{\ell^p}\le2\|M\|_{\ell^p}.                      \tag{2}
$$
因为 $M\succeq mm^{\mathsf T}$，取任一 $\ell^{p/(p-1)}$ 单位向量 $v$，有 $(v^{\mathsf T}m)^2\le v^{\mathsf T}Mv\le\|M\|_{\ell^p}$。这一步容许 $p$ 不是偶数。

用归纳法。设更小整数半径 (1) 均有常数 $K\ge1$，还没有选择 $\epsilon$。先证在 $Q_{2r}$ 的方阵上
$$
              E\|M\|_{\ell^p}^p\le C_0 K^2 r^6 a_r^{2p}.           \tag{3}
$$
按 $l\le|i-j|_\infty<2l$ 二进分档。$l\ge128$ 时取 $b=\lfloor l/64\rfloor$，以半径 $b$ 盒覆盖 $Q_{2r}$，中心仍取在其中且间距至少 $b$。每个盒在此档只配有界多个盒，每一相配的两盒放大到 $4b$ 后仍互不相邻，严格落在 $Q_{4r}$ 内。$b<r$。

对一对相配盒，进一步给出这两个放大盒内部以外的全部真角，按条件 Jensen 估计 $M$ 的元素。在新记录上，两个原盒的二点矩阵恰为两张各自局部均值的外积。由于给定外部真角后内部两次实际观测独立，对所有相配位置的 $p$ 次方相加，按 (1) 归纳上界为 $(K b^3 a_b^p)^2$。这里 $\lambda\chi_b\le\epsilon$。所以每档总量至多
$$
                     C K^2 r^3 l^3 a_l^{2p} .
$$
有界距离及重合点用 $C r^3$。因为 $3-2p\Delta>0$，由正规变化和 Potter 估计相加即得 (3)。

现在先给 $Q_{2r}$ 外的全部旧报告，在 $Q_{2r}$ 内用独立布朗运动读
$$
                dZ_j(t)=\sqrt{\lambda_j}s_j\,dt+dB_j(t),
                              \qquad 0\le t\le1 .
$$
时刻零时 $i\in Q_r$ 的预测模至多 $C a_r$。再给定外部真角后由[一荷正边界](../crown.md)即知，随后取条件平均。各时刻的条件协方差记为 $C_{ij}(t)$，此时等价于用原表的内精度乘 $t$。按[真实条件平均鞅](../pressure/covariance.md#各给出对侧的整条路径)，$i$ 点预测的布朗系数是 $\sqrt{\lambda_j}C_{ij}(t)$，布朗运动取实际创新。用 BDG 及 Hölder，
$$
 \begin{aligned}
       \sum_{i\in Q_r} E|m_i|^p
        &\le C r^3 a_r^p+
               C \lambda^{p/2}r^{3(p/2-1)}
                    \int_0^1 E\|C(t)\|_{\ell^p(Q_{2r}^2)}^p dt\\
        &\le r^3 a_r^p
                       \big(C_1+C_2(\lambda\chi_r)^{p/2}K^2\big).
 \end{aligned}
$$
最后一步分别用 (2)、(3) 而没有对两个预测的乘积求更高阶矩。先取 $K\ge2C_1$，并纳入有界小半径的平凡常数，再取 $C_2\epsilon^{p/2}K\le1/2$，即完成归纳。

## 两端分区的额外资料

取 $A,B\subset Q_{MR}$，中间一批位置 $S$，三者两两间距至少 $gR$，$0<g\le1$，$M$ 固定。记 $\mathcal D$ 为 $S$ 上的一张完整真角表。可允许在 $S$ 上另有逐点双轴高斯报告，其余位置不读。$A,B$ 上各给一张逐点双轴高斯报告 $Y_A,Y_B$，精度各点至多 $T/\chi_R$，所有噪声独立。下文只需中间 $\mathcal D$ 的支撑和读数位置与 $A,B$ 间隔。另记 $H_*=2+T+1/g$。

将两端精度分别乘 $u,v\in[0,1]$，给三套记录后的矩阵沿用 $M_{ij},C_{ij}$，$i\in A,j\in B$。有固定常数 $b,C$，对全部 $u,v$，
$$
        \frac1{R^6}\sum_{i\in A,j\in B}
               E\left(\frac{\|C_{ij}\|_{\rm HS}}{a_R^2}\right)^p
                            \le C H_*^b .                             \tag{4}
$$
此处甚至可有 $S$ 内的任意私有报告。取 $r=\lfloor cR H_*^{-b_0}\rfloor$，$b_0$ 充分大且 $c$ 充分小，由 $\chi_r/\chi_R\le C (r/R)^{(3-2\Delta)/2}$ 保证 $T\chi_r/\chi_R\le\epsilon$，且 $16r<gR$。若 $r<1$，则 $R$ 已是 $H_*$ 的多项式，平凡界够用。按半径 $r$ 盒有界重叠覆盖 $A\cup B$，中心取在所给集合。对中心距不超过 $12r$ 的盒对改为在它们的并上用 (3)，必要时起初就为半径 $16r$ 预留同样的精度和间距。其余盒对按 (3) 证明中的独立外积估计即可。因此在 $A\cup B$ 上 $E\|M\|_{\ell^p}^p\le C R^6 a_r^{2p}$，由 (2) 及 $a_r/a_R$ 的幂上界得 (4)。

取中间 $\mathcal D$ 为 $S$ 上的全部真角，$S$ 允许由公开的随机计划选择，与真角和噪声独立，计划也给出。记 $\mu_{ij}$ 为零场普通桥，质量按自由复二点 $G(i,j)$ 计。设对所有 $i\in A,j\in B$ 有
$$
                E_{\rm 计划}\mu_{ij}\{\gamma\cap S=\varnothing\}
                                         \le \xi\,G(i,j).
$$
则
$$
      \boxed{\qquad
           I(Y_A:Y_B\mid\mathcal D)\le C H_*^{b'}\xi^\theta ,
                       \qquad\theta=\frac{p-2}{p-1}>0 .
             \qquad}                                                \tag{5}
$$
确实由[真实逐路消元](../../continuity/noisy-path.md#一条带削弱参数的路)及[原格真实避开](../fractal/screen.md#真角高斯与混合表)，任意两端精度下
$$
     E\|C_{ij}\|_{\rm HS}\le C E_{\rm 计划}\mu_{ij}
                          \{\gamma\cap S=\varnothing\}
                     \le C \xi\,G(i,j)\le C H_*^{b_1}\xi\,a_R^2 .
$$
这里只丢掉 $A,B$ 报告对应的额外非负杀死率。上式与 (4) 在位置计数和概率乘积下插值，给
$$
            \frac1{R^6 a_R^4}\sum_{i\in A,j\in B}
                 E\|C_{ij}\|_{\rm HS}^2\le C H_*^{b_2}\xi^\theta .
$$
由两次高斯互信息导数或[两张表的条件协方差积分](../pressure/covariance.md)有
$$
     2 I(Y_A:Y_B\mid\mathcal D)
                =\int_0^1\int_0^1
                      \sum_{i\in A,j\in B}
                     \lambda_i\lambda_j E\|C_{ij}(u,v)\|_{\rm HS}^2
                    \,du\,dv .
$$
例如先给定 $\mathcal D$，按 $u$ 微分 $2I(Y_A:Y_B\mid\mathcal D)$，得用与不用 $Y_B$ 时对 $\sqrt{\lambda_i}s_i$ 预测平方的差之和。再给定当前 $Y_A$，按 $v$ 用上述鞅等距，即得混合项。两坐标轴上互信息均为零。用 $\chi_R\asymp R^3a_R^2$ 即得 (5)。

## 从两端已有的磁屏蔽接到全真端

若 $P,Q$ 为两真端，$Y_A,Y_B$ 分别支在从两端向中间的两个缓冲壳中，先有
$$
         I(P:\mathcal D,Y_B,Q\mid Y_A)\le\epsilon_A,\qquad
         I(Q:\mathcal D,Y_A,P\mid Y_B)\le\epsilon_B .
$$
只须每份报告将本侧真端同包含其余资料的对侧完整真角隔开，后者的私有处理即得这两式。链式法则给
$$
 \boxed{\qquad I(P:Q\mid\mathcal D)
       \le \epsilon_A+\epsilon_B+C H_*^{b'}\xi^\theta .\qquad}          \tag{6}
$$
事实上先在 $P$ 一侧补 $Y_A$，分出 $I(P:Q\mid Y_A,\mathcal D)$；再对剩下的 $I(Y_A:Q\mid\mathcal D)$ 在 $Q$ 侧补 $Y_B$，分出 $I(Y_A:Q\mid Y_B,\mathcal D)$。两项分别由 $\epsilon_A,\epsilon_B$ 上盖。

尤其 $\mathcal D$ 中可**同时**加入与 $A,B$ 保持同样间隔的逐点双轴高斯报告，位置与精度由计划指定。对 (5) 保留的桥仍只要求避开真角位置，额外报告只是又一项可丢的剂量。于是[正比例壳按前缀比较](../fractal/near.md#从同一张逐点高斯表私有生成)时，用以往各带的**实际逐点高斯**作 $V$，把它和当前带的真盒一起列为 $\mathcal D$，可直接对完整两真端使用 (6)。较高精度的 $Y_A,Y_B$ 只需在整叠中间带以外的两个缓冲壳上给出，不必围绕每道小带重复设置。

若 $H_*$ 只是取盒尺度比 $N$ 的固定幂，普通桥相对回避的任意负幂足以使 (6) 末项也有任意负幂。此处没有改进小盒到硬端的比较，亦未假定已有的两个缓冲壳可以随意变薄。
