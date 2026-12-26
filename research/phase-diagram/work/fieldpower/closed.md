# 用未缩短的反向区间作分母

研究推导，待复核。取[区间递推](interval.md)中的同阶序列，$u=M^{1/5}$，$h\asymp u^{11}$。沿用该文两种 $Z_{pq}$ 及增量 $d_{pq}$。在正向和反向都使用**包括两个端点**的分母，
$$
          L_{pq}=d_{pq}/Z_{q,p}\quad(p\ne q),\qquad L_{pp}=0 .
$$
用 $G$ 表示原有限图的横向单轴二点。则取下列同一组项，两张表均有
$$
 \boxed{\qquad
   \Pr_\sigma\left\{
      \sum_{\substack{p\ne q,\ |x_p-x_q|_\infty>u^{-1}\\
                          G_{x_p x_q}\le u^{1/2}}}L_{pq}^2
                           \ge c\log(1/u)\right\}\ge c .
           \qquad}                                                  \tag{1}
$$
两次下界仍可取同一正概率事件。这里无需估计去掉一次访问后反向分母的下降比例。用的是一个逐段小增量界，再把可能的两项相互依赖放回递推。

## 只保留小的角相关

先舍去 (1) 求和号外的项。所涉位移个数至多为 $O(u^{-3})$。确实，$s=M/h\asymp u^{-6}$，体积 $V\gtrsim s/M^2$。后者由
$$
           (M-hM')/h
           =\sum_j (M^2-\langle z_i z_j\rangle)\le V M^2
$$
及[同阶假设](bridge.md#按实际导数选择访问)即得。[周期高斯支配](../../../ising-to-o-n/work/continuity/periodic.md#从等长到连续)在非零频率给 $\widehat G(k)\le C |k|^{-2}$，固定同一正场不影响梯度支配，见[正场的说明](../../../ising-to-o-n/work/continuity/variable.md)。零频率是 $s$，故由 Hausdorff–Young，
$$
       \left(\sum_j G_{ij}^4\right)^{1/4}
          \le \left(V^{-1}\sum_k|\widehat G(k)|^{4/3}\right)^{3/4}
          \le C .
$$
因此 $G_{ij}>u^{1/2}$ 的点至多 $C u^{-2}$ 个。[区间增量 (1)](interval.md#端点读数)说明上述舍去项逐行相加后的平方和期望至多为 $C u$。

对剩下的一段加入取 $i=x_p,j=x_q$，写 $a$ 为当前活动平方半径，$v$ 为正在归入 $a_j$ 的长度。用[区间角读数](../pressure/interval.md#对全体区间求和)中的 $U=C(1,-1)$ 和 $V_{ij}=C(2,-2)$，均未乘回半径。再舍去段内 $U>t$ 的部分，$t=u^{1/1000}$。所得增量记为 $\widetilde d_{pq}$。以下证明
$$
   \mathbb E_\sigma\sum_p\left(\sum_{q\ne p}
                   (d_{pq}-\widetilde d_{pq})\right)^2\le C u ,
            \qquad
   \max_{p,q}\widetilde d_{pq}\le C t^{1/2}.                        \tag{2}
$$
先前已舍去的项令 $\widetilde d_{pq}=0$。

第一式仍可按[单方向增量的平方](interval.md#附近的全部释放)逐项上估 $Z^2$ 的增量。导数满足 $0\le\partial_j Z^2\le C r_j^{-2}$，$r_j=\sqrt{a_j}$。取整数 $k\ge2$，由[反号超模](../pressure/cross.md#两处的反号比较)和 $C(k,-k)\ge U^{k^2}$，
$$
          T_{ij}\mathbf1_{\{U>t\}}
                  \le C t^{-k^2}[C(k,-k)-C(k,k)] .
$$
用[接回两条路径后指定跨线数的式 (4)](../pressure/interval.md#指定跨线数)，差中至少有一条跨线，故
$$
   P_i^\circ(w_j T_{ij}\mathbf1_{\{U>t\}}\partial_j Z^2)
       \le C_k t^{-k^2} M^2 G_{ij}(G_{ij}+M^2)^{k-1}.
$$
由[顺序释放式 (5)](bridge.md#相反的释放顺序)对一段上的非负函数积分，右侧求和后除以 $hM$。在 $G_{ij}\le u^{1/2}$ 的部分，上界至多为
$$
       C_k t^{-k^2} s^2 (2u^{1/2})^{k-1}.
$$
取 $k=40$ 给 $O(u^{59/10})$。两种方向用反向对称性即可。

## 小相关时的单次增量

在 $i\ne j$ 时有
$$
         0\le \partial_j m_i^2\le C\min(1,U/a_j),\qquad
         0\le \partial_j Q_i\le C\min(1,U^2/a_j).                  \tag{3}
$$
第一张表用[两处角比较](../pressure/interval.md#对全体区间求和)中的 $X^2W^2\le Q_j V_{ij}$，$V_{ij}\le U^2$。这直接给 $a_j\partial_j m_i^2\le C U$。

对于 $Z^2=Q_i$，按两枚同号角腿分别走到场的展开，$a_j\partial_j Q_i$ 至多是两路在 $j$ 的总访问数的未归一质量乘常数。沿[单图路径时间](../disorder/band.md#读一条带标记的路)依次取走两条路，剩余配分与原配分之比随角键和场强不增，因此只需对已取走的普通键和场腿求导。固定参数在正值处可逐项求导，固定有限图的路径展开有阶乘尾。

把其中一条路径在标记点 $j$ 拆开。从 $i$ 到 $j$ 的一段赋 $Y$ 色，剩余段和另一整条路赋 $X$ 色。新图在 $i,j$ 各有一枚 $Y$ 腿和一枚 $X$ 腿，两枚 $Y$ 腿互连，两枚 $X$ 腿各到场端，读数用单位圆。拆开多一份 $j$ 处的配对分母，复原则按两枚带标号腿的搭档重新接起即可。故上界是单位角的 $\langle X_i Y_i X_j Y_j\rangle$ 配对和乘 $j$ 的一次度数代价。这里可放宽 $X$ 腿的连接限制。由
$$
       8\langle X_i Y_i X_j Y_j\rangle
                      = C(2,-2)-C(2,2)
$$
以及两种荷表中同一底图无跨线项相消，可在保留度数代价时也只取 $C(2,-2)$ 的非负展开。由固定余荷占用矩吸收标记度数，得到 $a_j\partial_j Q_i\le C V_{ij}\le C U^2$。

对两张表，导数的常数上界直接由[单点的解析性](shell.md#两份边际)得到。对于 $Q_i$ 这里用到 $i\ne j$，所以除去 $i$ 的显式半径不会影响对 $a_j$ 的解析性。沿 $U\le t$ 的部分积分，第一张表的 $Z$ 增量至多为 $Ct(1+|\log t|)$，第二张表的 $Z^2$ 增量至多为 $Ct^2(1+|\log t|)$，开方上估 $Z$ 增量。两者都给出 (2) 所需的 $C t^{1/2}$。

## 同一对编号的两次使用

置 $b_{pq}=\widetilde d_{pq}/Z_{q,p}$，于是 $b_{pq}\le L_{pq}$。若 (1) 的平方和已经超过 $\log(1/u)$ 就无需再证。否则将 $b_{pq}>1/2$ 的项继续舍去，至多 $4\log(1/u)$ 项。由 (2) 的逐项界，这批增量总和的平方至多为 $C t\log^2(1/u)$。以 $\widehat b$ 表示最后保留的系数，$D_p$ 表示 $Z_{pp}$ 加全部舍去增量的行和。由 (2) 和[初值估计](interval.md#起点与总量)，除去概率趋零的事件，在所论情形有
$$
                     \sum_p D_p^2\le u^{1/2000}.
$$

对 $p\ne q$ 写 $e=\operatorname{sign}(q-p)$。把两方向的最后一次加入同时代入，
$$
       (1-\widehat b_{pq}\widehat b_{qp})Z_{p,q}
        \le Z_{p,q-e}+\widehat b_{pq} Z_{q,p+e}
               +\delta_{pq}+\widehat b_{pq}\delta_{qp},
$$
其中 $\delta_{pq}=d_{pq}-\widehat b_{pq}Z_{q,p}$。为避免反向舍去项在多行相加，令
$$
    E_p=D_p+\sum_q\widehat b_{pq}\delta_{qp},\qquad
    P_p=\prod_{q\ne p}(1-\widehat b_{pq}\widehat b_{qp})^{-1}.
$$
由 Cauchy，
$$
    \sum_p E_p^2\le 2(1+\|\widehat b\|_{\rm HS}^2)\sum_p D_p^2,
        \qquad
    \prod_p P_p\le \exp(2\|\widehat b\|_{\rm HS}^2).
$$
其中 $\|\widehat b\|_{\rm HS}^2=\sum_{p,q}\widehat b_{pq}^2$。按行展开到任一终点 $l$ 即得
$$
       Z_{p,l}\le P_p\left(E_p+\sum_{q\in I(p,l)\setminus\{p\}}
                     \widehat b_{pq} Z_{q,p+\operatorname{sign}(l-p)}
                            \right).
$$
现在[严格缩短区间](interval.md#严格缩短区间)的证明可用。沿同一展开项的行编号两两不同，全部额外倍率在平方后也只需 $\prod_p P_p^2$。因此
$$
          \sum_p S_p^2\le
                8(1+\|\widehat b\|_{\rm HS}^2)
                e^{6\|\widehat b\|_{\rm HS}^2}\sum_p D_p^2 .
$$
在 (1) 的平方和小于 $c\log(1/u)$、$c$ 充分小的情形，右侧趋零，这与[终值的正概率下界](interval.md#端点读数)合用即得 (1)。
