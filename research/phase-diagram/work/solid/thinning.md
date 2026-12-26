# 在一整片普通双流内随机抽读颜色

研究推导，待复核。沿用[共用汇点的两份物理流](junction.md#结论)的记号，红色从 $x=-R e_1$ 到 $i$，蓝色从 $y=R e_1$ 到 $i$，$i\in Q_{\lfloor R/8\rfloor}$。提供全格中每支箭头的底边、编号与物理方向 $\mathcal U$，另在指定的区域内**逐支**独立披露一部分颜色。这里不改变两份流的实际强度，也不按披露结果给图改权。

## 结论

假设 $\beta_\chi<\beta_c$，在开温带内几乎每个 $\beta$ 取全格自由态。取 $W\subset E(Q_{\lfloor R/2\rfloor})$，每条 $e\in W$ 给定一个 $q_e\in[0,1]$，在 $e$ 上按概率 $q_e$ 逐支独立选取，所选编号记作 $I$，其颜色记作 $C_I$。置
$$
     D(q)=\mathbb E\|\mathcal L(C_I\mid\mathcal U,I)
                         -\mathcal L(-C_I\mid\mathcal U,I)\|_{\rm TV}.
$$
对任意固定 $A<\infty$ 及 $\epsilon>0$，有
$$
        \boxed{\quad
        D(q)^2\le C_{\beta,A,\epsilon}
             R^{-3/2+\epsilon}\sum_e q_e
      \quad\left(\sum_e q_e^2\le A,\quad 0\le q_e\le1\right).
        \quad}                                                       \tag{1}
$$
$\epsilon$ 可以任意小。特别在中间整片 $O(R^2)$ 的割面按 $q_e=1/R$ 抽读，$D(q)\le R^{-1/4+o(1)}$。在整个中部三维盒按 $R^{-3/2-\delta}$ 抽读，$D(q)\le R^{-\delta/2+o(1)}$，$\delta>0$ 固定。这两种抽读的颜色个数期望分别与 $R$ 及 $R^{3/2-\delta}$ 同阶。每条键的重数期望[有一致上界](../xy/coin.md#只在两个点不配对)，而从真空到给定荷表的平均重数不减，真空还有孤边下界。

在[选出的正下密度尺度](renewal.md#取尺度和根数)，若先在 $Q_{\lfloor R/8\rfloor}$ 中均匀选汇点，并要求 $q$ 不依赖 $i$，则 (1) 的 $R^{-3/2+\epsilon}$ 可以换为 $R^{-3+\epsilon}$。这里平均在平方之前，汇点仍由完整的无色有向记录决定。特别在整个中部三维盒用 $R^{-3/2}$ 的抽读率，平均后的总变差至多 $R^{-3/4+o(1)}$。

把蓝色反向后，若删去 $I$ 中的每支箭头，$x$ 无法有向通到 $y$ 的概率也至多为相应的 $D(q)$ 上界。在有限盒用[按原方向换色 (9)](junction.md#不读颜色的外部路)的支持论证，逐支披露和整键披露完全相同，送全格仍只有有限组箭头被删。

## 奇数阶的精确母函数

取有限图，$a=x-i,b=y-i,h=a-b,h'=a+b$。以 $N_h(k)$ 表示无向总表 $k$ 的带标号定向数，$\sigma$ 为散度 $h$ 的均匀定向。记
$$
      m_H(k)=\mathbb E\left[\prod_{v\in H}\sigma_v\mid k\right]
$$
其中 $H$ 是有编号箭头的一个子集，$e(v)$ 是其底边。沿用[定向列的积分](junction.md#交换一列的散度)，用 $\mathbb E_h$ 表示 $k$ 的权正比于 $N_h(k)^2$ 乘原有阶乘权。记 $J^\pm_e=J_e(1\pm q_e)$，$W$ 外 $q_e=0$，配分写为 $Z,Z^\pm$，散度 $h$ 的归一化矩写为 $G,G^\pm$。则
$$
  \boxed{\quad
    \mathbb E_h\sum_{|H|\ {\rm odd}}m_H(k)^2
                \prod_{v\in H}q_{e(v)}
          =\frac{Z^+ Z^-}{Z^2}\frac{G^+-G^-}{2G} .
       \quad}                                                        \tag{2}
$$
事实上对两列独立定向 $\sigma,\widetilde\sigma$ 展开
$\prod_v(1+q_{e(v)}\sigma_v\widetilde\sigma_v)$，取均值时每项读出相应的平方。按两列同号、异号恢复物理流，正好是有源份改为 $J^+$、真空份改为 $J^-$。把 $q$ 同时反号再作半差，得到 (2)。

按 $k,I$ 给定后，$\sigma_I$ 的律相对独立公平号的密度的 Walsh 系数是 $m_H(k)$，$H\subset I$。与整列反号律之差只留奇阶，故相应的总变差平方至多为 $\sum_{H\subset I,\ |H|\ {\rm odd}}m_H(k)^2$。设 $d(k)$ 是对 $I$ 平均以后的这个总变差，先取 Jensen，再用逐支独立性，有
$$
                \mathbb E_h d(k)^2\le
                     \frac{Z^+ Z^-}{Z^2}\frac{G^+-G^-}{2G}.        \tag{3}
$$
在本页的共用汇点图，给定 $k$ 以后另一列有散度 $h'$，其方向就是 $\mathcal U$ 所透露的方向。它不影响第一列的条件律。颜色由两列逐支相乘给出。因此由[交换一列 (3)](junction.md#交换一列的散度)，
$$
          D(q)^2\le \Gamma\,\frac{Z^+ Z^-}{Z^2}
                                        \frac{G^+-G^-}{2G},
    \qquad  \Gamma=\frac{c(h)c(h')}{c(a)^2 c(b)^2}
                                          \le C_\beta R^{3/2}        \tag{4}
$$
最后一个不等式在三维充分大的盒上用[位置比较 (8)](junction.md#中部的逐边费用)。均匀汇点的版本在所选尺度上可将 $\Gamma$ 换成常数。确实 $d(k)$ 不依赖 $i$，故只需用混合律相对 $\mathbb E_h$ 的密度的二次矩，而[平均外路的计算 (10)](junction.md#将汇点放在小盒内平均)对 $L=\lfloor R/8\rfloor$ 给出常数上界。

## 交换强度的配分费用

以下在三维全格估算 (4) 右端各项的极限。改变有限组键的配分比为真空中局部指数均值，沿自由盒穷竭收敛。固定满足[中部逐边预算 (7)](junction.md#中部的逐边费用)的 $\beta$，再要求全格最近邻点积 $\gamma(\beta)$ 在该处有有限导数。后项由单调性在几乎每处成立。对一组任意的有限变化 $z_e$，记 $Z_z/Z$ 为把 $\beta$ 改成 $\beta+z_e$ 的配分比。只要 $\beta+z_e\ge0$，
$$
       \left|\log\frac{Z_z}{Z}-\gamma(\beta)\sum_e z_e\right|
                       \le C_\beta\sum_e z_e^2 .                     \tag{5}
$$
将变化按模从小到大依次完成。每条键变化时，若 $|z_e|$ 充分小，整张图的强度都在 $\beta\pm|z_e|$ 内，故由 Ginibre 其点积距原值至多 $C_\beta |z_e|$。若 $|z_e|$ 不小，此处只用点积有界。分别积分再相加即得 (5)。取 $z_e=\pm\beta q_e$，(4) 中的配分费用至多为 $\exp(C_\beta A)$。

## 改强以后的导数

写 $g_e(J)=\partial_{J_e}G_J(x,y)$。对 $-1\le s\le1$，置
$$
             J(s)_e=\beta(1+s q_e),\qquad
             J_*(s)_e=\beta(1+s q_e)^k ,
$$
这里 $k\ge2$ 改指固定整数，与上面的总表无关。两份变化都可用 (5)。由[配分平方乘导数的非负级数](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)，各键上的指数都可用同一份 Hölder，
$$
         g_e(J(s))\le g_e(J)^{1-1/k}\, g_e(J_*(s))^{1/k}
           \frac{Z^{2-2/k} Z(J_*(s))^{2/k}}{Z(J(s))^2}.
$$
先在有限盒取此式，再传入全格。零耦合可由正值取极限。由 (5) 及
$\left|(1+s q_e)^k-1-ksq_e\right|\le C_k q_e^2$，最后的因子至多为 $\exp(C_{\beta,k} A)$。而 $g_e(J_*(s))\le1$，故
$$
        \frac{g_e(J(s))}{G}
        \le C_{\beta,k,A}R^{3/(2k)}
              \big(R^{-3}\log^C(2R)\big)^{1-1/k}
        \le C_{\beta,\epsilon,A} R^{-3+\epsilon}
                   \qquad(e\in W).
$$
这里先取 $k$ 充分大，使用了 $G\ge c_\beta R^{-3/2}$。沿 $s$ 在 $[-1,1]$ 积分，(4) 即给 (1)。有限窗内读到的任何标记及 $\mathcal U$ 的局部记录都随穷竭按总变差收敛。逐窗放开 $\mathcal U$，如[全格换色](junction.md#路在无穷远的情形)即得结论。

这里的平方和预算针对预定的抽读率。它不能支付把一整张隔面的每支箭头都透露出来。
