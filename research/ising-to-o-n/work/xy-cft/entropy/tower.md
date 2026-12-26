# 完整外部下真角后验总变差的所有固定阶

三维零场自由 XY，$\beta_\chi$，只假设[标准柱曲率](../../os/vector/twist.md)一致有界。沿用[完整外部的二阶结果](entire.md)，$Q_r$ 中真角的律、给定 $Q_R$ 外全部真角 $Y$ 后的律分别记作 $\mu,\mu_Y$，$\mathcal A$ 是空间立方群平均。取 $d=1/2+\epsilon$ 如[反射对角幂](decay.md)。则对每个固定 $1\le p<\infty$，有
$$
     \boxed{\begin{aligned}
      \big\|\|\mu_Y-\mu\|_{\rm TV}\big\|_p
                               &\le C_p (r/R)^d,\\
      \big\|\|\mu_Y-\mathcal A\mu_Y\|_{\rm TV}\big\|_p
                               &\le C_p (r/R)^{3/2}.
     \end{aligned}}                                                  \tag{1}
$$
$r\ge1$，$R\ge 8r$。上确界在给出 $Y$ 后才取，可读取任何全部外部的私有通道。常数允许随 $p$ 增长。特别地不借助原格半径的对数，也无需有磁场收敛列。本页通过多道中间层提升外部积分，不把内端每个平移位置的 $p$ 阶界直接相加。

## 密度的两种权

先固定一个有限的层数 $m\ge2$，只须 $R$ 充分大及 $M=R/r$ 大于一个固定常数，其余尺度可由平凡界吸收。取 $Z_0,\ldots,Z_m$ 为 $m+1$ 张完整原格立方表，在半径 $R/2$ 到 $3R/4$ 之间按半径等距放置。相应边缘为 $p_j$。在表 $Z_j$ 的内外各选一道平行删边口，距离为层间格距的四分之一，取整保留至少八分之一。删除本层内切口、外切口后，$Z_j$ 的边缘相对 $p_j$ 的比依次记为 $v_j,u_j$。同时置 $\Omega=s_{Q_{\lfloor R/8\rfloor}}$，$q$ 为包含它的同心半径 $\lfloor R/4\rfloor$ 自由盒上的相应边缘。由[两次拆边同点相乘](../smoothing/collar.md#两次拆边的同点相乘)，存在只依赖 $m$ 及模型界的 $K$，使
$$
 \begin{gathered}
      u_j,v_j\ge K^{-1},\qquad
      \int u_j dp_j=\int v_j dp_j=1,\qquad
                         \int u_j v_j dp_j\le K,\\
      dP_{\Omega\mid Z_j=z}\le K v_j(z)\,dq,\\
      dP_{Z_j\mid Z_{j+1}=w}(z)
                       \le K u_j(z)v_{j+1}(w)\,dp_j(z).             \tag{2}
 \end{gathered}
$$
说明适用性。每张真单层已隔开本层的两个切口，故单层的内外权乘积正是双切边缘乘一个配分比。该比由[互离删边因子](../smoothing/pair.md#反向比较的方向)控制。对 $\Omega,Z_j$ 同时删去半径 $R/4$ 的切口和 $Z_j$ 内切口，删后两个记录独立，边缘恰为 $q,v_j p_j$。对相邻两层同时删去 $Z_j$ 外切口和 $Z_{j+1}$ 内切口，删后也独立，边缘恰为 $u_j p_j,v_{j+1}p_{j+1}$。逐个切口按[有限比例分片](../../ising-ii/compact.md#格点和磁场芽)使用单向密度比较即得。没有假定 $u_j,v_j$ 在真实边缘下各自有大于一的矩。

## 所有中心的共同预算

在 $Q_{R/500}$ 选步长 $8(1+r)$ 的立方点阵，点数 $N\asymp M^3$。设 $X_i$ 为以第 $i$ 个中心为中心、半径 $r$ 的局部真角，仍用本盒坐标。两类分别设
$$
          B=M^{3/2-d}\quad\text{或}\quad B=1 .
$$
记 $a_{j,i}(z)$ 为给定 $Z_j=z$ 后 $X_i$ 的条件律减去原均值，或减去其本盒立方群平均，所得有号测度的总变差。则
$$
       \boxed{\quad \sum_i a_{j,i}(z)^2
                     \le C B^2\log(eK v_j(z)) .\quad}               \tag{3}
$$
事实上对任意 $\sum_i t_i^2\le1$ 和每中心任一 $|F_i|\le1$，令 $f_i$ 分别为 $F_i-E F_i$ 或 $F_i-\mathcal A F_i$，中心化用全格律。由[可变测试的二阶权和](entire.md#局部读数可以随地点改变)，$\sum_i t_i f_i/B$ 在全格上一致二阶有界，各 $f_i/B$ 在局部自由盒上有界。故[平方和系数定理](../smoothing/weight.md#结论)还给出在共同自由参考 $q$ 下
$$
                    \int \exp\{c|\textstyle\sum_i t_i f_i|^2/B^2\}\,dq\le C .
$$
所有支撑均在半径 $R/4$ 的自由盒的同心二十分之一内，因 $M$ 可先取足够大。这正是使用自由盒结论的地方。由 (2)，给定 $z$ 后此积分至多乘 $K v_j(z)$，对数 Jensen 给预测的平方上界。对每个确定 $z$ 可独立选择每个 $F_i$ 和全部 $t_i$，用有限角表的可数稠密连续测试取总变差，再对系数取上确界，即得 (3)。

## 一层多取一阶矩

令 $a_i(z)=a_{j,i}(z)$，$u=u_j,v=v_j$。相邻两层之间，由 Markov 性和全变差的凸性，
$$
          a_{j+1,i}(w)\le
                    E[a_i(Z_j)\mid Z_{j+1}=w].
$$
在第一步 $j=0$，用 (2) 得 $a_{1,i}(w)\le c_i v_1(w)$，$c_i=K\int u_0 a_{0,i}\,dp_0$。由 (3)、$\int u_0 v_0\,dp_0\le K$ 及 Jensen，
$$
                           \sum_i c_i^2\le C B^2 .
$$
现归纳设
$$
        a_i(z)\le c_i v(z)^{1/b},\qquad
                         \sum_i c_i^2\le C_b B^2,\qquad b\ge1 .      \tag{4}
$$
取 $2\le h<b+2$。将所在层按 $2^l\le K v<2^{l+1}$ 分组，记第 $l$ 组为 $E_l$。由 (2)，$\int_{E_l}u\,dp_j\le K^2 2^{-l}$。对各 $i$ 的 $h$ 次方抽出 $h-2$ 次用 (4)，再对 $i$ 作 Hölder，
$$
 \begin{aligned}
   \sum_i\left(\int_{E_l}u a_i^h\,dp_j\right)^{2/h}
   &\le C_h 2^{2l(h-2)/(b h)}
                 \left(\sum_i c_i^2\right)^{1-2/h}
                 \left(\int_{E_l} u\sum_i a_i^2\,dp_j\right)^{2/h}\\
   &\le C_{b,h} B^2 (1+l)^{2/h}
                 2^{\,2l(h-2-b)/(b h)} .
 \end{aligned}                                                       \tag{5}
$$
最后用的是 (3) 的对数上界，未将最坏的 $v^2$ 作积分。因 $h<b+2$，对 $l$ 可和。$2/h\le1$，故
$$
                    \sum_i\left(\int u a_i^h\,dp_j\right)^{2/h}
                                    \le C_{b,h}B^2 .
$$
对真实条件均值用 Jensen 一次，再用 (2) 最后一式，
$$
            a_{j+1,i}(w)^h
                     \le K v_{j+1}(w)\int u a_i^h\,dp_j .
$$
这给下一层的 (4)，把 $b$ 换为 $h$。每次可取 $h=b+1$。以固定整数 $m\ge\max(2,p)$ 步结束，则
$$
                 \sum_i\|a_{m,i}(Z_m)\|_{L^m(p_m)}^2\le C_m B^2,
$$
因为末层 $v_m$ 积分为一。对每个中心，其半径 $R$ 以外的记录在 $Z_m$ 的外侧。由分隔和两次 Jensen，(1) 左端各在相应情形下至多为任一个 $a_{m,i}$ 的 $m$ 次范数。取最小者便得 $C_m B/\sqrt N$，即 (1)。

## 固定阶下的相对逼近

[有限维结论 (2)–(3)](entire.md#相对幂次的维数界)可把二阶换成任意固定 $p$。确实到同一确定线性包的距离至多为自身总变差，用 (1) 在 $2p+2$ 阶的界与二阶小量插值。有限网和符号测试按原文使用即可。特别是三半幂上的均方小量一旦取得，每一固定阶都有同一小量。上述结论均只针对未给定附加报告的真实外部。
