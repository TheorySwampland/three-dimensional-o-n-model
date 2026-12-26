# 垂直投影也积分时的同号化熵与空间多项式接触条件

**研究推导，待复核。** 三维最近邻，固定有限 $N\ge2$，$\beta>0$，任一零场 Gibbs 态 $\eta$，预选单位轴 $e$。写 $X_i=e\cdot s_i$、$z_i=s_i-X_i e$、$r_i=|X_i|$，沿该轴用[实际开边](subspace.md)。令 $C$ 为正负号无穷开簇间的最近邻接触边，$d(a)=2+\min_{i\in a}|i|_\infty$。在有限盒 $D$ 只给定[外部记录](contact.md#只给定外部记录)，即外部 $z$、外部诱导图的开闭及其无穷簇的号。把触及盒外邻的两组无穷外簇都改为正号，有限外簇仍保留自由号。改前和改后的条件配分分别为 $\mathcal Z_-,\mathcal Z_+$，包括盒内垂直投影的积分。则
$$
 \boxed{\qquad
    \widehat\eta_e\log\frac{\mathcal Z_+}{\mathcal Z_-}
      \le C_{\beta,N}\left[1+\widehat\eta_e
         \sum_{a\in C:\,a\text{ 触及 }D}d(a)^{1504}\right].
 \qquad}                                                            \tag{1}
$$
大指数只为给出显式有限次数。相比[固定全体投影的熵](entropy.md)，这里计入了投影本身的分布变化。相比[接触边积](contact.md)，右侧对接触只取一阶矩，代价是距离权。

特别在 $N=2,3$、$m_*(\beta)=0$ 时，
$$
       \boxed{\qquad
        \widehat\eta_e\sum_{a\in C}d(a)^{1504}<\infty
                               \quad\Longrightarrow\quad \eta=\pi .
       \qquad}                                                     \tag{2}
$$
没有要求 $\eta$ 平移不变。若 $\eta\ne\pi$，每根预选轴在 $Q_R$ 的加权接触均值都至少以 $c_{\eta,e}\log R$ 增长。这里仍未把空间加权条件换成仅对接触总数的多项式矩条件。

## 逐步给定的变量

先固定外部记录。记 $P,M$ 为两组无穷外簇，每组分别识别。由[外部记录的有限图表示](contact.md#只给定外部记录)，外邻用实际 $z$，只留下有限个符号。令 $\nu$ 为改后图在盒内 $z$ 与触盒边开闭上的联合律。计算开闭权时 $P,M$ 同为指定正号，检验
$$
                         f=\mathbf1_{P\not\leftrightarrow M}
$$
时仍将两组分开。外部有限簇照常识别。若任一组为空，取 $f=1$。有
$$
       \nu(f)=\mathcal Z_-/\mathcal Z_+,\qquad
       \nu(\cdot\mid f=1)=\text{改前图的垂直投影及开闭律}.          \tag{3}
$$

按点距原点从近到远揭示，每次先给定一个点的 $z_i$，再逐条给定新出现的两端投影都已知的边的开闭。外邻视为最初已给定。同距次序任意，总步数 $L$，边 $a$ 的步号为 $l_a$，显然 $l_a+2\le C d(a)^3$。写 $\mathcal F_j$ 为前 $j$ 步的资料，$G_j=\nu(f\mid\mathcal F_j)$，$G_L=f$。

给定任意前缀后，改后图的剩余律仍满足[高斯桥方差界 (1)](cable.md#结论)的图条件。因为已给定开闭的边两端都已给定投影，闭边留下常数，开边除常数外只识别两处的符号。已给定投影的点仍保留在原位置，不必把它们缩成大度点。正号外簇仍是唯一指定号组。令 $\Delta_a$ 表示只把边 $a$ 置开及置关的函数值差。

## 给定一个更长的前缀

在任一固定的前 $j$ 步条件律 $\rho$ 中，令
$$
       v_l=\rho\big[\operatorname{Var}_\nu(f\mid\mathcal F_l)\big]
                            \quad(j\le l\le L),\qquad
       c_a=\rho\big[\mathbf1_{\{a\text{ 关闭}\}}|\Delta_a f|^2\big]
                            \quad(l_a>j).
$$
下文对 $j\le l<m\le L$ 证明
$$
        v_l\le C(m+2)^{121}
                     \left[v_m+\sum_{l<l_a\le m}c_a\right] .        \tag{4}
$$
先进一步给定前 $l$ 步，用高斯桥方差界于函数 $G_m$。该函数只读新增的投影与开闭。需要估计它的连续梯度及单边差。

**连续坐标。** 固定前 $m$ 步中除某个新投影 $z_i$ 以外的资料。给定资料中的边权常数在条件概率之比中消掉，开边只保留符号相等。因此 $G_m$ 可写成 $A/(A+B)$，$A,B$ 分别为剩余资料中 $f=1,0$ 的配分。将 $z_i,r_i$ 作为独立的实参数对这两个配分微分。比较点取 $z_i=0,r_i=1$，用下标 $*$ 表示。对 $A$ 和 $B$ 分别都有
$$
       |A|+|D_i A|\le C A_*,\qquad
                     r_i\ge1/2\ \Longrightarrow\ A\ge c A_* .
$$
事实上逐项给定其余自旋和未读边的开闭，涉及该点的因子只有至多六份
$$
    e^{\beta z_i\cdot z_j-\beta r_i r_j}
                  (e^{2\beta r_i r_j}-1)^{\omega_{ij}}
$$
及与参数无关的相等约束。开边因子中 $r_i$ 的一阶导数相对其在 $r_i=1$ 的值有固定上界。对 $A+B$，求和未读开闭后是原边作用，故在全部参数位置均有 $A+B\ge c(A_*+B_*)$。配分商因而有光滑延拓，且
$$
          |D_i G_m|\le C G_{m,*}(1-G_{m,*}) .
$$
在所固定的资料下，$r_i\ge1/2$ 的条件概率有统一正下界。确实已读的邻边各只给一个有界正倍数或 $r_i$ 乘有界正倍数，可依赖其它端点的公共因子消掉。未读部分用 $A+B$ 的两侧界。故
$$
                        \rho|D_i G_m|^2\le C v_m .                  \tag{5}
$$
这一步用单点平均，避免在小半径处除以 $r_i$。

**开闭坐标。** 固定前 $m$ 步中除边 $a$ 的状态外的资料。其余未读投影及开闭的两种条件律相互密度比在 $[1/2,2]$。这是因为给定全部投影及其它边后，$a$ 的开闭赔率在 $[v_a/2,v_a]$，其中 $v_a=e^{2\beta r_i r_j}-1$ 已知。以 $G_{m,0}$ 表示置关后的条件概率。用置开条件律对 $f(\cdot,1)-G_{m,0}$ 求平均，平方后换到置关条件律，再插入 $f(\cdot,0)$，得到
$$
                         \rho|\Delta_a G_m|^2\le C(c_a+v_m) .        \tag{6}
$$
去掉置关条件时使用关边概率至少 $e^{-2\beta}$。这里比较的是其余投影和开闭，不比较给定边已开或已关后的完整符号。

把 (5)、(6) 用于高斯桥方差界，再平均前 $l$ 步，得到 $\rho[\operatorname{Var}(G_m\mid\mathcal F_l)]$ 的上界。加上 $v_m$ 就是 (4)，包括至多 $m$ 个梯度项和开闭项。

## 以步号的平方增长

从 $l=j$ 开始，在 (4) 中取 $m=\min(L,(l+2)^2)$，继续从新的 $l=m$ 迭代。因 $v_L=0$，最后
$$
          \boxed{\qquad
                       v_j\le C\sum_{l_a>j}(l_a+2)^{500} c_a .
          \qquad}                                                  \tag{7}
$$
为核对次数，设某一项 $c_a$ 在第 $h$ 轮出现。该轮前的步号小于 $l_a$。把各轮系数相乘，前 $h-1$ 轮的 $m+2$ 的对数和至多 $2\log(l_a+2)$，因每次至少平方增长。最后一轮 $m+2\le2(l_a+2)^2$。故幂次合计至多 $484$，另有 $C^h$。轮数至多 $C'+\log_2\log(l_a+3)$，所以把次数放宽到 $500$ 即够。常数一致于初始已给定的资料和步号。

## 条件熵相加

对第 $l$ 步，置 $u=G_{l-1}$。令
$$
    B_l=
    \begin{cases}
       1,&\text{若本步读投影},\\
       1+\log(1/\tanh(\beta r_i r_j)),&\text{若本步读边 }ij.
    \end{cases}
$$
$B_l$ 在上一步已知。有
$$
         \nu[G_l\log(G_l/u)\mid\mathcal F_{l-1}]
                         \le C B_l u(1-u).                          \tag{8}
$$
零概率项取零。确实，读边时两个结果的概率都至少为 $c_\beta\tanh(\beta r_i r_j)$，故 $G_l/u\le\exp(C B_l)$。读投影时，给定任一新投影 $z_i$，剩余 $f=1$ 的配分与剩余全配分在改变 $z_i$ 时均只差有界倍数。这是因为此前没有读过接触此点的边。若已读开图没有冲突，分子可以把两组端点钉成相反号、在与端点相连的已读开簇内照此给号，其余符号仍自由求和。重加所有未读边时只有至多六条原作用受 $z_i$ 影响，分母同理。若已有冲突，$u=0$。故仍有该密度比上界。将 $C B_l u$ 和 $-u\log u$ 两个上界合用得 (8)。

给定前 $l-1$ 步时，(8) 的 $u(1-u)$ 正是 (7) 取 $j=l-1$ 的 $v_j$。代入并对全部步骤求和，左侧为 $-\nu(f)\log\nu(f)$。再除以 $\nu(f)$，利用
$$
     \mathbf1_{\{a\text{ 关闭}\}}|\Delta_a f|^2
                            = f\mathbf1_{\{a\text{ 是接触边}\}},
$$
由 (3) 得
$$
          \log(\mathcal Z_+/\mathcal Z_-)
            \le C\,\nu\left[
               \sum_{a\in C}(l_a+2)^{500}
                         \sum_{l\le l_a}B_l\ \middle|\ f=1\right] .   \tag{9}
$$
这里的 $C$ 在原条件开闭图上理解。它在盒内及穿边上恰好给出实际全格接触。

现在按原外部记录平均。和[固定投影的尾估计](entropy.md#三维格的次数)一样，实际律中 $B_l$ 的尾统一指数小。对每个 $a$ 在 $C_0\log d(a)$ 截断，截断余项舍去接触指示后仍可取 $C_0$ 足够大使全格可和。余下部分的权至多 $C d(a)^{1503}\log d(a)$，从而得到 (1)。

## 指定位置的结论

在 $N=2,3$ 的零磁化点，[接触比较的条件论证](contact.md#只给定外部记录)给出固定 $o$ 上的
$$
   u_R=\widehat\eta_e\big[r_o\mathbf1_{\{o\leftrightarrow\infty\}}
                                  \mid\text{盒外记录}\big]
                      \le C_o R^{-\kappa}\mathcal Z_+/\mathcal Z_- ,
$$
这里 $D=Q_R$，$\kappa>0$ 用 [XY 同向上界](../interface/stiffness.md#结论)或[三分量单轴外图幂界](rate.md)。若 $\eta\ne\pi$，由 [Goel 定理 9.1 的 XY 结论](https://doi.org/10.5281/zenodo.25484460)和[三分量单轴识别](hemisphere.md)，对任一预选轴总能选某个 $o$ 使 $p=\widehat\eta_e[r_o\mathbf1_{\{o\leftrightarrow\infty\}}]>0$。因 $0\le u_R\le1$，有 $\Pr(u_R\ge p/2)\ge p/2$。在此事件上 $\log(\mathcal Z_+/\mathcal Z_-)\ge\kappa\log R-O_{o,p}(1)$，其余情形该对数也非负。于是 (1) 右侧至少对数增长，证明 (2)。
