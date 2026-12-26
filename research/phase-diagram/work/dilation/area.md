# 两个端点之差与磁窗张成的面积

研究推导，待复核。有限零场铁磁单位球面图，整数 $N\ge2$。在[不交路的式 (1)](avoid.md#真实温度的等式)里，不交的两种配对有符号相减。这里直接把差写成一份外积的平方，并给出一种不要求一般实方向比较的用法。下文证明在一条链上用两点差做测试的结论，包括用任意两端图替代链上的边、在链点另接带磁窗的任意分支。若将测试推广为任意实表，则每个 $N$ 在普通链上都有反例。

## 面积和真实响应

设 $z=X+\mathrm iY$，取任意实表 $f,a$。记 $s_a=\sum_i a_i s_i$，$G_{fa}=\langle s_f\cdot s_a\rangle$，
$$
     h_{ij;uv}=\frac{N(N+2)}8\langle z_i z_j\bar z_u\bar z_v\rangle ,
           \qquad C_{ij}=s_i\cdot s_j.
$$
允许按四重线性把点换为表。定义
$$
 \begin{aligned}
        R(f,a)
           &=\frac N{N-1}\langle |s_f\wedge s_a|^2\rangle
                       -G_{ff}G_{aa}+G_{fa}^2\\
           &=\operatorname{Cov}(|s_f|^2,|s_a|^2)+G_{fa}^2-h_{ff;aa}.
 \end{aligned}                                                       \tag{1}
$$
外积平方为两向量的 Gram 行列式。两式相等是因为四阶转动平均给
$$
            h_{ff;aa}
              =\frac{N\langle(s_f\cdot s_a)^2\rangle
                         -\langle |s_f|^2 |s_a|^2\rangle}{N-1}.
$$
这也是[正交两轴的缩并](access.md#从矩阵到边数和行数)。若用两条路表示第一行的面积项，它恰为
$\sum_{i,j,p,q} f_i f_j a_p a_q (L_{ij;pq}-L_{ip;jq})$，见[两次擦圈的差](avoid.md#一条路擦圈另一条避开它)。

在三维最近邻偶周期，$i,j$ 为近邻，取 $f=e_i-e_j,\ a=\mathbf1$，则
$$
   \boxed{\qquad
      \frac{\chi_L'}{3}
              = h_{ij;aa}-h_{ii;aa}-\tfrac12 R(f,a) .
        \qquad}                                                     \tag{2}
$$
确实 $G_{fa}=0$，$h_{ii;aa}=h_{jj;aa}$。右边的前两项之差非负，由[单侧荷源的对数凹性](../../../ising-to-o-n/work/phase-diagram/charge.md)对 $\langle e^{\bar z_a+z_p}\rangle$ 在 $p=0$ 沿 $f$ 作二次对数导数，其一次项为零。在 $\beta$ 正紧且 $\chi_L$ 足够大时，这一差与 $h_{ii;aa}$ 同阶，见[真实两枚标签增量 (2)](../doubling/upper.md)和该页所引的下界。因此 $R(f,a)\ge0$ 会给出只用真二荷的温度上界。即使只有 $R(f,a)\ge-C\chi_L^2$，用 $h_{ij;aa}\le (N+2)\chi_L^2/N$ 也足够给一次倒数的正向粗界。

## 沿两端图的链

取从 $i=v_0$ 到 $j=v_l$ 的一条链，$l\ge1$。每段可以是任意仅由两端接到其它部分的有限铁磁图。另在各 $v_k$ 上接入任意有限图 $D_k$，它只通过 $v_k$ 接入，$D_k$ 包括 $v_k$ 自身。各图除所说接点外互不相交。若 $a\ge0$ 只支于 $\bigcup_k D_k$，则对 $x,y\ge0$，
$$
          \boxed{\qquad R(x e_i-y e_j,a)\ge0.\qquad}                \tag{3}
$$
这包括任意树、任意两点和任意非负磁窗。若允许每段中间也放标签，不能仅用本证明直接推出 (3)。

先记各链点对 $v_r,v_s$ 的一阶、二阶归一球谐为
$$
 g_{rs}=\langle C_{v_r v_s}\rangle,\qquad
 h_{rs}=\left\langle\frac{N C_{v_r v_s}^2-1}{N-1}\right\rangle,
             \qquad d_{rs}=g_{rs}^2-h_{rs}.
$$
两种球谐各自沿链相乘。确实给定割点自旋后两侧独立，给定割点的 $z$ 或 $z^2$ 的条件传递系数正是相应球谐。且 $g_{rs}\ge0,\ 0\le h_{rs}\le g_{rs}^2$，由[两端球谐上界](../../../ising-to-o-n/work/longitudinal-zero/terminal.md#球谐的维数移动)得到。记 $a_k$ 为 $a$ 在 $D_k$ 中的限制，置
$$
                   A_k=G_{v_k a_k},\qquad Q_k=h_{v_k v_k;a_k a_k}.
$$
有 $A_k\ge0$ 及 $0\le Q_k\le A_k^2$。下界来自同号配对，上界由[固定一点的二荷](schur.md#删一点)得到。

在 (1) 第二行逐项计算，两个 $a$ 端都在 $D_k$ 的部分是
$$
    (x g_{0k}-y g_{kl})^2(A_k^2-Q_k)
                +(x^2d_{0k}+y^2d_{kl})Q_k .                         \tag{4}
$$
事实上给定 $v_k$ 后，$|s_{a_k}|^2$ 的均值是常数，故协方差一项为零。按条件传递，
$h_{ff;a_k a_k}=(x^2 h_{0k}+y^2 h_{kl}-2xy g_{0k}g_{kl})Q_k$，即得 (4)。

$k<s$ 时两端分别在 $D_k,D_s$ 的贡献，含两种次序，正好是
$$
     2 A_k A_s \big[
          g_{ks}(x^2 d_{0k}+y^2 d_{sl})
                         +xy g_{0k}g_{sl}\,d_{ks}\big].               \tag{5}
$$
为验算，记 $b=g_{ks},\ c=h_{ks}$，令
$$
        t=\frac{N(N+2)}8\langle|z_{v_k}|^2 |z_{v_s}|^2\rangle
                 =1-\frac{N-2}{2N}(1-c).
$$
在 $v_k,v_s$ 两处给定方向，端点 $i,j$ 分别从左、右传来，因而
$$
 \begin{aligned}
    \operatorname{Cov}(C_{ij},C_{v_k v_s})
                           &=g_{0k}g_{sl}\operatorname{Var}(C_{v_k v_s}),\\
    h_{ff;v_k v_s}&=b(x^2 h_{0k}+y^2 h_{sl})-2xy g_{0k}g_{sl} t .
 \end{aligned}
$$
给定挂点后，$a_k,a_s$ 各只付一次条件均值。将两式代入 (1)，用
$2t-1-b^2-2\operatorname{Var}(C_{v_k v_s})=b^2-c$ 就得到 (5)。全部项非负，证完 (3)。

## 任意实表的障碍

取一条长 $2m+1$ 的普通链，全部边同一小正强度 $J$。只读从左至右的四点 $0,1,2,3$，相邻距离依次为 $m,1,m$。记单边两种球谐为 $t,c$，置 $r=t^m,b=c^m$。取
$$
      a=e_0+e_3,\qquad F_0=e_0-e_3,\qquad F_1=e_1-e_2,\qquad
      f=F_0+\delta F_1,\qquad \delta=\frac{2tr}{1-t}.
$$
镜面对称使 $G_{fa}=0$。将 $R(\cdot,a)$ 双线性极化记作 $R_{\cdot,\cdot}$，有
$$
 \begin{aligned}
    R_{F_0,F_0}&=4(r^4t^2-b^2 c),\\
    R_{F_1,F_1}&=2(1-t)^2(r^2-b)+2(t^2-c)(r^2+b),\\
    R_{F_0,F_1}&=4r[b(t-c)-r^2 t(1-t)] .
 \end{aligned}
$$
首式是 $s_{F_0}\wedge s_a=2s_0\wedge s_3$。第二式用 (4)–(5)，把两条长段当作挂在中间两点上的外支。第三式将两个外积展开后，乘 $N/(N-1)$ 的交叉内积均值为 $4r[(1-bc)-t(1-b)]$。例如配 $s_0\wedge s_3$ 和 $s_1\wedge s_3$ 时，给定 $s_1,s_3$ 后先把 $s_0$ 换成 $r s_1$，即得 $r(1-bc)$。再减 $G_{F_0 F_1}G_{aa}=4r(1-t)(1+r^2 t)$ 即可。

单球面偶矩给 $t=J/N+O(J^3),\ c=J^2/[N(N+2)]+O(J^4)$。固定 $m$，令 $\lambda=(N/(N+2))^m$，则
$$
       \lim_{J\downarrow0}\frac{R(f,a)}{4 r^4 t^2}
                   =-1+2\lambda-\lambda^2\frac N{N+2}.
$$
选 $m$ 使 $\lambda<1/2$，便在充分小的正强度得到严格负号。由连续性，$a$ 的零位置也可以补极小的正数，并保持镜面对称。因此即使只在 $G_{fa}=0$ 的方向检验，也不能直接采用全部实表的版本。这一反例没有涉及 (2) 的近邻差。
