# 以高斯径向标记总数作紧化的极小反例

研究推导，待复核。固定 $N\ge2$。目标为任意有限球面图的两点积非负相关。按[高斯平方半径的等价定理](../../../ising-to-o-n/work/continuity/permanent.md#等价定理)，一个反例等价于如下形式存在反例。取有限连通图，精度阵 $K\succ0$ 满足 $K_{ij}=-J_{ij}\le0$ 于 $i\ne j$，令 $X_i\in\mathbb R^N$，
$$
    C_{ij}=X_i\cdot X_j,\qquad R_i=C_{ii},\qquad
    \mu(dX)\propto
      e^{-\frac12\sum K_{ij} C_{ij}}\prod_i R_i^{m_i}\,dX .
$$
$m_i$ 为非负整数。在两点 $a,b$ 读 $A=R_a,\ B=R_b$。定义
$$
     r=\frac{\mu(AB)}{\mu A\,\mu B},\quad
     E_F H=\frac{\mu(FH)}{\mu F},\quad
     D=E_{AB}-E_A-E_B+\mu,\qquad
             \delta_F=E_F-\mu .
$$
只考虑 $r<1$，因而 $a\ne b$。两个测点本身允许有背景标记 $m_i$。

## 极小值必能实现

若有反例，取最小标记总数 $M=\sum_i m_i$，在这个总数上将 $r$ 极小化。则最小值在一张至多 $M+2$ 个点的连通有限实高斯图上达到。所有 $i\notin\{a,b\}$ 有 $m_i>0$。

事实上先积掉未标记、未测试的全部位置。Schur 补保持精度的非正非对角元。正对角伸缩不改变比值，故可令未乘权时的单列协方差 $U=K^{-1}$ 具有单位对角。对 $U$ 取极限。所需各阶矩为 $U$ 条目的多项式，分母在闭包上严格正，因为每个点的未乘权半径几乎处处非零。

若某对的极限相关系数为一，取一个代表，其余位置从 $U$ 删除，极限变量几乎处处相同，合并标记数及测点即可。余下矩阵正定。为证此，考虑各有限矩阵的标准化精度关系
$$
        U_{ij}=\sum_{k\ne i}p_{ik}U_{kj}
                         +\mathbf1_{\{i=j\}}/K_{ii},\qquad
                  p_{ik}=J_{ik}/K_{ii}.
$$
若约化后还退化，存在 $i$ 及子列 $K_{ii}\to\infty$。各 $p_{ik}\in[0,1]$，因为 $U_{ik}\ge p_{ik}$。也可直接利用两处回归
$$
      U_{kj}\ge U_{ki} U_{ij}\qquad(k,j\ne i),
$$
由给定第 $i$ 个高斯后的协方差逐项非负。若全部 $U_{ik}\le c<1$ 于 $k\ne i$，则
$$
             U_{ij}/K_{ii}=\sum_{k\ne i}p_{ik}
                    (U_{kj}-U_{ki} U_{ij})
                          \ge p_{ij}(1-c^2)\qquad(j\ne i).
$$
于是所有 $p_{ij}\to0$，与第一式在 $i=j$ 矛盾。正定极限的精度非对角元仍非正。不同分支独立，若比值小于一，两测点必在同一分支，取该分支即可。最小总数排除损失任何标记。

## 带标记点处的正量

以下固定这样的极小图。设
$$
           H_{ij}=D(C_{ij}),\qquad
                Y_i=D(1/R_i)\quad(m_i>0).
$$
则
$$
 \boxed{\quad
       H_{ij}\ge0,\quad H_{ii}=0,\quad H_{ij}=0\ (J_{ij}>0),
            \qquad Y_i>0 \ (m_i>0).
       \quad}                                                       \tag{1}
$$
前三式为 $\log r$ 对各个精度变量的一阶条件。末式取 $T=1/R_i$。减少一枚标记后的律为 $\mu T/(\mu T)$，以 $T$ 表倾斜因子。该图没有反例，故 $E_A T\le\mu T$，$E_B T\le\mu T$，因为原律是减少标记后再以 $R_i$ 倾斜。又有
$$
      1\le r\,\frac{(E_{AB}T)(\mu T)}{(E_A T)(E_B T)} .
$$
于是
$$
       Y_i\ge\frac{\delta_A(T)\delta_B(T)}{\mu T}
               +(r^{-1}-1)\frac{(E_A T)(E_B T)}{\mu T}>0 .
$$
这个严格性也包括测点和删掉后不再有标记的点。所有积分都有 $m_i\ge1$ 提供的径向幂。

## 每个点的邻居之间必须出现正的一阶费用

在 $i=a$ 时置 $d_i=(r^{-1}-1)/\mu A$，$i=b$ 时用 $\mu B$ 代替，非测点置 $d_i=0$。取 $m=m_i$，则
$$
 \boxed{\quad
       \sum_{\{j,k\}\subset\mathcal N_i} J_{ij} J_{ik} H_{jk}
                =m(N+2m-2) Y_i+(N+4m)d_i>0 .
       \quad}                                                       \tag{2}
$$
无背景标记的测点取第一项为零，无需定义 $Y_i$。这里 $\mathcal N_i$ 是正边邻点集。证明对每个 $F=1,A,B,AB$ 写 $n=m+\deg_{R_i}F$。由普通高斯两次分部，
$$
 E_F |(KX)_i|^2
       =N K_{ii}+2n(N+2n-2) E_F(1/R_i)
$$
其中 $n=0$ 时后一项为零。对四式按 $D$ 作差，左边因 (1) 等于 (2) 左边的两倍。测点多出的项使用
$E_{AB}(1/A)-E_A(1/A)=d_a$，即得右边。特别每点的邻居里必有两点不相邻。与[普通边的局部变分](../enhancement/sprig.md)相比，紧化无需让球面边出现热核段，代价是仍须处理高斯测点及其邻居间的这些缺边。
