# 每个位置只读一次真实横色的三角方程

**研究推导，待复核。** 在[空间平方分解](../space.md)中用固定有限连通图，$N\ge3$，$f>0$。仍用该文的 $Y,r,Q,C,\ell,m,\mathcal E,V,V_0,\delta$ 和 $I_i=Q_{ii}$。这里可以完全不用噪声。每个点只读一次真实 $Y_i$，下一次读哪个点允许由已经读到的全部实值任意可测地决定。

## 结论

在给定任意上述读取规则后，有一组系数 $c_i$ 可在读完 $i$ 的当下确定，只需沿一个变量积分。$c_i$ 随本次读数光滑，记其单变量导数为 $\partial_i c_i$。有 $m=V_0$ 及
$$
 \boxed{\qquad
    \mathbb E\left[
         \ell^\top C\ell+\mathcal E(c)
                      +\sum_i I_i(\partial_i c_i)^2
               \right]=\delta .
       \qquad}                                                      \tag{1}
$$
同时对每个光滑的真实横色测试 $H$ 都有
$$
        \operatorname{Cov}(M^2,H)=
                              \mathbb E\sum_i r_i c_i\partial_i H .
                                                                    \tag{2}
$$
还保留[弱外端的全部结论](../edge.md#结论)，只需将弱端能量中的末项换为
$\sum_i Q^{uv}_{ii}(\partial_i c_i)^2$。因此在任一从弱起点到 $f$ 的普通桥上，沿步的空间增量和起点的平方控制仍然成立，可以按完整先前横色自适应地改变读取位置。这些式子在固定图上都是等式或不等式，不需先选逼近序列。

## 确定次序

对已读前缀 $A$，在全部 $Y$ 的概率密度 $p$ 上写
$$
         m_A=V+\sum_{i\in A}
                       p^{-1}\partial_i(p r_i c_i).
$$
由[一次旋转 (4)](../space.md#两个独立的旋转参数)，$m_A$ 就是把未读的 $c$ 先置零所得的 $m$。当前维持
$\mathbb E[m_A\mid Y_A]=V_0$，空前缀成立。

取下一个位置 $j$，暂时固定 $Y_A$。记 $\rho(t)$ 为 $Y_j$ 给定 $Y_A$ 的密度，$\bar r(t)$ 为 $r_j$ 给定 $Y_A,Y_j=t$ 的均值，
$d(t)=V_0-\mathbb E[m_A\mid Y_A,Y_j=t]$。令
$$
       \boxed{\quad
         c_j(Y_A,t)=
           \frac{\int_{-\sqrt2}^{t}\rho(u)d(u)\,du}
                         {\rho(t)\bar r(t)}.
                \quad}                                              \tag{3}
$$
因为分子的完整区间积分为零，在右端也可用负的后半段积分。微分即得
$\mathbb E[m_{A\cup\{j\}}\mid Y_A,Y_j]=V_0$，所以最终 $m=V_0$。

这些系数对固定次序在闭立方体上光滑。事实上 $\rho(t)$ 是 $(2-t^2)^\kappa$ 乘光滑正函数，$\kappa=(N-3)/2$。$\bar r(t)$ 是 $(2-t^2)$ 乘光滑正函数，因 $f_j>0$，在 $r_j$ 中仅保留自配的 $f_j\mathbb E[X_j^2\mid Y]$ 即有下界。其余正则性由[球面边缘的计算](../space.md#逼近常数)。按归纳 $d(t)$ 光滑，因先用 $\ell,m$ 的原表达式计算 $m_A$ 即没有边界奇性。在任一端将短积分区间线性缩放到 $[0,1]$，分子中相应离端距离的 $\kappa+1$ 次幂恰好抵消分母，余下可任意微分。固定次序中，若 $i\ne j$，$\partial_j c_i$ 和 $\partial_i c_j$ 至少有一个为零。因此[空间式 (1)](../space.md#恒等式)及其极化立刻给出结论。

## 自适应改序

这里不能直接对依赖实值的排序函数求导。关键在于两份固定次序用同一个前缀 $A$ 时，按 (3) 定出的 $c_i$ 对所有 $i\in A$ 相同，并且**整份能量给定该前缀的条件期望也相同**。

为证，先取固定次序，令
$$
   \mathscr B(c)=\ell^\top C\ell+\mathcal E(c)+
                                 \sum_i I_i(\partial_i c_i)^2 .
$$
在[双旋转的点质量积分 (2)](../space.md#两个独立的旋转参数)中乘 $H(y_A)$，$H$ 为光滑函数。转动后的读数在原来的 $Y$ 上只多乘 $H$。转动前，把两次导数分部到新的乘积。除去所有 $H$ 未受微分的项，直接得到
$$
 \begin{aligned}
   \mathbb E[H(m^2-\mathscr B(c))]
    ={}&\mathbb E[H f^\top Q f]\\
      &+\mathbb E\sum_{ij}Q_{ij}\left[
           c_i c_j\,\partial_{ij}H
                +2(c_j\partial_j c_i-c_i f_j)\partial_i H
                                          \right].                  \tag{4}
 \end{aligned}
$$
例如 $\partial_i H$ 的一份系数为
$-c_i(f_j+\partial_j c_j)+\partial_j(c_i c_j)$。若 $i\in A$，则 $c_j\partial_j c_i$ 只能使用 $A$ 里的系数。$(4)$ 的右侧因此对共享前缀的所有次序相同。左侧 $m^2=V_0^2$，故所称条件期望相同，先用光滑测试再延拓到全部有界可测测试。

在有限选择树上由末层往前归纳，每次在相同前缀后按其已知实值选择不同的后续次序，都保留该条件期望。于是从根看总均值保持为 $\delta$。同样对任意非负端 $u,v$，(4) 中把 $Q,m^2,\mathscr B$ 换成 $Q^{uv},m_um_v,\mathscr B_{uv}$，前缀下保持的是 $m_um_v-\mathscr B_{uv}$ 的条件均值。一次旋转也保持 $m_u$ 的条件均值。因 $m_f=V_0$ 逐分支恰好成立，故仍有
$\mathbb E\mathscr B_{uf}=d_{uf}$。
(2) 可直接逐点分部，因为计算 $c_i$ 的前缀选择在给定其它坐标时完全不读 $Y_i$，再沿 $Y_i$ 用单变量分部即可。

特别地，在任何读取树上，(1) 的总费用给定前缀的均值是非负鞅，且只由已经用过的有序前缀决定，无须指定尚未读处的访问策略。
