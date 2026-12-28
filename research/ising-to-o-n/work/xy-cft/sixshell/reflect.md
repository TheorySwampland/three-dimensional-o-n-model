# 同一真实时刻的反向真空坐标由正向坐标控制

**原格研究推导，待复核。** 在[代数峰的慢速窗口](../activation/slow.md#结论)中令 $L=\log(\mathrm e/d)$，$\gamma=\rho/2$，实际速度 $a(t)\le C d^{\gamma+\eta}$，$\eta>0$ 固定。只在离窗端充分多的 $O(L)$ 步以内取时刻，使各项共同有余量。按[倒序正乘积](returning.md)的 $x,\epsilon,A,K,b=\log K$ 及[反演对称的同一份几何](apex.md#同一份反演对称几何)，固定底能三的一条非磁轨道 $O$。

## 结论

对[真实两向坐标 (1)](../extended/ray.md#两个实际坐标)有
$$
          \boxed{\qquad
          |r_O^-(t)|\le C |r_O^+(t)|+C d^{\gamma+x/4}.
                   \qquad}                                        \tag{1}
$$
两项在同一真实时刻并用同一乘子。允许本次选择还满足[正斜率](../extended/slope.md#结论)和原来指定的任意小固定单步误差。特别[真实中位数下界 (2)](../extended/bracket.md#壁上的概率及实际正坐标)若给 $N r_O^-(t)\gtrsim1$、$N=d^{-\gamma+o(1)}$，则同样有
$$
                         \liminf N r_O^+(t)>0                       \tag{2}
$$
沿所选极限成立，因正向也有指数小负部。式 (1) 不把真壁测试本身作一次反演，允许其高度随实际格长变化。

## 对数段内的两个分母

记 $B_{s,t}$ 为标准正乘积，$a_{s,t}=l_s B_{s,t} w_t$ 为原分母。$n=\lceil xL/b\rceil$。对 $m\le2n$ 及相距 $O(L)$ 的起点 $u,s$，有
$$
          \frac{a_{u+mb,u}}{a_{s+mb,s}}=1+o(1),\qquad
            |r_O^+(u)-r_O^+(s)|\le C(1+L)d^{\gamma+\eta}.           \tag{3}
$$
第二式由[全纯读数 (1)](../extended/scalar.md#结论)沿实际时间积分。第一式需要比较两个增长长度的分母，而非只估一个 $O(\epsilon)$ 的单步误差。

在任一起点写 $A_j=A_{s+jb},\ w_j=w_{s+jb},\ l_j=l_{s+jb}$，$Q_j=1-w_j l_j$ 作用于不变部。记 $p_i=a_{s+ib,s}$，按[固定一段保正转移](../extended/scalar.md#固定一段保正转移)中的同一系数，
$$
       p_0=1,\qquad p_i=\sum_{j=0}^{i-1} K_{ij} p_j,\qquad
       K_{ij}=l_i A_{i-1} Q_{i-1} A_{i-2}\cdots Q_{j+1} A_j w_j .
$$
相邻时中间不加 $Q$。递推按最后一次保留 $w_jl_j$ 展开，若此前全部保留 $Q$ 则为 $j=0$。两处起点的所有 $|K_{ij}|\le2$，$2^{-i}\le p_i\le2^i$，见[实际长乘积 (4)](../extended/ray.md#一维主项的两向乘积)。

将各自的 $K_{ij}$ 记成有 $i-j-1$ 枚内部扣除的有限图。由[冻结到一张表](../extended/scalar.md#非中性项与实际值)，冻结误差至多
$$
             C16^{-(i-j)} e^{\epsilon_1 i} a(s)
                           +e^{-c m_I(s)+C_O(1+i)}
$$
和在 $u$ 处的同一上盖。$\epsilon_1$ 可预选充分小。两份冻结系数是同一全纯函数，按[其统一几何尾 (5)](../extended/scalar.md#将长系数读成一张图)、Cauchy 估计及[原始表的导数](../extended/flow.md#不改原表的另一种时间读法)，差至多 $C(1+L)d^{\gamma+\eta}$。因此全部系数差至多 $d^{\gamma+\eta/2}$。将两份递推直接相减，归纳得 $|\Delta p_i|\le 8^i d^{\gamma+\eta/2}$。除以 $p_m$ 后至多 $16^m d^{\gamma+\eta/2}=o(1)$，用 $m\le2n$ 和 $x<\eta/400$。这给出 (3)。时间平移时网点的实际格位取整误差已包含在冻结误差中。

## 在反向的一批短段读正底

对 $n\le m\le2n$，取 $s=t-mb$，令
$$
                   u=s-mb+\log(T/S).
$$
在半宽 $R=\exp s$ 的原中心用[固定中心的特殊共形流 (6)](../extended/turn.md#共同移动的误差只损固定幂)。中心是 $w_s$，满足该文 (1)，因[实际三次对称列 (2)](../extended/rotation.md#结论)。适用于反演对称几何的每一份有限网格，固定常数的分支可以直接保留；未求导各环仍以一上盖。乘 $K^{3m}$ 得
$$
 \left|P[B_{t,s}w_s]-
            P\!\left[w_s\,\widetilde B_{m,0}1\right]\right|
          \le C K^{23m} a(s)+C K^{3m}e^{-c m_I(s)} .               \tag{4}
$$
这里 $\widetilde B_{m,0}$ 是[倒序几何](returning.md#移动后的几何)，起点为 $u$，末端为 $u+mb=s+\log(T/S)$。式 (4) 中第一项先把原环和中心按嵌套壁逐次恢复，第二项把变换后全部环先给到新中心的末壁。新壁半宽 $(T/S)R<R/128$，新旧中心距 $R+O(1)$。给原中心 $w_s$ 用半宽 $R/128$ 的小壁，两只四倍自由盒可以同时切出，故
$$
           |P[w_s\,\widetilde B_{m,0}1]|
                    \le C\,m_{u+mb}(\widetilde B_{m,0}1).
$$
这次配对的中心是真实正底列，允许有号。用[倒序上盖 (1)](returning.md#移动后的几何)和 (3)，再将 (4) 除以 $a_{t,s}\ge2^{-m}$。$K^{24m}a(s)\le C d^{\gamma+\eta-48x}$，而深度尾可取任意固定幂，于是
$$
             \boxed{\quad
         \frac{|P[B_{t,s}w_s]|}{a_{t,s}}
                   \le C\big(|r_O^+(t)|+d^{\gamma+x/4}\big)
                       \qquad(n\le m\le2n).
                   \quad}                                          \tag{5}
$$
这一步确实移动了约 $2mb$ 的对数格长，借 (3) 回到所问时刻。

## 保留实际坐标的全段

最后以原中心 $s_j=t-jb$ 记真壁上的正转置行
$$
     G_j=B_{t,s_j}^*1,\quad p_j=a_{t,s_j},\quad
     g_j=\|G_j\|_*/p_j .
$$
此处的 $p_j$ 从共同右端向前计，$p_{j+1}/p_j\in[1/2,2]$，由[两向正乘积](../extended/ray.md#一维主项的两向乘积)在对偶方向取同一分母即可。$G_0=1$，$G_j\ge0$ 且 $\|G_j\|_\infty\le K^{3j}$，所以 $g_n\le C K^{4n}$。由[对偶正一步 (1)](../extended/clasp.md#对偶一步)，
$$
              g_{j+1}\le 2 K^{-A}g_j+
                       C |P[w_{s_j}G_j]|/p_j .
$$
在 $n\le j<2n$ 以 (5) 代入，几何求和得
$$
         g_{2n}\le C\big(|r_O^+(t)|+d^{\gamma+x/4}\big)
                             +C K^{-(A-5)n}.
$$
末项可吸收，因 $Ax>100(\gamma+2)$。设 $N_*$ 为真实坐标所用的全长，$N_*\gg2n$。以 $B_{s_{2n},s_{N_*}}w_{s_{N_*}}$ 除此段自身分母，末壁的 $m$ 至多常数。总分母与该段分母乘 $p_{2n}$ 相差固定倍数，由[各子段正乘积 (2)](apex.md#将整条归一行前移)或[保留前史的除法](../extended/reverse.md#转置估计与真正长段的归一化)即得。因此 $|r_O^-(t)|\le C g_{2n}$，证明 (1)。此处没有为截去很长的原段支付普通谱隙的短段误差。
