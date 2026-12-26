# 直接接合稀少时的双臂终点与任意交错停法

**研究推导，待复核。** 先在任意有限零场铁磁球面图、整数 $N\ge3$、任意给定的非负平方半径表上工作。沿用[三条指定桥](triangle.md)的 $V,R,\Pi$ 单位，实轴乘 $\sqrt2$，各腿均含真实半径。与[各活动端的续接](meeting.md)相比，这里的假设是同一张当前图上**直接接合的相对质量小**，没有使用磁四点极限或三维格局。把两个真终点分别编号以后仍可控制总变差。

## 一张图

设 $x,y,F$ 为非负窗，令
$$
 \begin{gathered}
       a_i=V(x,i),\quad b_i=V(y,i),\quad
       a=V(x,F),\quad b=V(y,F),\quad g=V(F,F),\\
       h=V(x,y),\qquad Q=R(x,F;y,F),\qquad
       L=\sum_i F_i\sqrt{a_i b_i},\\
       E=\sum_{i,j}F_i F_j
                               |R(x,i;y,j)-a_i b_j|.
 \end{gathered}
$$
用 $Y(1+\log(1+X/Y))$ 时约定 $Y=0$ 给零。则
$$
 \boxed{\quad
    0\le ab-Q\le E,\qquad E+L^2
         \lesssim h g\big(1+\log(1+Q/(h g))\big).
          \quad}                                                    \tag{1}
$$
$Q$ 也可换成 $ab$。尤其 $h=0$ 时精确取等 $Q=ab$，两个归一的终点分布在 $ab>0$ 时互相奇异。

### 按响应之比求和

对 $a_i b_i>0$ 的位置按 $2^j\le a_i/b_i<2^{j+1}$ 分层，$F_j$ 暂记该层的限制窗。按[同层磁能量](../nullcone/orbit.md#一层的交叉项)，
$$
          V(x,F_j)V(y,F_j)\lesssim h V(F_j,F_j).
$$
对任意 $0<\epsilon\le1$，$ab>0$，只留响应比落在 $[\epsilon a/b,\epsilon^{-1}a/b]$ 的层，允许截去首尾两层的一部分。各层对 $L$ 的贡献至多为上式左端的平方根。因为二点逐项非负，$\sum_jV(F_j,F_j)\le g$，故保留部分的平方至多 $C h g(1+\log(1/\epsilon))$。两端丢弃部分的和至多 $2\sqrt{\epsilon ab}$，例如比值小的一端用 $F_i b_i\sqrt{\epsilon a/b}$ 上控。取 $\epsilon=\min(1,hg/(ab))$，得到
$$
               L^2\lesssim h g\big(1+\log(1+ab/(h g))\big).         \tag{2}
$$
零退化情形可用极限或无支撑交叠处理。[两个起点 (1)](../newton/terminal.md#两个端点的归一读数)若直接积分关于倍率的重叠界，会在这里多付一次对数。

### 恢复有序终点

记 $R_{ij}=R(x,i;y,j)$。由[空轴二次型 (2)](../schur/gram.md#何处确实半正定)，
$$
             D_{ij}=\tfrac12(a_i b_j+a_j b_i-R_{ij}-R_{ji})
                       \quad\text{给正半定矩阵}.
$$
于是 $ab-Q\ge0$，并且 $|D_{ij}|\le\sqrt{a_i b_i a_j b_j}$。另一方面，[四标签反向选择 (4)](../nullcone/orbit.md#分开两根标记腿)给
$$
            R_{ij}\le 2 a_i b_j+2h V(i,j).
$$
若 $a_i b_j\le a_j b_i$，这条式子直接给
$$
       |R_{ij}-a_i b_j|\le \sqrt{a_i b_i a_j b_j}+2h V(i,j).
$$
反向时以 $2D_{ij}$ 补回，右侧首项多付两倍。按 $F_i F_j$ 求和，得到 $E\le 3L^2+2h g$。结合 (2)，为把 $ab$ 换成 $Q$，只须在 $h g>0$ 时写 $u=ab/(h g),v=Q/(h g)$，则 $u\le v+C(1+\log(1+u))$，故 $u\le 2v+C'$。得 (1)。

## 给出两条前缀

按 $\Pi_{xF,yF}$ 的自身质量 $Q>0$ 归一，给定任意一份不预读的[交错规则](interlace.md#模型和停法)，允许先给出两枚真实起点。记 $I,J$ 为停下后两臂的活动点，只在都尚未读完的事件上使用。记 $p$ 为当前的剩余表，给上节各量加下标 $p$ 表在该表中把 $x,y$ 换成 $I,J$，$F$ 仍是原窗。定义
$$
     \pi_I(i)=F_i V_p(I,i)/a_p,\qquad
     \pi_J(i)=F_i V_p(J,i)/b_p .
$$
这里 $a_p,b_p$ 依次指 $V_p(I,F),V_p(J,F)$。设 $\mathcal P$ 为给当前全部资料后，两个分别编号的真实终点的联合概率。以 $\|\cdot\|_1$ 表格点上的绝对值和。置
$$
     Z_p=\|\mathcal P-\pi_I\otimes\pi_J\|_1
        +\left(\sum_i\sqrt{\pi_I(i)\pi_J(i)}\right)^2
        +1-\frac{Q_p}{a_p b_p}.
$$
则
$$
 \boxed{\quad
   \mathbb E\left[\sup Z_p\right]
          \lesssim z\big(1+\log(1+1/z)\big)^2,\qquad
                 z=\frac{hg}{Q}.
    \quad}                                                         \tag{3}
$$
上确界沿这一份规则取，空集为零。只在一个停时取期望则右侧可少一个对数。这里比较的是**真终点**及两份当前图分别预测的终点，未比较两份独立完整步列的联合密度。

首先 $Z_p\le4$。按当前图上的真实续接，$\mathcal P(i,j)=F_i F_j R_p(I,i;J,j)/Q_p$。两份分母之差贡献至多 $E_p/Q_p$，故由 (1) 有
$$
          Z_p\lesssim y_p\big(1+\log(1+1/y_p)\big),\qquad
                       y_p=\frac{h_p g_p}{Q_p}.
$$
在任何这样的停时有
$$
       \int_{\text{两端活动}} y_p\,d\Pi_{xF,yF}
                   \lesssim R(x,y;F,F)\lesssim h g .              \tag{4}
$$
确实按[两弱端后的下界](../nullcone/balance.md#结论)，$h_p g_p\lesssim R_p(I,J;F,F)$。将裸前缀密度中原有的 $Q_p$ 改为此共表质量，先接合两根活动臂，另在接合后的余图放一条 $F$ 自配。由[两头读回 (5)](meeting.md#把两根已读臂接成一条)这只取了 $\Pi_{xy,FF}$ 上的一部分，且没有额外的切口重数。末步再用[任意弱端整桥上界](../nullcone/orbit.md#有横向平面的有限图)。若直接停在一张给定表上，对凹增函数 $y(1+\log(1+1/y))$ 用 Jensen，得到少一个对数的结论。

在 $y_p$ 首次超过 $t$ 时应用 (4)，得 $\Pr\{\sup y_p>t\}\lesssim z/t$。检查可先用有限个时刻，包含起始及每次换步、换臂的两侧，随后加密，未读完时分母为正，段内响应连续。取 $0<z<1$，$y_p\le z$ 一档直接用上式，其后到一为止逐二进档按上端代价乘下端概率，上限一以上只用 $Z_p\le4$，即得 (3)。

## 三条共表的两条余臂

用[内外窗](triangle.md#有限图)，先给出全部 $w\to W$ 桥，再把另外两条 $w\to F,W\to F$ 交错读取。归一质量为 $T>0$。则 (3) 仍成立，$z$ 可取
$$
                         z=\frac{M}{T}.
$$
确实对每一条已读整桥应用 (4)，对右侧保留中项，再把已读整桥积分回去，恰为 $C M$。因此若
$$
        \frac{A g q_2}{B c q_3}\,(1+\log L)\longrightarrow0
$$
则按[三桥下界 (1)、(3)](triangle.md#一切阶数与对数费用)有 $M/T\to0$。上述全部交错时刻，两枚各自终点分布的亲和度都小，联合有序终点分布则由两行的乘积恢复。特别地，两根活动臂不能在同一点相遇，因为那时两行完全相同。这项限制只针对用此前资料给出的活动点。
