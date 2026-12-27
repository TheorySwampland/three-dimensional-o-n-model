# 局部费用换成固定参照下任意高幂稀有的检测

**研究推导，待复核。** 这是[双壳比较](annuli.md)的多壳版。用[固定参照的实际链](../rarity/lift.md)上任一所需的时刻，$p$ 为全格真实联合律，细层字母边缘仍写 $p$，$q$ 为同一步的不动字母律。$d$ 为同参距离，$\mathscr L=\log(e/d)$。在全部所需的固定倍 $\mathscr L$ 步内假定 $d_{\rho,B_n}\le C d(1+n)^a$；以下用到它的[体积推论 (2)](sparse.md#结论)。不要求实际侧的完整物理空间由磁场生成。

## 参数与结论

取固定 $\varepsilon>0$、$0<\delta<1/20$、$h=b^k\asymp d^{-\varepsilon}$。以下长度以细格胞边长为单位，换回原格时整数壁取最近格层。给定
$$
          3\varepsilon\delta<\kappa<\rho,\qquad
            0<\eta<\rho-\kappa,\qquad M>\rho,\quad A>0.
$$
例如在 $3<\alpha<D(P)$ 时可先取 $\rho/\alpha<y<\rho/3$，再取小的 $\varepsilon,\delta$，使 $\kappa=10\varepsilon\delta$ 满足
$$
           \max(3y,3\rho/4)<\eta<\rho-\kappa .
$$
给任一 $[0,1]$ 的局部费用 $V$，只读 $i+B_{\mathscr L^{C_*}}$ 的细字母和本地私有资料，要求 $p(V)\le d^{\rho-\kappa}$。允许 $V$ 用本地真角，只要是从本格胞的真角和私有数产生，且没有共用远处随机数。

存在一件事件 $E'$，**只读同一张细层字母表**的 $i+B_{h^\delta}$，满足
$$
 \boxed{\qquad
       p(E')\le d^{\rho-\kappa},\qquad q(E')\le d^M.
       \qquad}                                                      \tag{1}
$$
对任意 $[0,1]$ 的外乘子 $G$，只读 $i+B_{h^\delta}$ 外的真格资料和私有数，有
$$
 \boxed{\qquad
              P(VG)\le P(\mathbf1_{E'}G)
                                  +C d^\eta P(G)+d^A .
       \qquad}                                                      \tag{2}
$$
这里 $P$ 可取 $p$，也可取任一原格同心或偏心四倍自由盒上的联合律，要求 $i+B_{2h^\delta}$ 严格在该自由盒的一半内。统一用同一张实际报告通道，在自由盒内不重新定标。$G$ 可含其它层的全部读数，只须所用祖先格胞和随机数与内端分离。特别地若 $G$ 是高一层检测投掉近处末位后的剩余事件，仍可使用 (2)。所有 $E'$ 的定义只用 $p,V$、固定参数与壳的位置，不用 $G$ 或自由盒。

## 同一份实际预测

令 $\lambda=\rho-\kappa-\eta>0$。取整数 $n>4(M+1)/\lambda$，置
$$
      e_j=\delta j/(2n),\quad
      r_j=\lfloor h^{e_j}\rfloor,\quad
      w=\lceil\mathscr L^K\rceil,\qquad 1\le j\le n.
$$
$K$ 取充分大的固定数，后文只需 $K>1$ 且 $K$ 乘[反向转换 (1)](../entropy/iterate.md)的正指数大于一。每个壳 $W_j$ 给出半径 $[r_j,r_j+w]$ 内的全部细字母，中心均为 $i$。置
$$
       b_j=p(V\mid W_j),\qquad
              E_j=\{b_j>d^\eta\},\qquad E'=\bigcap_{j=1}^n E_j .
$$
所有壳均远大于 $w+\mathscr L^{C_*}$，且最外半径小于 $h^\delta/4$。在 $p$ 下，Markov 不等式给 $p(E_j)\le d^\lambda$。

在第 $j$ 道壳外半径 $2r_j$ 取一张完整原格真壁 $S_j$，使之不碰壳所用格胞的任何真角。按[真实完整环](../relative/matched.md#结果)及条件总变差的定义，
$$
              D_j=\big|p(V\mid W_j,S_j)-b_j\big|,\qquad
              p(D_j)\le C(1+r_j)^C e^{-cw}.
$$
$S_j$ 和 $W_j$ 均在自由盒核心。**给出真壁**时内部角核在全格和自由盒逐值相同，壳中私有实验也未改变。因此这里的第一项正是 $P(V\mid W_j,S_j)$，第二项一律保留原来的 $p$ 预测。在自由盒版本中，先对私有处理取条件期望，用所引反向转换于 $[0,1]$ 的局部读数 $D_j$，可得任意预定 $A'>0$ 下
$$
                         P(D_j)\le d^{A'}.
$$
这里不需对一张不寻常的给定真壁作转换。给 $S_j,W_j$ 后，$V$ 与 $G$ 条件独立，所以
$$
               P(VG\mathbf1_{E_j^c})
                    \le d^\eta P(G)+P(D_j).
$$
对 $j$ 求和，$A'$ 略大于 $A$，便是 (2)。

## 各壳同时在固定不动律下发生

对只读 $i+B_{h^\delta}$ 的任一事件 $B$，
$$
          q(B)\le2p(B)+C d^{\rho-3\varepsilon\delta-o(1)},\qquad
          p(B)\le2q(B)+C d^{\rho-3\varepsilon\delta-o(1)}.           \tag{3}
$$
确实在一边超过另一边两倍的部分，完整局部表的标签预测绝对值至少 $1/3$，再用体积上盖。故 $q(E_j)\le C d^\lambda$。

现在只用固定 $q$ 的[局部磁场实现](../modulus/label.md#在真磁场上实现固定字母)和[球面有限带](../multiplication/weak.md#固定带以上的预测)。令 $U=\bigcap_{l\le j-1}E_l$，$j\ge2$。两边的所有字母可在两只球的内外分别由磁记录及独立私有数实现，球的半径比为 $O(h^{-\delta/(2n)})$。按[固定磁场两端估计的证明](../extended/exterior.md#全部局部费用)，任意固定 $0<\xi<1/2$ 和 $B_0>0$ 给
$$
           q(U\cap E_j)\le C_{\xi,B_0}(q(U)q(E_j))^{1-\xi}
                      +C_{B_0} h^{-B_0\delta/(2n)}
                                             \sqrt{q(U)q(E_j)} .
$$
具体地把两个指标都投到自己一侧的球芽，$B_0$ 以下的每枚单位向量以 $1/\xi$ 阶矩和 Hölder 支付两个系数，其余以真实二阶与热隙支付。无需把所有壳同时展成磁点。

取 $\xi=1/(4n)$，$B_0\varepsilon\delta/(2n)>2n\lambda+2M$。逐次归纳有
$$
         q\left(\bigcap_{l\le j}E_l\right)
                  \le C_j d^{j\lambda(1-\xi)^{j-1}} .
$$
因 $n\lambda(1-\xi)^{n-1}>M$，得到 (1) 中第二项，第一项再用 (3) 及 $\kappa>3\varepsilon\delta$。本页只要求 (1)，未在删掉字母或更改检测以后继续使用原来的高幂上盖。
