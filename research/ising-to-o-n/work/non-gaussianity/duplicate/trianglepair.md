# 两枚三角圈的近对与五分量的一访等号

**研究推导，待复核。** 续[两条外段共用单轴](scalarpair.md)。两外段共用时，中间算子的平方多出一份可能只知一次均值的闭圈费用。在中段的圆周桥上预留两次访问，估计平方时分别给两份桥各用一次。原来容许形成的两点圈现在各有第三枚标记。由此可在宽纪录上处理 $N=5$，并允许一般正 Yukawa 混合。

## 结论

用[两内刀的结论](interior.md#结论)中的三维最近邻零场单位球面、偶周期磁化率端点及该温度的周期热力学极限、W、$3/2<\rho<2$ 的宽二荷纪录与磁链共同子列。固定有限整数 $N\ge5$。下文给 $N=5$ 的写法，多余坐标也可一并给出。对非负非零光滑紧支磁窗 $w\le F$，在主桥 $w\to F$ 的真实前缀停法 $\sigma$ 取尚未结束的报告，依报告选择 $D\subset RK$，其中 $F$ 在定标紧盒 $K$ 邻域严格正。$p$ 是主桥的末图。则
$$
 \boxed{\qquad
     \mathbb E\int L(D)\,d\mu^p_{FF}\longrightarrow0
         \quad\Longrightarrow\quad
     \mathbb E\int_\sigma^T\mathbf1_D(x_u)\,du\longrightarrow0 .
    \qquad}                                                         \tag{1}
$$
时间单位是 $m_R=R^3 b_R$。于是[正额外根的逐格一访等号](interior.md#一访等号)也适用于五分量。它没有证明任意停法的额外根消失。

## 一张单轴图和一张圆周图

沿用[外刀读数](scalarpair.md#外刀读数)的 $Y,Z$、$\mathbb E_\lambda,\mathcal E$、$r_k,U_{kj}$、单轴条件图 $B$ 及其 $\pi_k,V$。另取两根实色构成条件零场圆周图 $A$。给定三块的各点半径后，三图独立。由该处 (1)，
$$
                      \sum_{k,j} U_{kj}\pi_k\pi_j\to0
                                      \quad\text{依概率}.          \tag{2}
$$

取四座相互间隔的定标盒 $I,J,U,W$。$A_{il}$ 为圆周普通二点，$A^*_{il}$ 为其桥测度限制到同时满足
$$
                 L(U)\ge\delta,\qquad L(W)\ge\delta
$$
后的质量，$\delta>0$ 固定。$L$ 用定标时间。考虑真实桥的两枚外刀 $k,j$，之间再按次序取两枚内刀 $i/R\in I,l/R\in J$。三段依次用 $B,A,B$，只在中间 $A$ 段作上述限制。由[同一底层的染色](../traceaxis/color.md#一份公共的底层测度)，这份四刀积分为
$$
     \mathbb E_\lambda\frac1{m_R^2}
        \sum_{k,j,i,l} U_{kj}r_k r_j\,P(ki;lj)A^*_{il}.             \tag{3}
$$
$P$ 是指定的单轴两桥质量。只有 $i,l$ 作了盒限制。$U_{kj}$ 中只读到 $k$ 的前段和 $j$ 后的角图响应，故不受两枚内刀的约束影响。

按[标量比较 (2)](scalarpair.md#标量的两种比较)，$P(ki;lj)\le B(k,i)B(l,j)$。用 $B$ 的 Gram 向量 $b_k$，记
$$
    T_*=\frac1{m_R^2}\sum_{i,l} A^*_{il}\, b_i\otimes b_l .
$$
按[中间两枚时间](interior.md#中间两枚时间)的 Schur 检验，(3) 的条件被积量至多
$$
                   \|T_*\|_{\rm HS}
                      \left(\sum_{k,j} U_{kj}\pi_k\pi_j\right)^{1/2}.
                                                                  \tag{4}
$$
这里保持 $\pi$ 为这张单轴图的边缘，并没有在给定单轴条件图以后再从它内部抽出 $A$。

## 算子平方

证明
$$
              \mathcal E\,\mathbb E_\lambda
                                 \|T_*\|_{\rm HS}^2<\infty .        \tag{5}
$$
展开平方时由标量比较，
$$
    B(i,i')B(l,l')
         \le P(ii';ll')+2 B(i,l)B(i',l').
$$
在第一项将两份 $A^*$ 放大到 $A$。对 $A_{il}A_{i'l'}$ 用[两份角图 (4)](shellpair.md#两组平均)作几何平均。乘 $P(ii';ll')$ 再取期望后，所需的两种接法和该处的 $B_{ii'} C_{ll'}$ 完全相同。确实两段在单轴中指定了配法，按共同底层公式也可给它们分别着两种不同的横色。此时已没有 $U$ 和 $r$，所以第五根轴 $Z$ 可作为第二根横色，再按横向分离估计付费。因此总量有界。

只剩第二项，即以下量的平方乘二，
$$
                   D_*=\frac1{m_R^2}\sum_{i,l} B(i,l) A^*_{il}.
$$
仅有 $D_*$ 一次均值有界并不足以在 (4) 取均值。令 $\zeta$ 是 $A$ 上的复坐标，含实际半径。按[一访的精确切口](../traceaxis/active.md#普通链的绝对时间)，
$$
        A^*_{il}
           \le \frac1{2\delta m_R}\sum_{a/R\in U}
                        \langle\zeta_i\zeta_l\bar\zeta_a^2\rangle_A ,
$$
对另一份 $A^*_{i'l'}$ 改用 $b/R\in W$。两份同在一张圆周图上，故用[角度和差比较](../reconnect/cluster.md#固定半径的两窗双角比较)，另在单轴用 Griffiths，
$$
   \mathbb E_\lambda D_*^2\le
       \frac{1}{4\delta^2 m_R^6}
         \sum_{i,i',l,l',a,b}\sqrt{H_+ H_-},
$$
其中
$$
 H_\pm=
    \left\langle
       B_i B_{i'} B_l B_{l'}\,
             (\zeta_i\zeta_l\bar\zeta_a^2)
             (\zeta_{i'}\zeta_{l'}\bar\zeta_b^2)^{\pm}
       \right\rangle_\lambda .
$$
第二括号的负号表示共轭。这里的 $B_i$ 是实色，$H_\pm$ 都在未给条件的原图实场下读取。特别是 $A$ 在原场的横向。

## 两个三角形

按 $r\asymp(1\vee|i-i'|)/R$、$s\asymp(1\vee|l-l'|)/R$ 分档。任取足够小 $\eta>0$，有
$$
     \boxed{\begin{aligned}
     m_R^{-6}\sum_{\rm 档} H_-
                        &\lesssim_\lambda (rs)^{3-2\rho},\\
     m_R^{-6}\sum_{\rm 档} H_+
                        &\lesssim_\lambda (rs)^{3-\rho-\eta}.
     \end{aligned}}                                                 \tag{6}
$$
固定正档的格距上极限常数可取与 $\lambda$ 无关。第一行用[分离横色上界](../offdiagonal/transverse.md#混色分离估计)，四座盒互离，只有两对可能靠近。若 $i=i'$，在半径条件下 $B_i^2|\zeta_i|^2$ 是有界非负数，删去它后其余条件矩仍非负，故这对可直接付常数，按 $b_R\gtrsim R^{-\rho}$ 计入最低档。$l=l'$ 同理。

第二行中四枚正 $\zeta$ 都只能接向 $a,b$。另有四枚 $B$ 两两相接。合起后只有两种情形。

* 一条圈经过六处。此时用[一枚四点圈](shellpair.md#一枚四点圈)的同一估计，在两组近对各保留一处作为锚，另一处付本圈最大 $O(r)$、$O(s)$ 胞时间。另有 $a,b$ 两处锚，故用于 Hölder 的剩余紧区时间已有四次，满足 $4(3-\rho)>3$。
* 两条圈各经过三处，其中一条含 $a$，另一条含 $b$。可从两组近对各去掉一枚，使两条圈各去掉一枚。确实若 $B$ 分别在第一组、第二组内配对，按组各去一枚即可。若它横跨两组，任选第一条圈中第一组的一枚，再去掉第二条圈中第二组的一枚。剩下四处锚各在 $I,J,U,W$ 中的一座，彼此互离。

详证后一项。用 $L_\gamma$ 表一条剩余真空圈的定标占用，$M_\gamma(r)$ 为它在紧区中最大 $O(r)$ 胞时间，允许有界倍扩大。按[指定圈的编号](../insert/sample.md#真空圈的大小)，两条不同编号圈 $\gamma,\nu$ 的四锚权记为 $Z_{\gamma\nu}$，即四份各自盒内时间的乘积。由分离横色矩，
$$
             \mathbb E_\lambda\sum_{\gamma\ne\nu}Z_{\gamma\nu}
                                                        \lesssim_\lambda 1 .
$$
需在该权下乘 $M_\gamma(r)M_\nu(s)$，若去点次序相反则交换圈名。取充分大的偶数 $p$，在这份加权测度下对**两个最大胞的乘积一起**用 $p$ 次 Hölder。以大固定紧盒 $K_0$ 含全部位置，所需 $p$ 次矩至多为
$$
    \mathbb E_\lambda
        \left(\sum_\gamma L_\gamma(K_0)^2 M_\gamma(r)^p\right)
        \left(\sum_\nu L_\nu(K_0)^2 M_\nu(s)^p\right).
$$
这里已去掉几何限制及编号互异。按[高次圈和 (1)](../nullcone/wide.md#高次和)及带场版，对每个定标胞 $Q$ 及充分大的偶数 $k$，
$$
         \left\|\sum_\gamma L_\gamma(Q)^k\right\|_2
                         \lesssim_{k,\lambda}(\operatorname{diam} Q)^{k(3-\rho)} .
$$
带场版用[单圈估计 (2)](shellpair.md#一枚四点圈)的分格，改为原高次圈和证明的二次矩递推。两份编号可以相同或不同，分离后每圈标记数都是偶数，故同样由横向平方差的 $2k$ 阶物理矩上控。底层仍有逐点总圈时间至多一。固定尺度上先取格距上极限后的常数仍与场强无关，按同一递推在取限后再迭代即可。

逐表用一次 Cauchy，
$$
   \sum_\gamma L_\gamma(K_0)^2 M_\gamma(r)^p
       \le\left(\sum_\gamma L_\gamma(K_0)^4\right)^{1/2}
          \left(\sum_\gamma M_\gamma(r)^{2p}\right)^{1/2}.
$$
其二阶范数至多为 $C_{p,\lambda} r^{p(3-\rho)-3/2}$，因后者的幂和可用 $O(r^{-3})$ 座扩大胞上的幂和之和。对两份作 Cauchy，开 $p$ 次根，得 (6) 第二行。两枚多出的锚在这里不可直接删去，否则第一步 Hölder 的底量不再是四处互离的矩。

(6) 逐档作 Cauchy 以后，每个距离都付 $3-3\rho/2-\eta/2>0$ 的幂。照[两组平均](shellpair.md#两组平均)先固定场去近对，再固定档取极限，即得 (5)。

## 单轴总量的截断

在 $V\le M$ 上用 (2) 和 (4)–(5) 作 Cauchy，故 (3) 这部分趋零。说明为什么在其余部分不需 $V^2$ 的一致可积性。

在共同的[绝对时间底层](../traceaxis/color.md#一份公共的底层测度)上改把中间的 $A$ 段也给单轴 $B$。该段的实际时间从 $A$ 块转进 $B$ 块，$Y,Z$ 的整张表不变，故 $r$ 不变。单轴半径只增加，由 Griffiths 其 $V$ 只会增加。于是旧的 $V>M$ 包含在改染后的 $V>M$ 中。这个比较是在实际路径测度内作的，不是对 (4) 的乘积上界改染。

改染后从 $k$ 到 $j$ 全是一条单轴桥。先在主桥紧区总时间有上界时去掉两枚内刀，付该上界的平方。再放开 $U_{kj}$ 的限制，由[两刀的同一测试](transfer.md#同一个端点对测试)及 $U_{kj}\le1$，余下的质量至多为
$$
                    \mathbb E_\lambda V\mathbf1_{\{V>M\}} .
$$
这在所需次序下一致小，见[单窗 (3)](transfer.md#将两根普通外端也换成条件窗)。紧区总时间的大值费用可先在未改染的真主桥上去掉，按[撤场及时间高矩](../saturation/zero.md#用已走路径的总变差)，格距上极限只付零场高矩。故 (3) 趋零。

现在先在零场取六枚有序时间，都落在 $D$。外刀及两枚内刀仍按原次序，另外两枚在两内刀之间。用[最大胞时间](../offdiagonal/separate.md#真实时间的高阶界)及总时间高矩去掉任意两位置相近的部分，固定分格后只需有限组互离的 $I,U,W,J$。两枚新时间限制在 $U,W$ 的积分至多为中段相应两份时间之积。任一小于 $\delta$ 时按高矩付 $O(\delta)$，否则用 (3)，在总时间有上界时付两枚时间的固定上界，放开时再用高矩。这里 (3) 已可在零场读，因为对每个固定 $\lambda$，主桥真实路径的筛选、时间限制及各刀均由末图撤场还原。$K$ 上 $\phi$ 有正底，故六枚时间全在 $D$ 的积分趋零，即余路 $D$ 时间的六次矩趋零，得到 (1)。
