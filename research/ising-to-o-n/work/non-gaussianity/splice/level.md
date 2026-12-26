# 任意弱外端的响应不能在许多不同量级上同时分离

**研究推导，待复核。** 在真首达余图上取任意外端，其位置和响应下界都不作限制。若一组内部小盒在初图足够稀疏，不能在每盒中都找到固定比例的高响应点和固定比例的低响应点，并让这些高低门槛在对数轴上分离。证明将[逐点停报](../onset/clock.md)和[逐对换单位](gauge.md)合用，允许由当前图重选点集。

## 试验

取[留侧桥 (3)](gauge.md#留侧余图的自选单位)的三维零场球面、偶周期磁化率端点、周期极限态 $\pi$、实际扣量余图 $\lambda$ 及未归一桥测度 $\Pi$，固定有限整数 $N\ge3$。各图的二点记为 $G$，用 $z,\bar z$ 或实轴 $\sqrt2 s^1$ 及实际半径。给定 $0<\tau\le1$ 和 $B>0$。

在未动开侧预定 $k$ 对概率窗 $(u_i,v_i)$，及正数 $b_i$。要求每对支撑中的任意 $x_i,y_i$ 有 $g_i=G_\pi(x_i,y_i)\ge b_i$，且任取各对点都满足[初图及其镜像的行列和条件](gauge.md#留侧余图的自选单位)，其中 $\delta>0$ 按 $B,\tau$ 充分小。另取 $L_i\ge1$，使以下 $2k$ 枚窗在 $\pi$ 下的协方差矩阵算子范数至多一，
$$
                       \frac{u_i}{\sqrt{b_i L_i}},\qquad
                       \frac{v_i}{\sqrt{b_i L_i}} .
$$
若各窗的自配至多 $C b_i$ 且除同对以外所有归一二点的行和有界，$L_i$ 可以取统一常数。

除去 $\Pi$ 质量 $O(e^{-Bk})$，在留侧的记录上不存在非负外窗 $w$ 和一组 $t_i>0$ 使 $|\log t_i-\log t_j|\ge1$ 于 $i\ne j$，同时对每个 $i$ 有
$$
 \boxed{\begin{aligned}
    u_i\{x:G_\lambda(w,x)\ge e^H L_i^3 t_i\sqrt{b_i}\}&\ge\tau,\\
    v_i\{y:G_\lambda(w,y)\le e^{-H} L_i^{-3} t_i\sqrt{b_i}\}&\ge\tau .
 \end{aligned}}                                                     \tag{1}
$$
$H$ 是只需依赖 $B,\tau$ 的充分大常数。可以取 $u_i=v_i$，不需要事先指定阈值次序，也不要求 $w$ 支在未动侧。结论按热力学上极限读取，不用 W。最后入步删去后照用，允许筛选的多项式费用如所引文。

## 自配的总预算

令 $U_i=u_i/\sqrt{b_i},\ V_i=v_i/\sqrt{b_i}$，置
$$
              s_i=(G_\lambda(U_i,U_i)+G_\lambda(V_i,V_i))/L_i .
$$
除去质量 $O(e^{-Bk})$，有 $\sum s_i\le C_B k$。事实上取上述 $2k$ 枚规范窗的磁读数组成向量 $\mathbf Z$，按[留侧桥的比较](../slow/half.md#改动一侧的完整路径)先用 Jensen，再用镜面重权的二阶界，
$$
      \int_{\rm 留侧}e^{c\sum s_i}\,d\Pi
               \le\int_{\rm 留侧}\lambda(e^{c|\mathbf Z|^2})\,d\Pi
               \lesssim[\pi(e^{2c|\mathbf Z|^2})]^{1/2}.
$$
右边至多 $C^k$。以独立标准实高斯向量 $g$ 写平方的指数，原实磁矩非负，故取 $|g|$ 逐项替代 $g$ 后上界不减。按[磁窗的次高斯界](../../continuity/endpoint.md#方差单位和场)和算子范数假设，得 $\pi(e^{2c|\mathbf Z|^2})\le\mathbb E_g e^{2c|g|^2}$，取 $c=1/8$ 即可。

## 按响应高低选择停报速率

在 (1) 的高侧点集中再要求 $G_\lambda(x,U_i)\le (2/\tau)\sqrt{b_i} L_i s_i$，只删去 $u_i$ 质量至多 $\tau/2$。将所得集合记为 $E_i$，低侧集合记为 $F_i$。置 $U'_i=U_i\mathbf1_{E_i},\ V'_j=V_j\mathbf1_{F_j}$。下文二点都在 $\lambda$ 中计算。

对 $w,V'_j$ 用[反平均值界 (1)](../onset/clock.md#逐点停报给出无平方和代价的反平均值界)，只在 $E_i$ 报告，速率取 $U'_i(x)/G(w,x)$。分子为 $G(U'_i,V'_j)^2$，分母至多
$$
 \sum_{x\in E_i}U'_i(x)G(x,V'_j)
                       \frac{G(x,U'_i)}{G(w,x)}
           \le \frac{2s_i e^{-H}}{\tau L_i^2 t_i}
                           G(U'_i,V'_j).
$$
故由 $G(w,V'_j)\le e^{-H}L_j^{-3}t_j$ 和二点的 Cauchy，
$$
        G(U'_i,V'_j)\lesssim_\tau
           (s_i+s_j)\min\left\{ (L_iL_j)^{1/2},
                 e^{-2H}(L_iL_j)^{-2}t_j/t_i\right\}.               \tag{2}
$$
包含左端为零的情形。

按 $u_i,v_i$ 各自在 $E_i,F_i$ 上的归一限制独立抽取 $x_i,y_i$，写 $r=t_i/t_j$，在[点对检验 (3)](gauge.md#留侧余图的自选单位)取 $a_i=\sqrt{t_i}$。由 $g_i\ge b_i$、Jensen 和 (2)，
$$
 \begin{aligned}
    \mathbb E\left(\frac{a_i G(x_i,y_j)}
                    {a_j\sqrt{g_i g_j}}\right)^{1/2}
      &\lesssim_\tau \sqrt{s_i+s_j}\,r^{1/4}
          \min\{(L_i L_j)^{1/4},e^{-H}(L_i L_j)^{-1}r^{-1/2}\}\\
      &\le C_\tau \sqrt{s_i+s_j}\,e^{-H/4}
                              e^{-|\log r|/8}.
 \end{aligned}
$$
当 $r\le1$ 取两项的四分之三和四分之一幂，当 $r>1$ 只取第二项。由阈值的间距，对 $i,j$ 求和至多 $C_{\tau,B} e^{-H/4} k$。取 $H$ 大，至少一半抽样使总和小于 (3) 的 $\eta_0 k$。

最后改用预定窗的**原**独立抽样，成功概率至少 $\tfrac12(\tau^2/2)^k$。这里成功只判定 (3) 的自选单位检验，不再要求抽到哪一个阈值或外端。先对 $\Pi$ 积分再对抽样平均，按预定点表逐份使用 (3)，将其中的指数预先增大 $\log(2/\tau^2)+1$，即证 (1) 的排除。全程不对事后选择的点集数付费。
