# 反向角响应等于不同供给点间横向配对的净损失及一个同点项

**研究推导，待复核。** 使用[扣除单点自身场](debit.md)的有限图记号，$N\ge3$。场沿 $Y$ 轴，根 $x$ 无场，其余场为 $h_j\in[0,s]$，$s\le1$。取 $Z$ 轴垂直于 $X,Y$。将根固定为 $z_x=1/r,\ \bar z_x=r$，写
$$
     z_i=Y_i+\mathrm i X_i,\quad
     u_i(r)=\langle z_i\rangle_r,\quad v_i(r)=u_i(1/r),\quad
     K_{ij}(r)=\langle Z_i Z_j\rangle_r,\qquad i,j\ne x .
$$
下标 $r$ 表示根虚旋后归一，$\bar z_i$ 仍表示另一种荷。取 $r>1$，令
$$
       \phi_r(b)=\frac{b(r-1)^2}{(1+b)^2(r+b)(1+rb)} .
$$
在 $r\ge2$ 时，$0<b<1$ 上有 $\phi_r(b)\asymp\min(1,rb)$。令 $b_\ell,\pi_\ell^\pm$ 为[根角零点的两份场响应](../centerstep/residue.md#质量和速度)。在顺位可导处，对每个 $j\ne x$ 有精确恒等式
$$
 \boxed{\qquad
     h_j\sum_{k\ne x}h_k[K_{jk}(1)-K_{jk}(r)]
       =2\sum_\ell \phi_r(b_\ell)
                [\pi_\ell^-(j)+b_\ell^2\pi_\ell^+(j)] .
       \qquad}                                                       \tag{1}
$$
特别是每行的带权差非负。这不要求逐项的核差非负。相同位置的费用满足
$$
       \boxed{\quad
         |K_{jj}(1)-K_{jj}(r)|\le
                   \frac2{N-2}\,[v_j(r)-u_j(r)] .
             \quad}                                                 \tag{2}
$$
以下先证两式，再把反向角速度写成只涉及不同位置的总量估计。

## 从根端移去一条直接路

在 $x$ 以外的图上，根给每个邻点贡献 $J_{xi}(r z_i+r^{-1}\bar z_i)/2$。对 $i,j\ne x$，$K_{ij}(r)$ 是普通标记路核，逐项非负。确实配对时两枚 $Z$ 腿必须相互连通，剩余的每对荷源的双线性内积为零或正数。置
$$
                  a_j(r)=\sum_{i\sim x}J_{xi}K_{ji}(r).
$$
从一枚 $z_j$ 腿出发，开路必终止于普通场腿或邻根场腿，给出
$$
      u_j(r)=r^{-1}a_j(r)+\sum_{k\ne x}h_k K_{jk}(r),\qquad
      v_j(r)=r a_j(r)+\sum_{k\ne x}h_k K_{jk}(r).
$$
这些恒等式也可由分别转动 $X,Z$ 和 $Y,Z$ 后解析延拓得到。因而
$$
       a_j(r)=\frac{v_j(r)-u_j(r)}{r-r^{-1}},\qquad
       a_j(r)+\sum_{k\ne x}h_k K_{jk}(r)=\frac{r u_j(r)+v_j(r)}{1+r}. \tag{3}
$$
在 $r=1$ 取连续极限。

现在只需计算[正极点分解](../inequality/ratio.md#条件均值的正极点分解)中一项 $u_j(r)=A/(r+t)$ 的贡献。$a_j(r)$ 的相应项为 $A/[(r+t)(1/r+t)]$。故 (3) 第二式的差为
$$
 \begin{aligned}
  \frac A{1+t}-
       \frac{r A/(r+t)+r A/(1+rt)}{1+r}
       &=\frac{At(r-1)^2}{(1+t)(r+t)(1+rt)},\\
   a_j(1)-a_j(r)&=\frac{At(r-1)^2}{(1+t)^2(r+t)(1+rt)} .
 \end{aligned}                                                      \tag{4}
$$
第一行是完整的核行和差，第二行只有根端路。由此可见根端路在小 $t$ 处恰好抵掉第一行的首阶。$u_j$ 中的常数项和 $t=0$ 项对两行都给零。

将第一行减去第二行再乘 $h_j$。在 $t=b$ 处用 $\pi^+_\ell(j)=h_j A_{j,b}/(2l b)$，在 $t=1/b$ 处用 $\pi^-_\ell(j)=h_j b A_{j,1/b}/(2l)$，$l$ 是重数，于是
$$
 \begin{aligned}
  h_j\left[a_j(1)-a_j(r)+\sum_{k\ne x} h_k[K_{jk}(1)-K_{jk}(r)]\right]
     &=2\sum_\ell (1+b_\ell)\phi_r(b_\ell)
                     [\pi_\ell^-(j)+b_\ell\pi_\ell^+(j)],\\
  h_j[a_j(1)-a_j(r)]
     &=2\sum_\ell b_\ell\phi_r(b_\ell)
                      [\pi_\ell^-(j)+\pi_\ell^+(j)] .
 \end{aligned}                                                       \tag{5}
$$
第一行减去第二行即得 (1)。

两行分别在有限逼近的部分分式上作计算。每个固定正有限的极点按组传留数。对趋向零或无穷的 $t$，(4) 两行除以 $A/(1+t)$ 后一致趋于零，其中 $r$ 固定；而 $\sum A/(1+t)$ 由 $u_j(1)$ 一致控制。故不损失极点余项。

## 同点项

令 $F$ 为根已固定图的对数配分，额外在点 $j$ 加独立源 $p z_j+q\bar z_j$。在 $p=q=0$ 记
$$
       B_j=F_{pq}=\langle z_j\bar z_j\rangle_r-u_j(r)v_j(r).
$$
关于 $r,p,-q$ 有清除负幂后的实稳定多项式逼近。确实当三个变量均在上半平面，全部正荷源 $(h_i+J_{xi}r)/2+p\mathbf1_{i=j}$ 在闭上半平面，负荷源 $(h_i+J_{xi}/r)/2+q\mathbf1_{i=j}$ 在闭下半平面。按[根角的两荷逼近](../inequality/ratio.md#条件均值的正极点分解)，用两组总荷相同及边界特化即可。所清负幂只用 $r$，不改变不同变量间的混合对数导数。

由[实稳定三阶界 (4)](../disorder/stable.md#实稳定多项式的两个局部界)，
$$
       B_j\ge0,\quad -u'_j\ge0,\quad v'_j\ge0,\qquad
            |B'_j|\le2\sqrt{B_j(-u'_j)v'_j}.
$$
由于 $\langle z_j\bar z_j\rangle_r=1-(N-2)K_{jj}(r)$，而 $K_{jj},u_j,v_j\ge0$，故 $B_j\le1$。于是
$$
       |B_j(r)-B_j(1)|\le v_j(r)-u_j(r).
$$
另外 $0\le u_j(r)\le u_j(1)=v_j(1)\le v_j(r)$，且 $u_j(1)\le1$。把 $u_j(r)v_j(r)-u_j(1)^2$ 的两因子依次换回，两个改变量异号，分别可用 $u_j(1)[v_j(r)-u_j(r)]$ 控制。故乘积之差的绝对值也不超过 $v_j(r)-u_j(r)$。在 $B_j$ 定义中还原这项即得 (2)。

## 只读不同供给点

令 $W(v)$ 为[根虚旋的对数配分差](debit.md#近对角场上的总量)，$v=\log r$，则 $\sum_j h_j\Delta_j(r)=2W'(v)$。在任意供给子集 $A$ 上，按 (1)、(2) 有
$$
 \boxed{\quad
 \begin{aligned}
  &\left|\sum_{j\in A}\sum_{k\ne x,j} h_jh_k[K_{jk}(1)-K_{jk}(r)]
        -2\sum_\ell\phi_r(b_\ell)\sum_{j\in A}
                    (\pi^-_\ell(j)+b_\ell^2\pi^+_\ell(j))\right|\\
  &\hspace{30mm}\le \frac{4s}{N-2}W'(v).
 \end{aligned}
 \quad}                                                            \tag{6}
$$
若三维格点上 $s r^2\le1$，或半径 $2\log r$ 的根邻域无场，且 $r\ge e$，右侧为 $O(s\log^2 r)$。在有界根强下，$\sum b_\ell\le C m_x$，故 (6) 的正向部分还可整个舍去，代价为 $O(m_x)$。

对于每个 $j,k$，$K_{jk}(r)$ 的未归一分子至少为 $K_{jk}(1)$ 的未归一分子。事实上标记路的余图对 $r,r^{-1}$ 是对称的非负 Laurent 展开，在 $r=1$ 最小。又
$$
            K_{jk}(1)\le C T_{jk}
$$
由[固定根后的标记路](../sign/bridge.md#避开中间点的部分)得到。详细说，$s_x=e_Y$ 时可取空轴 $Z$；在任意其它真实 $s_x$ 处，选垂直于 $Y,s_x$ 的共同空轴。核只随根和场夹角变动，各值一致可比，其真实边缘平均是避根标记路的总权。因而 (6) 还给
$$
 \boxed{\qquad
   2\sum_\ell\phi_r(b_\ell)\sum_{j\in A}\pi^-_\ell(j)
     \le C(1-e^{-W(v)})\sum_{j\in A}\sum_{k\ne j}h_jh_k T_{jk}
                       +\frac{4s}{N-2}W'(v).
       \qquad}                                                      \tag{7}
$$
这去掉了[单球比较的总量界 (3)](debit.md#近对角场上的总量)中的 $r^{-1}$ 项，额外保留 $1-e^{-W}$，但同点误差少了一次 $s$。

## 总场导数为负时

把全部场乘同一因子 $e^t$，点号表示 $t=0$ 的导数，固定 $v>0$。由 (3) 及
$\dot W(v)=\sum_j h_j[(u_j(r)+v_j(r))/2-u_j(1)]$，
$$
 \begin{aligned}
 \sum_{j\ne k}h_j h_k[K_{jk}(1)-K_{jk}(r)]
    &\ge -\dot W(v)+
          \left(\tanh(v/2)-\frac{4s}{N-2}\right)W'(v)
                -C m_x .                                           \tag{8}
 \end{aligned}
$$
这里只对供给点求和。根端项 $\sum h_j(a_j(1)-a_j(r))$ 用 (5) 估至 $C m_x$。因此只要 $s$ 是充分小的固定常数、$v\ge1$，负的 $\dot W$ 就必须在不同位置间产生同量级的总配对损失，误差仅为 $C m_x$，无需要求 $s\log^2 r$ 小。式 (6) 还要求这份损失在任意反向供给子集上局部出现。尚缺从实际格点对这种总损失给出更小的上界。
