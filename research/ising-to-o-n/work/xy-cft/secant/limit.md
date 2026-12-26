# 短臂极限只丢失零角的质量

**研究推导，待复核。** 固定自由 XY 的 $\beta_\chi$，保留[有限时间窗](round.md#一只时间窗)中的全部尺度费用。可在一张正测度表上同时读出相对臂长、开角和时间。下述结论对有界代价根列和归一化后的高峰根列均成立。

## 两个零点

取 $s_i\to\infty$，$T_i-s_i\to\infty$，$b_i\ge B_{T_i}(s_i)$。若 $B_{T_i}(s_i)$ 有界也可取 $b_i=1$，下文的常数按此上界放大。对 $-s_i<t<T_i-s_i$ 定义
$$
 d\nu_i(t,\theta,w)=b_i^{-1}dt\,d\theta\,d_w J_w(e^{s_i+t},\theta),
 \qquad 0\le\theta\le\pi/2,\qquad 0\le w\le\infty .
$$
端点 $\infty$ 用单点紧化，段外置零。固定格距时取[直臂](../modular/sweep.md#直臂)的 Stieltjes 测度，$J_0=0$，总量为 $J_\infty$。在角度内部和有限臂长处，根之外的格点落在边界仅须排除零测转角，故可用单点界给出关于臂长的连续性。臂长增至无穷由条件的递增穷竭处理。对任一 $v>0$ 有
$$
 \int_{[0,\infty]}\min(1,w/v)\,d_w J_w
        =\frac1v\int_0^v (J_\infty-J_u)\,du .
                                                                    \tag{1}
$$
因而全部质量投到时间上为 $Y/b_i$，用 (1) 的连续权后则为 $F_v/b_i$，两者都在 $s_i+t$ 读。

抽列使 $\nu_i$ 局部弱收敛到 $\nu$，同时 $X(s_i+\cdot)/b_i$ 局部一致收敛到 $X_*$。紧性由 $Y\le Z$ 和[凸条带率的紧性](../modular/selection.md#真实磁场取列)给出。记 $Y_*$ 为 $\nu$ 的时间边缘。则
$$
 \boxed{\qquad
   \nu\{\theta=0,\ w>0\}=\nu\{w=0,\ \theta>0\}=0 .
 \qquad}                                                          \tag{2}
$$

首先对任意固定 $v>0$，用[删角的窗口式 (3)](../modular/secant.md#窗口)及硬角权 $\mathbf1_{\theta>\epsilon}$。这将 $\theta<\epsilon$ 上带权 $\min(1,w/v)$ 的 $\nu_i$ 在任意固定紧时间段的质量限制在
$$
      C_v\epsilon^{1/3}(1+|\log\epsilon|)^3 .
$$
可用下半连续性再令 $\epsilon\downarrow0$，得 (2) 的第一项。反向取 $v\downarrow0$ 使 $v^{1/16}$ 不在 $\nu$ 的角边缘原子处，避去至多可数个值。对任一非负紧支 $C^1$ 时间测试先令 $i\to\infty$，用[圆角下界 (1)](round.md#一只时间窗)，得
$$
      \int \psi(t)\min(1,w/v)\,d\nu
        \ge \int_{\theta>v^{1/16}}\psi(t)\,d\nu-C_\psi v^\delta .
$$
令 $v\downarrow0$，两边分别读出 $w>0$ 及 $\theta>0$ 的质量。由第一项即得第二项。全程保留同一列，不要求磁场或算子代数的识别。

## 与完整条带率取等

记 $J_0^*$ 为 $\nu$ 在 $\{\theta=w=0\}$ 上的时间边缘。则按局部测度弱收敛有
$$
 \boxed{\quad
   \lim_{v\downarrow0}\lim_{i\to\infty}
       \frac{(F_v-X)(s_i+\cdot)}{b_i}\,dt
          =Y_*-J_0^*-X_*\,dt .
 \quad}                                                           \tag{3}
$$
内层的 $v>0$ 均可取，因 (1) 的权连续。将 $F_v$ 换成[角输运](../modular/angle.md#真实格点读数)的 $Y_\epsilon^{\rm ret}$ 并在外层送 $\epsilon\downarrow0$，结果一致。只用角权连续、取值在 $[0,1]$、在零处为零、在正角趋于一。若测试为固定正指数的双边指数核，先截断，再由
$$
   \sup_{|t|>L} (1+|t|)^2 e^{-\alpha |t|}\longrightarrow0
$$
控制尾部，格点积分只在所选有限时间段内进行。核中心可在固定紧区间内一致移动。

有限割线极限和条带率按所有非负时间窗取等，当且仅当 $Y_*=X_*\,dt+J_0^*$。特别地，在已经有**总量平衡** $Y_*=X_*\,dt$ 的列上，有限割线的极限差恰为负测度 $-J_0^*$。在这种列上要使极限差非负，只须也必须排除零角原子。一枚严格正的双边指数核上取等就能排除整条实轴上的原子质量。

另可同时读出[两份外包信息](round.md#一批边数共用一次角预算)的余量。对非负紧支 $C^1$ 窗有
$$
        \lim_{v\downarrow0}\limsup_i
               b_i^{-1}\,[\mathcal C_v]_{s_i}=0 .                  \tag{4}
$$
直接从[两侧估计 (1)](round.md#一只时间窗)相减，右侧只剩 $v^4<\theta\le v^{1/16}$ 的质量和 $O(v^\delta)$。对固定 $v$ 取闭区间上盖，令 $i\to\infty$ 后的上极限由 $0<\theta\le v^{1/16}$ 的极限质量控制。故 (4) 不需事先取等。更定量地，取 $v_j=\exp(-128^j)$，这些角区间互不相交，因而
$$
          \sum_j \limsup_i b_i^{-1}\,[\mathcal C_{v_j}]_{s_i}
                            \lesssim_\psi 1 .
$$
从足够大的 $j$ 起使用即可。这一结论只读指定两份外包差，在这里不能把它们当作全部运动臂的模误差。
