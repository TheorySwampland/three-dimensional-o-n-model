# 记录内的场箭匹配和开迹上的能量

**研究推导，待复核。** 使用[删腿开迹](field-switch.md)的有限圆周图及其单份系数 $A_b$，固定 $V,b$。普通边用两个方向分开的 Taylor 赋值 $n_{ij}$，每支箭权记为 $t_{ij}=t_{ji}>0$，场重数为 $k_i$、单箭权为 $u_i>0$。令 $B=\sum_i b_i\ge1$。用下标 $b$ 表示单份赋值的条件律，写
$$
      a_i=\mathbb E_b k_i,\quad L=\operatorname{diag}(a),\quad
                     C=L-\operatorname{Cov}_b(k).
$$
这里 $C$ 是[场重数的二阶矩阵](field.md#记号与结论)。若用于[两份之间移动强度](../center/bridge.md)，这里的单份可取其中任意给定比例 $s>0$ 的那份，$t_{ij}=s c_{ij}$。

## 给定净次数的全部匹配

在**同一个** $b$ 上取两份独立赋值。第二份全部反向，与第一份合并。在各物理点独立均匀配对入出箭，不在鬼点配对。除闭迹外，恰有 $B$ 条开迹，各自从第二份中的某个场箭位置 $l$ 到第一份中的某个场箭位置 $m$。端点允许重合，普通边数也可以为零。令 $N_{lm}$ 为这两点间从 $l$ 到 $m$ 的匹配数。则
$$
                 \boxed{\qquad \mathbb E N_{lm}=C_{lm}.\qquad}     \tag{1}
$$
这里和下文的 $\mathbb E$ 均对上述两份及配对一起取平均。若从第二份位于 $l$ 的场箭中按计数选一枚，则它所接位置的 Palm 概率为 $H^b_l$。

事实上，取任意实列 $\lambda$，写 $Y=(k^1-k^2)\cdot\lambda$，则
$$
          Y=\sum_{\gamma:l\to m}(\lambda_m-\lambda_l).
$$
闭迹和开迹各自均可在差方向独立反向，保持和方向和无向配对。换层时两个 $b$ 均不变，权保持，详见[合并赋值](field-switch.md#合并两份赋值)。因此 $\mathbb E N$ 对称，行和为 $a$。任意两条不同开迹对 $Y^2$ 的交叉项平均为零，故
$$
  2\operatorname{Var}_b(k\cdot\lambda)
      =\mathbb E Y^2=\sum_{l,m}\mathbb E N_{lm}(\lambda_m-\lambda_l)^2 .
$$
比较二次型及行和得到 (1)。也可在已选两枚场箭上作降阶乘，所余两腿直连概率恰为 $1-d_{lm}$。

## 一个普通副本是否属于开迹

固定有向边 $(i,j)$，记
$$
    b'=b-i+j,\qquad
    d_{ij}^*=\frac{A_{b+j} A_{b-i}}{A_b A_{b'}},\qquad
    r_{ij}=\mathbb E_b n_{ij}=t_{ij}A_{b'}/A_b .
$$
$d_{ij}^*$ 是以 $b+j$ 为背景的 $d_{ij}$。在上述两份赋值里，按第一份中 $i\to j$ 副本的计数选一支，则
$$
   \boxed{\qquad
       \Pr_{ij}^{\rm Palm}\{\text{该副本在开迹中}\}=d_{ij}^* .
   \qquad}                                                          \tag{2}
$$
确实删去指定箭头，保留两端半边与配对，原来第一份的散度从 $b$ 变为 $b'$，第二份仍为 $b$。所添两腿若直连，原箭头在闭迹中。两腿若都到达鬼点，原箭头就在开迹中。结果由[两腿的接法](field-switch.md#两种端点接法)给出。

取实列 $\lambda$，写 $f(b)=a\cdot\lambda$，$\Delta_{ij}f=f(b)-f(b')$。若 $m,l$ 是指定副本所在开迹的终、起位置，则
$$
       \mathbb E_{ij}^{\rm Palm}
           [\lambda_m-\lambda_l\mid\text{在开迹中}]
                           =-\frac{\Delta_{ij}f}{d_{ij}^*}.          \tag{3}
$$
左边先乘开迹概率，用 $Y$ 代替所在轨道的端差。其余开迹可独立反向故贡献为零，指定边在闭迹的情况也给零。删去一枚第一份箭头后，$Y$ 的平均就是 $f(b')-f(b)$。当 $d_{ij}^*=0$ 时分母版本不使用，$\Delta_{ij}f=0$。

## 带分支分母的平方

定义
$$
        J_b(\lambda)=\sum_{i,j}r_{ij}
                     \frac{(\Delta_{ij} f)^2}{d_{ij}^*} ,
$$
和取所有有向普通边，零分母的项取零。令 $|\gamma|$ 为开迹的普通步数。由 (2)、(3) 及条件 Jensen，
$$
         J_b(\lambda)
           \le\tfrac12\,\mathbb E\sum_{\gamma:l\to m}
                     |\gamma|(\lambda_m-\lambda_l)^2.               \tag{4}
$$
这里 $1/2$ 来自两份交换对称。右边若去掉额外的 $|\gamma|$，就等于 $\operatorname{Var}_b(k\cdot\lambda)$。因此用 (4) 配合热流积分仍有步数损失。

有另一个精确的变分表示。给有向边取独立实数 $g_{ij}$，不要求反对称。对开迹 $\gamma$，记 $U_g(\gamma)$ 为其上第一份的全部 $g_{ij}$ 之和减去第二份的全部 $g_{ij}$ 之和，$i,j$ 均按**该副本反向前**的书写方向。记 $V_g(\gamma)$ 为两份所有这些数的平方之和。则
$$
 \boxed{\qquad
   J_b(\lambda)
    =\sup_g\mathbb E\sum_{\gamma:l\to m}
             \left[(\lambda_m-\lambda_l)U_g(\gamma)
                              -\tfrac12 V_g(\gamma)\right].
 \qquad}                                                            \tag{5}
$$
对第一份用 (3)，第二份交换后端差反号，故线性项等于 $-2\sum r_{ij}g_{ij}\Delta_{ij}f$。由 (2) 二次项为 $-\sum r_{ij} d_{ij}^* g_{ij}^2$，逐项优化得证。取 $g_{ij}=\lambda_j-\lambda_i$，开迹的 $U_g$ 就是端差。对 (5) 的普遍上界须利用给定记录后开迹本身仍有的不确定性。这里只对固定 $g$ 优化，未准许它读到实际开迹。

例如若能在有关的记录权下，以常数 $K$ 证明
$$
         \mathbb E\sum_\gamma U_g(\gamma)^2
                      \le K\mathbb E\sum_\gamma V_g(\gamma)
                       \qquad\text{对任意 }g ,
$$
则 Cauchy 与 (5) 给 $J_b(\lambda)\le K\operatorname{Var}_b(k\cdot\lambda)$。这个充分条件要求以开迹实际经过的次数付费。若把所有闭迹也放入右侧，所得结论没有分支分母的增益。
