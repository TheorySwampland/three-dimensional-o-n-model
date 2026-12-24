# 单色冲突的代价和等振幅端点

**研究推导，待复核。** 在[不同穿通簇的计数](crossing.md)中，两套实际需读的号数已很少。在该计数下，即使先把另一色强制为正，每一色的实际赋值在参考律中仍不太贵。但真实两色赋值的总代价必须大得多。下文把这个差异单独写成一个判据，另在端点振幅相同的有限圆周图上给出一个统一常数的比较。

## 必须同时给定两套号

取[环带](layer.md#寻找壳层)中固定的 $M$ 和选出的 $U$。用[穿出簇](label.md#只有穿出的簇需要读号)的记号。$W$ 含有 $U$ 的全部振幅和两种开闭记录，$x,y$ 只读两色实际需要的穿出簇号，$p_\nu(x,y)$ 是给定 $W$ 后的概率。写
$$
 \begin{aligned}
      L_\nu(x,y)&=\log\frac{p_\nu(+,+)}{p_\nu(x,y)},\\
      A_\nu(x)&=L_\nu(x,+),\qquad B_\nu(y)=L_\nu(+,y).
 \end{aligned}
$$
在 $\pi,\rho$ 中全正的概率最大，因为固定所有振幅后两套符号是铁磁的，给定内部开闭只加入簇号相等约束。故若 $k$ 是两色需读的总号数，
$$
       0\le -\log p_\nu(+,+)\le k\log2,
       \qquad
       L_\nu(x,y)=A_\nu(x)+B_\nu(y)+\ell_\nu(x,y)
$$
其中 $\ell_\nu\ge0$ 是[两色交比](label.md#两色交比)。令 $d=d(R)\ge a n$。则
$$
 \boxed{\begin{aligned}
       \mathbb E_\eta L_\pi(x,y)&\ge (1-10/M)d,\\
       \mathbb E_\eta[A_\pi(x)+B_\pi(y)]&\le 27d/M+o_M(n).
 \end{aligned}}                                                     \tag{1}
$$
第一行由两色交比的式 (4) 得到。为证第二行，先在 $\rho$ 中用条件熵恒等式，
$$
   \mathbb E_\eta L_\rho(x,y)
      \le \mathbb E_\eta[-\log p_\rho(x,y)]
      \le (\log2)\mathbb E_\eta k
           +D(\eta_{W,x,y}\Vert\rho_{W,x,y}) .
$$
最后两项用[数目式 (3)](crossing.md#在选中环带上的数目)及[选中条件 (5)](layer.md#寻找壳层)。再用[单色全正时的密度比](label.md#只有穿出的簇需要读号)，$A_\pi-A_\rho$ 与 $B_\pi-B_\rho$ 一致为 $o_M(n)$，即得 (1)。

特别地，若在所用的全格参考态中能有
$$
     L_\pi(x,y)\le C[A_\pi(x)+B_\pi(y)]+\operatorname{err},
                \qquad \mathbb E_\eta\operatorname{err}=o_M(n)
$$
而 $C$ 与 $M$ 无关，取充分大的固定 $M$ 即排除正比例连通集异常。没有要求控制单个号在任意给定其它号时的概率。这里也可以把 $Ck$ 计入误差，另用数目式 (3)。

## 端点全取同一对振幅

在任意有限 XY 铁磁图中固定一组端点的角，写 $Z(u)$ 为配分，$u$ 是这些端点的角表。其它点无场，所有普通边任意非负。用
$$
                     E(u)=\log Z(0)-\log Z(u)\ge0
$$
表示相对于全对齐的代价，它在统一加角下不变。下面证得
$$
 \boxed{\quad
       E(u)\le 12\big(E(u_X)+E(u_Y)\big)
         \quad\text{若端点的 }(|X|,|Y|)\text{ 均相同}.
       \quad}                                                      \tag{2}
$$
这里 $u_X$ 保留第一色实际符号并把第二色改成全正，$u_Y$ 相反。端点任意多，允许两种符号各自任意分组。此时把端点两色都改成正号给同一个角，故 (2) 正是上一节所需类型的不等式。

先用两个有限角表的平行四边形界
$$
                E(u+v)+E(u-v)\le 2E(u)+2E(v).                      \tag{3}
$$
事实上 $Z(a+b) Z(a-b)$ 是 $a,b$ 的实正定核。将两套角变量写成和角与差角，各边或固定端点作用在联合指数中均为两个相同余弦的积乘非负数，每一项展开后是一个实函数在 $a$ 与 $b$ 的取值之积。见[双角推导](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)。在 $a=(u+v)/2,b=(u-v)/2$ 处用两点 Cauchy 即得 (3)。

设 $A,B$ 为任意两组端点，$0\le t\le\pi$。把符号不同的 $\pm t$ 全折到角 $t$，其余角零不变，给出
$$
     E(t\mathbf1_{A\triangle B})\le
                 E(t(\mathbf1_A-\mathbf1_B)).
$$
确实关于第一轴作反射，固定投影后第二色符号铁磁，固定端点第二色同号给出最大配分。再用 (3) 两次，便有
$$
 \begin{aligned}
  E(2t\mathbf1_{A\cap B})
   &\le 2 E(t(\mathbf1_A+\mathbf1_B))
                    +2 E(t\mathbf1_{A\triangle B})\\
   &\le 4 E(t\mathbf1_A)+4 E(t\mathbf1_B).
 \end{aligned}                                                     \tag{4}
$$

把共同的两种振幅写成 $\cos\alpha,\sin\alpha$，$0\le\alpha\le\pi/2$。令 $A,B$ 分别为第一、第二色取负号的端点集。设 $a=\pi-2\alpha,b=2\alpha$。则
$$
  u_X-\alpha=a\mathbf1_A,\qquad u_Y-\alpha=-b\mathbf1_B,\qquad
  u-\alpha=a\mathbf1_A-b\mathbf1_B+2b\mathbf1_{A\cap B}
                               \pmod{2\pi}.
$$
校正项也可写成 $-2a\mathbf1_{A\cap B}$。取 $t=\min(a,b)$，用 (4) 和[两角夹角单调](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#扭转角与几何代价)，该校正项的 $E$ 至多是 $4(E(u_X)+E(u_Y))$。再用 (3) 合并全部项，得到 (2)。

## 仍需处理的端点

在 (1) 中，给定 $W$ 后的端点有变化的振幅。某些端点还只需要给定其中一色的符号，另一色保留求和。此时 $p_\pi(+,+)$ 相对于全对齐配分也可有损失，不能把它换成 (2) 的 $Z(0)$。(2) 没有证明一般的 (1) 判据。
