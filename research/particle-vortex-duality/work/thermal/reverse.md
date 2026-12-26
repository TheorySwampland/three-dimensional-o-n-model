# 比热的反向 Hölder 不等式及强二阶收敛

**条件定理，研究推导待复核。** 用[全段真实比热](capacity.md)的假设及记号。记
$$
               B_R(t)=1+\sum_{r=1,2,4,\ldots}J_R(r,t),
                      \qquad B(t)=1+\sum_r J(r,t).
$$
这是加一的正远距热核总量，不含原点附近的真空反项。对每个 $L<\infty$，存在 $p_L>1$，在 $[0,L]$ 的任一非退化子区间 $I$ 内，$W=B_R$ 或 $B$ 均有
$$
     \boxed{\begin{aligned}
           \fint_I W(t)\,dt &\le C_L\inf_{t\in I} W(t),\\
           \left(\fint_I W(t)^{p_L}\,dt\right)^{1/p_L}
                         &\le C'_L\fint_I W(t)\,dt .
      \end{aligned}}                                                \tag{1}
$$
原格结论对充分大 $R$ 一致。即有统一的 Muckenhoupt $A_1$ 控制和反向 Hölder 控制。因而在同列格距极限，
$$
         \boxed{\qquad
             P_R\longrightarrow P
               \quad\text{强收敛于 }W^{2,p}([0,L])
                                  \quad(1\le p<p_L).
             \qquad}                                                \tag{2}
$$
零质量参数也包括在内。未确定 $p_L$ 的最优值。

## 一个温度点控制其两侧平均

固定 $t$，用 $H_R(r,t)$ 构造[预测包络](capacity.md#一点上的自适应温标) $P_s$，$s$ 跑二幂。在极限版本用 $H(r,t)$。对这两种选择，[单标分盒及回溯 (6)](capacity.md#一点上的自适应温标)和[记录的两盒下界](budget.md#在足够大的预测半径上读到热核)给
$$
        J_R(r,t)\le C r^3P_r^2,\qquad
            1+\sum_r r^3P_r^2\le C B_R(t) .                         \tag{3}
$$
在极限版把 $J_R,B_R$ 换成 $J,B$。在原格用前页 (8) 送格距之前的式子，有
$$
      \left|P_R'(t+u)-P_R'(t)
             -u\left[\ell_R(t)+3\sum_{r<s}J_R(r,t)\right]\right|
                                  \le C_L P_s
                            \qquad (|u|s^3P_s\le\kappa).
$$
此处用的 $P_s$ 直接由本格的 $H_R$ 定义，各小尺度的比较无需另等上极限。$\kappa$ 和 $C_L$ 由统一的热尺度条件定出。对 $u$ 取正或负都成立。取充分小的非零 $|u|$，用[最大允许半径 (9)](capacity.md#真实能量的一次差商)，有 $P_s/|u|\le C s^3P_s^2$。故
$$
        \frac{|P_R'(t+u)-P_R'(t)|}{|u|}
                   \le C_L\left(1+\sum_{r\le s} r^3P_r^2\right)
                   \le C'_L B_R(t).
$$
由[比热分解 (2)](capacity.md#原格及局部极限)及 $|\ell_R|\le C_L$，得
$$
                \left|\int_t^{t+u}B_R(v)\,dv\right|
                                      \le C_L |u| B_R(t).
$$
较大 $|u|$ 用全段积分上界及 $B_R\ge1$。对 $t\in I$ 分别取左右两个端点后相加，即 (1) 第一行。对极限同样证明，使用[比热的全段绝对连续性](capacity.md#排除无穷远产生的奇异连续项)，也可先用该页 (3) 给积分上界。此推导允许两种 $W$ 在个别点为 $+\infty$。

事实上在一个 $t$ 的右侧，取 $\kappa$ 足够小，由[记录的温宽 (7)](budget.md#一枚受检半径附近的温宽)还有
$$
             \fint_{[t,t+u]} W(v)\,dv
                      \asymp_L 1+\sum_{r\le s}r^3P_r^2 .
$$
在 (3) 回溯到记录，只用每个记录下界在整段有效即可。故在 $P_R,P$ 上各加同一份足够大的 $C_L t^2$ 后，右侧割线的斜率变化除以 $u$ 也与该截断和可比。

## 自改善的直接证明

写 $K$ 为 (1) 第一行常数，$\bar W=\fint_I W$。在 $I$ 二进剖分上，对 $\lambda\ge\bar W$ 选取平均大于 $\lambda$ 的极大区间。它们互不交，由父区间知各自平均至多 $2\lambda$。第一行说明各区间都在 $\{W>\lambda/K\}$ 中。另一方面 $\{W>\lambda\}$ 除零测集外都被覆盖，可用二进微分，也可用 $W$ 是非负连续项之和而下半连续。故
$$
       \int_{\{W>\lambda\}\cap I}W
              \le 2\lambda |\{W>\lambda/K\}\cap I|.
$$
取 $p=1+\epsilon$，$0<\epsilon<1$，先设 $W$ 有上界，在 $\lambda\ge\bar W$ 上乘 $\epsilon\lambda^{\epsilon-1}$ 积分，得
$$
             \int_I W^p
              \le |I|\,\bar W^p
                  +\frac{2\epsilon K^{1+\epsilon}}{1+\epsilon}
                                                 \int_I W^p .
$$
取 $\epsilon$ 使系数小于 $1/2$。一般情形用 $W\wedge N$，其平均同时不超过原平均和 $N$，所以第一行的常数不变。单调收敛给第二行。由[全段积分上界](budget.md#远热核按环带分解)，取整个 $[0,L]$ 得 $B_R$ 在 $L^{p_L}$ 一致有界。最后用[强 $L^1$ 比热收敛](capacity.md#排除无穷远产生的奇异连续项)、近项 $\ell_R$ 的一致收敛及实插值得 (2)。
