# 给一枚同点二荷加实横场后的四阶展开

**研究推导，待复核。** 本页为[两条弱臂的亏损](atom.md)证明带随机场时的实根判别式。用[普通桥](../tensor/cut.md)的有限零场铁磁球面，$3\le N<\infty$。三根实际正交色记作 $X,Y,Z$，$z=X+\mathrm iY$。特别地，随机场将放在 $z$ 的虚轴 $Y$，半负二次作用放在第三轴 $Z$。平面旋转在加场后不必保留。

## 假设与结论

考虑一列有限图，每图取非负位置权 $I,U,W$ 和对角非负权 $\lambda_i$。记 $V(i,j)=\langle z_i\bar z_j\rangle$，对窗作双线性延拓。要求
$$
 \begin{aligned}
       V(I,U)+V(I,W)&\le C,\\
       \sum_{ij}\lambda_i\lambda_j V(i,j)^2&\le C,\qquad
       \sum_i \lambda_i V(i,E)^2\le C\quad(E=I,U,W).
 \end{aligned}                                                       \tag{1}
$$
允许 $V(W,W)$ 或 $V(I,I)$ 发散。取独立标准实正态数 $\xi_i$，实 $t$，写
$$
 \begin{aligned}
  \mathcal H(t)&=t\sum_i\sqrt{\lambda_i}\xi_iY_i
                      -\frac{t^2}2\sum_i\lambda_i Z_i^2,\\
  F_t(\alpha,\beta)
    &=\left\langle z_I^2
                 e^{\mathrm i \alpha\bar z_U+\mathrm i\beta\bar z_W
                                              +\mathcal H(t)}\right\rangle .
 \end{aligned}
$$
始终按零场的配分归一。假设
$$
                   F_0(\alpha,\beta)\longrightarrow -c(\alpha+\beta)^2,
                   \qquad c>0.                                      \tag{2}
$$
固定 $\rho\in\mathbb R$，记 $D=W-U$，使用下面的实随机变量，$[t^j]$ 指幂级数系数，
$$
       B=[t]\,\partial_w F_t(w-\rho,\rho)\big|_{w=0},
       \qquad H=[t^2]F_t(-\rho,\rho).
$$
则
$$
         \boxed{\qquad
                \liminf \left(\mathbb E_\xi B^2+
                               2c\,\mathbb E_\xi H\right)\ \ge\ 0 .
                 \qquad}                                            \tag{3}
$$
$\rho$ 允许沿列有界变化。用旋转平衡直接取系数有
$$
 \begin{aligned}
 B&=-\sum_i\sqrt{\lambda_i}\xi_i
    \left[
      \tfrac12\langle z_I^2\bar z_i\bar z_U\rangle+
      \tfrac{\rho^2}4\langle z_I^2 z_i\bar z_U\bar z_D^2\rangle
    \right],\\
 \mathbb E_\xi H&=\tfrac12\sum_i\lambda_i
                 \left\langle z_I^2(Y_i^2-Z_i^2)
                                      e^{\mathrm i\rho\bar z_D}\right\rangle .
 \end{aligned}                                                       \tag{4}
$$
下面证明 (3)。要点是控制负荷源的**总次数至多四**的系数。高于四阶的部分由实根性单独估计。

## 两张表上的指数界

对每个固定 $p,q\ge0$，置 $S=z_I^2\bar z_U^p\bar z_W^q$。有
$$
            \sup_{|t|\le\epsilon}\mathbb E_\xi
                \left|\left\langle S e^{\mathcal H(t)}\right\rangle\right|^2
                             \le C_{p,q}                             \tag{5}
$$
对复 $t$ 也成立，$\epsilon>0$ 可依赖 $p,q$ 和 (1)。为证，取独立副本，撇号表示副本，令
$$
    A=\sum_i\lambda_i(Y_i^2-Z_i^2),\quad
    A_0=\sum_i\lambda_i(X_i^2-Y_i^2),\quad
    C_Y=\sum_i\lambda_i Y_i Y'_i,\quad C_X=\sum_i\lambda_i X_i X'_i .
$$
平均正态数后，(5) 左边的期望是
$$
       \left\langle S\,\overline{S'}\,
               \exp\big((t^2 A+\bar t^2 A')/2+|t|^2 C_Y\big)\right\rangle .
$$
它受以下量上控，$h=|t|^2/2$，
$$
         C_{p,q}'\left\langle S\,\overline{S'}\,
                    \exp\big(h(A_0+A_0')+2h C_X\big)\right\rangle . \tag{6}
$$
这里没有用 $|S|^2$ 的真空矩。

先证明 (6)。展开两张表间的指数，在每份中固定全部附加实端 $Y_i$。用[对称矩阵切口 (1)](../tensor/cut.md#原格点恒等式)，对 $S$ 及这些实端的所有配对读普通链。设 $T=e_Ye_Y^{\mathsf T}-e_Ze_Z^{\mathsf T}$，$a,b$ 是一条链首尾的颜色，按 $x_a=\sqrt2\, a\cdot s$ 规范。给定链的实际时间 $T_i^\gamma$，指数 $e^{t^2 A/2}$ 在这条链上给
$$
               a^{\mathsf T} e^{sT} b,\qquad
                 s=\tfrac12 t^2\sum_i\lambda_i T_i^\gamma ,
$$
其余给含剩余半径的真空指数。说明同处重复切口的计数。对有编号的任意多枚标记，给定在各次停留内的出现次序，若一段长度为 $\ell$ 的停留内放入 $m$ 枚切口，恢复成 $m+1$ 段的单纯形体积为 $\ell^m/m!$。每一枚的两个槽有两种辨认法，抵消增加接合的 $1/2$。求和 $m!$ 种次序，同一个矩阵的乘积不变，故给 $\ell^m$。无开路经过的标记留在余图。见[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)。对各链分配编号，指数的阶乘恰使链因子相乘。有限图上各次求和绝对收敛，也可先在每个有限阶读系数。

把 $T$ 换成 $T_0=e_Xe_X^{\mathsf T}-e_Ye_Y^{\mathsf T}$，$s$ 换成 $|s|$，附加实端全部改成 $X_i$。平方差的余图指数取模后受新指数支配，因为余图允许整体旋转，平方差的奇数矩为零。开链上有以下逐项比较。

* 两特殊端以 $(e_X\pm\mathrm i e_Y)/\sqrt2$ 表示。同号时原系数为 $(1-e^s)/2$，其模至多 $\sinh|s|$，恰为新系数。异号时原系数为 $(1+e^s)/2$，其模至多 $2\cosh|s|$，为新系数的两倍。
* 有一端或两端为附加实端时，模至多为相应的新系数。实际色 $Y$ 的向量为 $e_Y/\sqrt2$，与任一特殊端或另一实端配对时，该界都是 $e^{|s|}/2$。

需付二倍的链数只依赖 $p,q$。对另一张表同样比较，求和所有附加端就得到 (6)。

最后估计 (6)。其每项按 $A_0=\sum\lambda_i\operatorname{Re}z_i^2$、$X=(z+\bar z)/2$ 展开后为非负平面矩。用[特殊腿抽取](ring.md#先在相邻壳上放大指数)的证明，在每张表上把 $S$ 的 $2+p+q$ 枚特殊腿用[多标签交换 (4)](../../large-charge/labelexchange.md#多标签交换)逐枚抽走。这里列出 (1) 所需的全部代价。在 $A_0,A'_0,C_X$ 的总次数 $n$ 下，抽取与选择伙伴只损失 $C_{p,q}^{n+1}$，因为特殊腿数固定。两特殊腿直接相接只能为 $I$ 与 $U,W$ 之一。若一份二次因子的两腿分别被抽走，付 $\sum_i\lambda_i V(i,E)V(i,E')$，由 (1) 有界。只抽一腿时，留下的线性窗权为 $\lambda_i V(i,E)$，其二矩至多
$$
        \left(\sum_i\lambda_i V(i,E)^2\right)
              \left(\sum_{ij}\lambda_i\lambda_j V(i,j)^2\right)^{1/2}.
$$
这是对矩阵 $\sqrt\lambda V\sqrt\lambda$ 用二阶范数。所需固定高矩由非负窗的磁矩界给出。完整的二次因子可重新合并成真空中的幂；由[无迹场](../../large-charge/tensorpressure.md)和[副本重叠](../reconnect/overlap.md)，三种真空变量的 $l$ 阶范数均至多 $C l$。因而用 Hölder 得总次数 $n$ 的每份未除阶乘矩至多 $C_{p,q}^{n+1}n!$。求级数即得 (5)。

## 四阶以后由实根性控制

每个实 $t$ 和每个样本，$F_t$ 在 $\alpha,\beta$ 下有实稳定多项式逼近。确实用[实锥管 (1)](../../continuity/cone-source.md#实铁磁图)，负二次作用只在第三色，实横场可在第二色。先给各源取 $-\mathrm i$ 倍，正端 $I$ 的变量微分两次后在实轴取零，再同时对所有变量反号。取实平移、闭锥方向、微分及实轴特化均允许，由严格方向逼近及 Hurwitz 定理即可，允许恒零。因此每条非负射线上的函数及其二阶导数都是实根多项式的紧一致极限，且对任意实 $\rho$，
$$
     \big(\partial_w F_t(w-\rho,\rho)\big)^2-
           F_t(w-\rho,\rho)\,\partial_w^2 F_t(w-\rho,\rho)\ge0
                         \qquad(w\in\mathbb R).                    \tag{7}
$$

写 $F_t=\sum_{n\ge0}P_n(\alpha,\beta;t)$，其中 $P_n$ 为总次数 $n$ 的齐次项。对 $0\le n\le4$，(5) 和复圆周积分表明每一系数到 $t^2$ 阶的展开在 $L^2(\xi)$ 中余项为 $O(|t|^3)$，前三个系数本身也一致二阶有界。零阶只在 $n=2$，一次只在 $n=1,3$，二次只在 $n=0,2,4$，由平面荷平衡。给定 $K\ge1$，以至少 $1-C/K^2$ 的概率，以上所有展开系数及余项除以 $|t|^3$ 后的模都至多 $K$。固定充分小的 $t>0$，在充分后面的图上，(2) 的二次系数误差也可要求至多 $t^3$。

在此事件上取 $a,b\ge0$，$a+b=1$，令 $f(s)=F_t(sa,sb)$。有
$$
            f''(0)=-2c+O_K(t^2),\quad
            f'''(0)=O_K(t),\quad f^{(4)}(0)=O_K(t^2).
$$
取 $t$ 对 $K$ 充分小。将 $f''(s)/f''(0)$ 用实根多项式逼近，对逼近式 $\prod(1+\ell_j s)$，$\sum\ell_j=O_K(t)$、$\sum\ell_j^2=O_K(t^2)$，因而
$$
        \left|f''(s)/f''(0)\right|
                     \le \exp(C_K t|s|+C_K t^2 |s|^2) .
$$
直接用 $|1+z|\le\exp(\operatorname{Re}z+|z|^2/2)$ 再取限即可。半径 $1/t$ 的圆上取系数，得到
$$
                   |P_n(a,b;t)|\le C_K t^{n-2}\qquad(n\ge2).
$$
对任意复紧集 $|\alpha|+|\beta|\le R$，右边多乘 $(C R)^n$ 已足够。事实上先在 $a=j/n,b=1-j/n$ 作 Lagrange 插值，再齐次化，每个基函数分母模为 $j!(n-j)!/n^n$，分子模至多 $R^n$。因此 $n\ge5$ 的整个尾部在该紧集为 $O_{K,R}(t^3)$，各固定阶微分也然。此处实根估计只在**非负**射线上用，最后才回到负荷的有号差。

## 取判别式

在上述事件上，由四阶展开及尾界，
$$
 \begin{aligned}
     F_t(-\rho,\rho)&=t\,B_0+t^2 H+O_K(t^3),\\
     \partial_w F_t(-\rho,\rho)&=t\,B+O_K(t^2),\\
     \partial_w^2 F_t(-\rho,\rho)&=-2c+O_K(t),
 \end{aligned}
$$
这里 $\partial_w$ 指对第一自变量微分，$B_0=[t]F_t(-\rho,\rho)$。在应用中可以直接验证 $\mathbb E_\xi B_0^2\to0$，但其实无需此条件。用同一事件同时控制 $t,-t$ 的展开，补集概率仍为 $O(K^{-2})$。对这两个值分别用 (7) 得 $|2c\,t B_0|\le C_K t^2$，于是 $B_0=O_K(t)$。再将两个判别式相加，$2c\,t B_0$ 相消，乘上二阶导数余项的贡献已是 $O_K(t^3)$。故在该事件上
$$
                       B^2+2c H\ge-C_K t .
$$
补集上保留 $B^2\ge0$，由 (5) 给出的 $H$ 的二阶界，补集的损失至多 $C/K$。先取列下极限，再送 $t\downarrow0$ 及 $K\to\infty$，得到 (3)。

## 正交实横场给出的二阶差

同一组假设下还需要
$$
       \boxed{\quad
       \liminf\sum_i\lambda_i
            \left\langle z_I^2\bar z_D^2
                    \left[\frac{X_i^2+Y_i^2}{2}-Z_i^2\right]
                                                    \right\rangle\ge0 .
       \quad}                                                       \tag{8}
$$
在[同根占用 (5)](../reconnect/occupation.md#正时间指数与仿射均值)的条件下这里取等。为避免在 (1)–(2) 外再要求纪录条件，给出只需一侧的证明。

写 $S_k=z_I^2\bar z_W^k\bar z_U^{2-k}$，$k=0,1,2$。用第三色实横场，令
$$
       A_k(t)=
       \left\langle S_k
             \exp\left(t\sum_i\sqrt{\lambda_i}\xi_i Z_i
                                   -\frac{t^2}{2N}\sum_i\lambda_i\right)
                                                             \right\rangle .
$$
每个样本都有 $A_1(t)^2\ge A_0(t)A_2(t)$。确实旋转平面仍保留，正源取两次导数后负源总次数恰为二，按[独立荷源稳定](../../continuity/cone-source.md#两个独立荷源及定向作用)的实根判别式即可。正态平均 $A_k A_l$，在两张图上得
$$
   \left\langle S_k S'_l
          \exp\left(\frac{t^2}2(Q+Q')+
                          t^2\sum_i\lambda_i Z_i Z'_i\right)\right\rangle ,
       \qquad Q=\sum_i\lambda_i(Z_i^2-1/N).
$$
上式在固定小复圆盘有一致上界。按 (6) 的证明，展开重叠后，将 $T$ 改为 $e_Ze_Z^{\mathsf T}-\operatorname{Id}/N$。两同号特殊端之间系数为零，异号的模至多 $e^{|s|}$，由 $2\cosh|s|$ 上控。附加实端改成 $X$ 仍可上控。余图上的 $Q$ 是含剩余半径的固定无迹式，写成 $N$ 项平方差的平均，即 $N^{-1}\sum_{b=1}^N (Z^2-(s^b)^2)$，取实部、用凸性再分别旋转即可由 $A_0$ 的真空指数上控，此处 $A_0$ 指 (6) 中的平方差。故仍归结到 (6) 的特殊腿抽取。

记 $d_k=\langle S_k\rangle$，$q_k=\langle S_k Q\rangle$。同一估计在只用一张表时成立，因而 $q_k$ 一致有界。扰动的重叠项一次均值为零，由第三色反射。平均判别式即给
$$
      d_1^2-d_0d_2+
          \tfrac12 t^2(2d_1 q_1-d_2 q_0-d_0 q_2)+O(t^4)\ge0 .
$$
由 (2) 每个 $d_k\to2c>0$。先取列极限再令实 $t\to0$，得 $\limsup(q_2-2q_1+q_0)\le0$。最后在 $S_k$ 下第三轴外的其余横轴与第三轴等权，用球长为一得方括号的读数恰为 $-N/2$ 乘 $Z_i^2-1/N$ 的读数，故得 (8)。
